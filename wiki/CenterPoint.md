---
title: CenterPoint
note_type: paper
authors: Tianwei Yin, Xingyi Zhou, Philipp Krähenbühl
year: 2020
venue: CVPR 2021
arxiv: '2006.11275'
created: 2026-12-24
theme: perception
task: 3d-detection
task_detail: 3D detection and tracking
modalities:
- lidar
- radar
datasets:
- nuScenes
- Waymo Open Dataset
code: https://github.com/tianweiy/CenterPoint
eval_protocol: offline
tags:
- perception
- autonomous-driving
- 3d
citation_count: 2671
tldr: Represent objects by their centers and predict center heatmaps, box attributes, and velocities.
---

## The Driving Problem

Axis-aligned anchor boxes are a poor match for rotated objects, and a detector becomes more useful when its detections support tracking.

## Inputs and Outputs

The method addresses **3D detection and tracking** using **lidar, radar**. The reported evaluation uses **nuScenes, Waymo Open Dataset**.

## Architecture Intuition

Represent objects by their centers and predict center heatmaps, box attributes, and velocities.

## How It Works

A 3D encoder produces a bird's-eye representation. A center-based head detects peaks and regresses 3D attributes; predicted velocities associate centers into short tracks.

## Training and Evaluation

The work evaluates detection and tracking on nuScenes and Waymo, using each benchmark's official metrics.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2006.11275) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Center peaks and local regression can struggle with crowded or heavily occluded scenes. Tracking quality still depends on detection quality and motion estimates.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Bird's-Eye View]] · [[3D Object Detection]] · [[Multi-Object Tracking]]
