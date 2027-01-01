---
title: DETR3D
note_type: paper
authors: Yue Wang, Vitor Guizilini, Tianyuan Zhang, Yilun Wang, Hang Zhao, Justin Solomon
year: 2021
venue: CoRL 2021
arxiv: '2110.06922'
created: 2026-12-24
theme: perception
task: 3d-detection
task_detail: camera-only 3D object detection
modalities:
- camera
datasets:
- nuScenes
- Waymo Open Dataset
code: https://github.com/WangYueFt/detr3d
eval_protocol: offline
tags:
- perception
- autonomous-driving
- camera-only
citation_count: 1323
tldr: Use learned 3D object queries that sample multi-view image features through camera geometry.
---

## The Driving Problem

Camera-only 3D detection must associate features across views without explicitly constructing a dense depth map or voxel grid.

## Inputs and Outputs

The method addresses **camera-only 3D object detection** using **camera**. The reported evaluation uses **nuScenes, Waymo Open Dataset**.

## Architecture Intuition

Use learned 3D object queries that sample multi-view image features through camera geometry.

## How It Works

Queries reference 3D locations. The model projects references into each camera, gathers image features, and refines queries iteratively before predicting boxes.

## Training and Evaluation

The paper reports multi-camera 3D detection on nuScenes and Waymo and analyzes the contribution of its geometric sampling and iterative refinement.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2110.06922) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Calibration and camera overlap matter. Sparse query sampling can miss small or distant objects, and occlusion limits the evidence available to a query.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[3D Object Detection]] · [[Camera Geometry]] · [[Sensor Calibration]]
