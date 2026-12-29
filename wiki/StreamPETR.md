---
title: StreamPETR
note_type: paper
authors: Shihao Wang, Yingfei Liu, Tiancai Wang, Ying Li, Xiangyu Zhang
year: 2023
venue: ICCV 2023
arxiv: '2303.11926'
created: '2026-12-29'
theme: perception
task: 3d-detection
task_detail: object-centric temporal multi-view 3D detection
modalities:
- camera
datasets:
- nuScenes
code: https://github.com/exiawsh/StreamPETR
eval_protocol: offline
tags:
- perception
- autonomous-driving
citation_count: 544
tldr: Carry a compact set of object queries through time and propagate their 3D reference information
  with ego motion.
---

## The Driving Problem

Video-based 3D detection needs long temporal context, but repeatedly transforming and attending to large BEV feature maps is expensive.

## Inputs and Outputs

The work addresses **object-centric temporal multi-view 3D detection** using **camera**. Evaluation uses **nuScenes**.

## Architecture Intuition

Carry a compact set of object queries through time and propagate their 3D reference information with ego motion.

## How It Works

A query encoder maintains object-centric memory across frames. A motion-aware layer aligns historical object states, and a temporal decoder updates detections using current multi-view features.

## Training and Evaluation

The paper evaluates multi-camera 3D detection on nuScenes and studies temporal length, propagation, accuracy, and efficiency.

## Research Significance

StreamPETR made object-centric temporal modeling a practical alternative to dense BEV temporal fusion for streaming camera perception.

## Limitations and Failure Cases

Object memory can inherit missed detections and identity errors. Ego-motion alignment does not explicitly model every agent's motion, and long histories increase deployment state requirements.

## Source

[Original paper](https://arxiv.org/abs/2303.11926) · [Code](https://github.com/exiawsh/StreamPETR)

## See Also

[[Temporal Fusion]] · [[Ego Motion]] · [[3D Object Detection]] · [[BEVFormer]]
