#!/usr/bin/env bash

tmux setw -g mouse-resize-pane on
tmux setw -g mouse-select-pane on
tmux setw -g mouse-select-window on
tmux setw -g mode-mouse on

# export NCCL_DEBUG=VERSION
export NCCL_DEBUG=INFO

export NCCL_IB_GID_INDEX=3
export NCCL_IB_SL=3
export NCCL_CHECK_DISABLE=1
export NCCL_P2P_DISABLE=0
# export NCCL_IB_DISABLE=0
export NCCL_IB_DISABLE=1
export NCCL_LL_THRESHOLD=16384
export NCCL_IB_CUDA_SUPPORT=1
export NCCL_SOCKET_IFNAME=bond1
export UCX_NET_DEVICES=bond1
export NCCL_IB_HCA=mlx5_bond_1,mlx5_bond_5,mlx5_bond_3,mlx5_bond_7,mlx5_bond_4,mlx5_bond_8,mlx5_bond_2,mlx5_bond_6
export NCCL_COLLNET_ENABLE=0
export SHARP_COLL_ENABLE_SAT=0
export NCCL_NET_GDR_LEVEL=2
export NCCL_IB_QPS_PER_CONNECTION=4
export NCCL_IB_TC=160
export NCCL_PXN_DISABLE=1
export NCCL_IB_TIMEOUT=24

ACCELERATE_CONFIG_FILE="accelerate_configs/multi_deepspeed.yaml"
GPU_IDS="0,1,2,3,4,5,6,7"

serve_name=""

accelerate launch --config_file $ACCELERATE_CONFIG_FILE \
  --gpu_ids $GPU_IDS CameraNoise-I2V-Train.py \
  --dataset_base_path $serve_name/data/VideoData/videos/ \
  --dataset_metadata_path $serve_name/data/VideoData/metadata.csv \
  --data_file_keys "video,camera_noise,prompt" \
  --height 576 \
  --width 1024 \
  --num_frames 49 \
  --dataset_repeat 1 \
  --model_id_with_origin_paths "Wan-AI/Wan2.1-I2V-14B-720P:diffusion_pytorch_model*.safetensors,Wan-AI/Wan2.1-I2V-14B-720P:models_t5_umt5-xxl-enc-bf16.pth,Wan-AI/Wan2.1-I2V-14B-720P:Wan2.1_VAE.pth,Wan-AI/Wan2.1-I2V-14B-720P:models_clip_open-clip-xlm-roberta-large-vit-huge-14.pth" \
  --learning_rate 1e-4 \
  --num_epochs 100 \
  --remove_prefix_in_ckpt "pipe.dit." \
  --output_path "$serve_name/exps/" \
  --lora_base_model "dit" \
  --lora_target_modules "q,k,v,o,ffn.0,ffn.2" \
  --lora_rank 64 \
  --extra_inputs "input_image" \
  --use_gradient_checkpointing_offload \
  --serve_name $serve_name \
