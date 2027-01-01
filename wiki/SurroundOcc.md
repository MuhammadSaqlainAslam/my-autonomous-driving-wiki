---
title: SurroundOcc
note_type: paper
authors: Yi Wei, Linqing Zhao, Wenzhao Zheng, Zheng Zhu, Jie Zhou, Jiwen Lu
year: 2023
venue: ICCV 2023
arxiv: '2303.09551'
created: 2026-12-24
theme: perception
task: occupancy
task_detail: multi-camera 3D semantic occupancy prediction
modalities:
- camera
datasets:
- nuScenes
code: https://github.com/weiyithu/SurroundOcc
eval_protocol: offline
tags:
- perception
- autonomous-driving
- multi-camera
citation_count: 541
tldr: Predict dense semantic occupancy from surround-view images using multi-scale 3D features.
---

## The Driving Problem

Object boxes describe only part of a scene; driving also needs the shape and free space of unlabelled or irregular obstacles.

## Inputs and Outputs

The method addresses **multi-camera 3D semantic occupancy prediction** using **camera**. The reported evaluation uses **nuScenes**.

## Architecture Intuition

Predict dense semantic occupancy from surround-view images using multi-scale 3D features.

## How It Works

Images are lifted into 3D features, cross-view interaction builds spatial context, and a coarse-to-fine decoder predicts occupancy and semantics. The pipeline also constructs dense occupancy supervision from available annotations.

## Training and Evaluation

The paper evaluates semantic occupancy on nuScenes with intersection-over-union metrics and studies dense supervision and architectural choices.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2303.09551) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Generated occupancy labels inherit limitations from sparse sensing and annotation aggregation. Dense 3D prediction is memory-intensive, especially at fine resolution.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Occupancy Grid]] · [[Bird's-Eye View]] · [[Temporal Fusion]]
