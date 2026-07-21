import torch, os, json

from diffsynth.pipelines.wan_video_new import WanVideoPipeline, ModelConfig
from diffsynth.trainers.utils import DiffusionTrainingModule, VideoDataset, ModelLogger, launch_training_task, wan_parser

os.environ["TOKENIZERS_PARALLELISM"] = "false"

import torch.distributed as dist
import math
import random
from tqdm import tqdm

import deepspeed
deepspeed.ops.op_builder.CPUAdamBuilder().load()

def prefetch(file):
    if not dist.is_initialized():
        return
    if dist.get_rank() == 0:
        try:
            file_size = os.path.getsize(file)
            chunk_size = 1024 * 1024  # 1MB chunks
            print(f"Prefetching {file}...")
            with open(file, 'rb') as f, tqdm(
                total=math.ceil(file_size / chunk_size),
                unit='MB', ncols=60
            ) as pbar:
                while True:
                    chunk = f.read(chunk_size)
                    if not chunk:
                        break
                    pbar.update()
        except FileNotFoundError:
            raise RuntimeError(f"File not found: {file}") from None
        except Exception as e:
            raise RuntimeError(f"Error prefetching {file}: {e}") from e
    dist.barrier()

class WanTrainingModule(DiffusionTrainingModule):
    def __init__(
        self,
        model_paths=None, model_id_with_origin_paths=None,
        trainable_models=None,
        lora_base_model=None, lora_target_modules="q,k,v,o,ffn.0,ffn.2", lora_rank=32,
        use_gradient_checkpointing=True,
        use_gradient_checkpointing_offload=False,
        extra_inputs=None,
        serve_name=None,
    ):
        super().__init__()
        # Load models
        base_path = f"{serve_name}/models/Wan2.1-I2V-14B-720P"
        diffusion_model_path = [f"{base_path}/diffusion_pytorch_model-{i:05d}-of-00007.safetensors" for i in range(1, 8)]
        other_model_path = [
            f"{base_path}/models_clip_open-clip-xlm-roberta-large-vit-huge-14.pth",
            f"{base_path}/models_t5_umt5-xxl-enc-bf16.pth",
            f"{base_path}/Wan2.1_VAE.pth"
        ]
        model_configs = [
            ModelConfig(path=diffusion_model_path),
        ] + [
            ModelConfig(path=p) for p in other_model_path
        ]
        for p in diffusion_model_path:
            prefetch(p)
        for p in other_model_path:
            prefetch(p)
        
        self.pipe = WanVideoPipeline.from_pretrained(torch_dtype=torch.bfloat16, device="cpu", model_configs=model_configs, serve_name=serve_name)
        
        # Reset training scheduler
        self.pipe.scheduler.set_timesteps(1000, training=True)
        
        # Freeze untrainable models
        self.pipe.freeze_except([] if trainable_models is None else trainable_models.split(","))
        
        # Add LoRA to the base models
        if lora_base_model is not None:
            model = self.add_lora_to_model(
                getattr(self.pipe, lora_base_model),
                target_modules=lora_target_modules.split(","),
                lora_rank=lora_rank
            )
            setattr(self.pipe, lora_base_model, model)
        
        # Store other configs
        self.use_gradient_checkpointing = use_gradient_checkpointing
        self.use_gradient_checkpointing_offload = use_gradient_checkpointing_offload
        self.extra_inputs = extra_inputs.split(",") if extra_inputs is not None else []

        if args.lora_ckpt_pth is not None:
            tensors = {}
            from safetensors import safe_open
            with safe_open(args.lora_ckpt_pth, framework="pt", device='cpu') as f:
                for k in f.keys():
                    tensors[k] = f.get_tensor(k)
            missing_keys, unexpected_keys = self.pipe.dit.load_state_dict(tensors, strict=False)
            print(f"########## Lora parameters load from {args.lora_ckpt_pth} finished. Unexpected_keys: {unexpected_keys} ########## ")
    
    def forward_preprocess(self, data):
        # CFG-sensitive parameters
        inputs_posi = {"prompt": data["prompt"]}
        inputs_nega = {}
        
        degradation_value = random.uniform(0, 0.6)
        # CFG-unsensitive parameters
        inputs_shared = {
            # Assume you are using this pipeline for inference,
            # please fill in the input parameters.
            "input_video": data["video"],
            "height": data["video"][0].size[1],
            "width": data["video"][0].size[0],
            "num_frames": len(data["video"]),
            "camera_noise": data["camera_noise"],
            "camera_noise": data["camera_noise"],
            "degradation_value": degradation_value,
            # Please do not modify the following parameters
            # unless you clearly know what this will cause.
            "cfg_scale": 1,
            "tiled": False,
            "rand_device": self.pipe.device,
            "use_gradient_checkpointing": self.use_gradient_checkpointing,
            "use_gradient_checkpointing_offload": self.use_gradient_checkpointing_offload,
            "cfg_merge": False,
            "vace_scale": 1,
        }
        
        # Extra inputs
        for extra_input in self.extra_inputs:
            if extra_input == "input_image":
                inputs_shared["input_image"] = data["video"][0]
            elif extra_input == "end_image":
                inputs_shared["end_image"] = data["video"][-1]
            else:
                inputs_shared[extra_input] = data[extra_input]
        
        # Pipeline units will automatically process the input parameters.
        for unit in self.pipe.units:
            inputs_shared, inputs_posi, inputs_nega = self.pipe.unit_runner(unit, self.pipe, inputs_shared, inputs_posi, inputs_nega)
        return {**inputs_shared, **inputs_posi}
    
    
    def forward(self, data, inputs=None):
        if inputs is None: 
            inputs = self.forward_preprocess(data)
        models = {name: getattr(self.pipe, name) for name in self.pipe.in_iteration_models}
        loss = self.pipe.training_loss(**models, **inputs)
        return loss


if __name__ == "__main__":
    parser = wan_parser()
    args = parser.parse_args()
    dataset = VideoDataset(args=args)
    model = WanTrainingModule(
        model_paths=args.model_paths,
        model_id_with_origin_paths=args.model_id_with_origin_paths,
        trainable_models=args.trainable_models,
        lora_base_model=args.lora_base_model,
        lora_target_modules=args.lora_target_modules,
        lora_rank=args.lora_rank,
        use_gradient_checkpointing_offload=args.use_gradient_checkpointing_offload,
        extra_inputs=args.extra_inputs,
        serve_name=args.serve_name,
    )
    model_logger = ModelLogger(
        args.output_path,
        remove_prefix_in_ckpt=args.remove_prefix_in_ckpt
    )
    optimizer = torch.optim.AdamW(model.trainable_modules(), lr=args.learning_rate)
    scheduler = torch.optim.lr_scheduler.ConstantLR(optimizer)
    launch_training_task(
        dataset, model, model_logger, optimizer, scheduler,
        num_epochs=args.num_epochs,
        gradient_accumulation_steps=args.gradient_accumulation_steps,
        output_path=args.output_path
    )
