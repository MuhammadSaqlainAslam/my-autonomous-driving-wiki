---
title: TransFuser
note_type: paper
authors: Aditya Prakash, Kashyap Chitta, Andreas Geiger
year: 2021
venue: CoRL 2021
arxiv: '2104.09224'
created: '2026-12-29'
theme: end-to-end-driving
task: end-to-end-driving
task_detail: multi-modal transformer fusion for closed-loop driving
modalities:
- camera
- lidar
datasets:
- CARLA
code: https://github.com/autonomousvision/transfuser
eval_protocol: both
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 867
tldr: Fuse image and LiDAR representations repeatedly with transformer attention instead of concatenating
  them once.
---

## The Driving Problem

Image and LiDAR features describe the same road scene in different geometries, and late fusion can miss detailed cross-modal interactions.

## Inputs and Outputs

The work addresses **multi-modal transformer fusion for closed-loop driving** using **camera, lidar**. Evaluation uses **CARLA**.

## Architecture Intuition

Fuse image and LiDAR representations repeatedly with transformer attention instead of concatenating them once.

## How It Works

Separate image and point-cloud encoders produce feature maps. Transformer modules exchange information at several scales, and a waypoint head predicts the ego trajectory for closed-loop control.

## Training and Evaluation

The work evaluates driving in CARLA using route completion, infractions, and driving score, including ablations of fusion and sensor inputs.

## Research Significance

TransFuser became a common closed-loop multimodal baseline and demonstrated the value of attention-based sensor fusion for end-to-end driving.

## Limitations and Failure Cases

Simulation results depend on routes, traffic, weather, and benchmark version. Calibration errors and missing modalities can disrupt learned fusion.

## Source

[Original paper](https://arxiv.org/abs/2104.09224) · [Code](https://github.com/autonomousvision/transfuser)

## See Also

[[Camera-LiDAR Fusion]] · [[Closed-Loop Evaluation]] · [[CARLA]] · [[End-to-End Driving]]
