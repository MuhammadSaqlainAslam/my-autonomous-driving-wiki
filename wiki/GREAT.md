---
title: 'GREAT: Global Regulation and Excitation via Attention Tuning for Stereo Matching'
note_type: paper
authors: Jiahao Li, Xinhong Chen, Zhengmin Jiang, Qian Zhou, Yung-Hui Li, Jianping Wang
year: 2025
venue: ICCV 2025
arxiv: '2509.15891'
created: '2026-12-29'
theme: perception
task: depth-estimation
task_detail: global attention tuning for robust stereo depth estimation
modalities:
- stereo-camera
datasets:
- standard stereo-matching benchmarks
eval_protocol: offline
citation_count: 11
tags:
- perception
- autonomous-driving
tldr: Tune global regulation and excitation signals so feature representations can incorporate broad context
  while retaining efficient stereo matching.
---

## The Driving Problem

Stereo matching needs global context to resolve weak texture and ambiguous correspondences, but full attention can be expensive and difficult to tune efficiently.

## Inputs and Outputs

The work addresses **global attention tuning for robust stereo depth estimation** using **stereo-camera**. Evaluation uses **standard stereo-matching benchmarks**.

## Architecture Intuition

Tune global regulation and excitation signals so feature representations can incorporate broad context while retaining efficient stereo matching.

## How It Works

GREAT introduces attention-tuning modules that adjust global feature responses within a stereo network. The architecture targets better correspondence reasoning without relying only on local cost aggregation.

## Training and Evaluation

The paper reports stereo-matching accuracy and generalization across standard benchmarks, including ablations of attention tuning and global context.

## Research Significance

GREAT is an enabling perception paper: better stereo correspondence can support camera-based depth estimation and redundant ranging for driving systems.

## Limitations and Failure Cases

Stereo depth depends on camera calibration, baseline, exposure, and texture. Strong benchmark performance does not automatically establish robust automotive surround depth.

## Source

[Original paper](https://arxiv.org/abs/2509.15891)

## See Also

[[Camera Geometry]] · [[Sensor Calibration]] · [[3D Object Detection]] · [[GREATEN]]
