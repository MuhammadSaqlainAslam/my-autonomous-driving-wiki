---
title: "nuScenes"
note_type: dataset
year: 2019
venue: "CVPR 2019"
arxiv: "1903.11027"
created: 2026-12-24
theme: datasets-benchmarks
task: "multimodal driving dataset and detection benchmark"
modalities: [camera, lidar, radar, hd-map]
datasets: [nuScenes]
tags: [datasets-benchmarks, autonomous-driving]
citation_count: 0
tldr: "Provide a multimodal dataset with six cameras, five radars, one LiDAR, calibrated poses, maps, and annotated 3D objects."
---

## The Driving Problem

Progress in full-stack perception requires synchronized data from complementary sensors in varied urban scenes.

## Inputs and Outputs

The method addresses **multimodal driving dataset and detection benchmark** using **camera, lidar, radar, hd-map**. The reported evaluation uses **nuScenes**.

## Architecture Intuition

Provide a multimodal dataset with six cameras, five radars, one LiDAR, calibrated poses, maps, and annotated 3D objects.

## How It Works

Short annotated scenes are sampled from longer drives. Official development tools define coordinate transforms, annotations, tasks, and benchmark protocols.

## Training and Evaluation

nuScenes defines detection and tracking metrics, including center-distance errors and task-specific composite scores; later extensions support prediction, mapping, and planning research.

## Key Results

Consult the [original paper](https://arxiv.org/abs/1903.11027) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Geography, weather, annotation choices, and scene frequency shape the distribution. Leaderboard gains do not guarantee robust real-world deployment.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Sensor Calibration]] · [[3D Object Detection]] · [[Multi-Object Tracking]] · [[Coordinate Frames]]
