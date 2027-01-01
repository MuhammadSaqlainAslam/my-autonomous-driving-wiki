---
title: OpenOccupancy
note_type: paper
authors: Xiaofeng Wang, Zheng Zhu, Wenbo Xu, Yunpeng Zhang, Yi Wei, Xu Chi, Yun Ye, Dalong Du, Jiwen Lu,
  Xingang Wang
year: 2023
venue: ICCV 2023
arxiv: '2303.03991'
created: '2026-12-29'
theme: perception
task: occupancy
task_detail: large-scale surrounding semantic occupancy benchmark
modalities:
- camera
- lidar
datasets:
- nuScenes
code: https://github.com/JeffWang987/OpenOccupancy
eval_protocol: offline
tags:
- perception
- autonomous-driving
citation_count: 368
tldr: Define a surrounding semantic occupancy task with dense 3D labels and benchmark camera-based occupancy
  methods.
---

## The Driving Problem

Bounding-box benchmarks do not evaluate detailed free space, irregular obstacles, or dense scene shape around the vehicle.

## Inputs and Outputs

The work addresses **large-scale surrounding semantic occupancy benchmark** using **camera, lidar**. Evaluation uses **nuScenes**.

## Architecture Intuition

Define a surrounding semantic occupancy task with dense 3D labels and benchmark camera-based occupancy methods.

## How It Works

The benchmark aggregates sensor observations and annotations into voxel occupancy and semantics. Baseline pipelines lift multi-camera features into 3D and decode dense occupancy.

## Training and Evaluation

OpenOccupancy evaluates semantic and geometric occupancy with voxel-level metrics and analyzes resolution, supervision, and camera-only architectures.

## Research Significance

OpenOccupancy helped standardize surrounding semantic occupancy evaluation and provided a foundation for later occupancy systems such as [[SurroundOcc]].

## Limitations and Failure Cases

Aggregated labels inherit sensor sparsity and annotation errors. Dense voxel models have substantial memory costs and can overfit benchmark-specific label generation.

## Source

[Original paper](https://arxiv.org/abs/2303.03991) · [Code](https://github.com/JeffWang987/OpenOccupancy)

## See Also

[[Occupancy Grid]] · [[Bird's-Eye View]] · [[SurroundOcc]] · [[nuScenes]]
