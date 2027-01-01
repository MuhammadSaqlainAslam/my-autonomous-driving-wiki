---
title: PV-RCNN
note_type: paper
authors: Shaoshuai Shi, Chaoxu Guo, Li Jiang, Zhe Wang, Jianping Shi, Xiaogang Wang, Hongsheng Li
year: 2019
venue: CVPR 2020
arxiv: '1912.13192'
created: '2026-12-29'
theme: perception
task: 3d-detection
task_detail: point-voxel feature set abstraction for 3D detection
modalities:
- lidar
datasets:
- KITTI
- Waymo Open Dataset
code: https://github.com/open-mmlab/OpenPCDet
eval_protocol: offline
tags:
- perception
- autonomous-driving
citation_count: 2508
tldr: Use a 3D voxel CNN for broad context and sample keypoints whose point features are gathered through
  set abstraction.
---

## The Driving Problem

Voxel backbones are efficient but lose precise point geometry, while point-only networks can be expensive for large clouds.

## Inputs and Outputs

The work addresses **point-voxel feature set abstraction for 3D detection** using **lidar**. Evaluation uses **KITTI, Waymo Open Dataset**.

## Architecture Intuition

Use a 3D voxel CNN for broad context and sample keypoints whose point features are gathered through set abstraction.

## How It Works

A sparse voxel encoder produces multi-scale 3D features. Keypoints sample voxel and raw-point representations, and a two-stage region proposal network refines box locations and confidence.

## Training and Evaluation

The work evaluates two-stage 3D detection on KITTI and Waymo with ablations of keypoint sampling and point-voxel features.

## Research Significance

PV-RCNN established an influential hybrid design: sparse 3D context for efficiency plus point-level geometry for refinement.

## Limitations and Failure Cases

Two-stage refinement and keypoint abstraction add latency and implementation complexity. Performance depends on voxel resolution and point-sampling choices.

## Source

[Original paper](https://arxiv.org/abs/1912.13192) · [Code](https://github.com/open-mmlab/OpenPCDet)

## See Also

[[3D Object Detection]] · [[LiDAR]] · [[CenterPoint]] · [[PointPillars]]
