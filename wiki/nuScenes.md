---
title: nuScenes
note_type: dataset
authors: Holger Caesar, Varun Bankiti, Alex H. Lang, Sourabh Vora, Venice Erin Liong, Qiang Xu, Anush
  Krishnan, Yu Pan, Giancarlo Baldan, Oscar Beijbom
year: 2019
venue: CVPR 2019
arxiv: '1903.11027'
created: 2026-12-24
theme: datasets-benchmarks
task: dataset
task_detail: multimodal driving dataset and detection benchmark
modalities:
- camera
- lidar
- radar
- hd-map
datasets:
- nuScenes
code: https://github.com/nutonomy/nuscenes-devkit
eval_protocol: offline
tags:
- datasets-benchmarks
- autonomous-driving
citation_count: 10122
tldr: Provide a multimodal dataset with six cameras, five radars, one LiDAR, calibrated poses, maps, and
  annotated 3D objects.
---

## The Driving Problem

Camera-only datasets omit direct range measurements, while early LiDAR datasets provide limited surround coverage and object diversity. Multimodal perception research needs synchronized sensors, calibrated geometry, and consistent 3D annotations.

## Inputs and Outputs

nuScenes provides **6 cameras, 5 radars, and 1 LiDAR**, all with 360-degree coverage, plus GPS/IMU, ego poses, maps, calibration, and object annotations. The original release contains **1,000 scenes of 20 seconds each**, with 3D boxes for **23 classes and 8 attributes**.

## Architecture Intuition

Treat the dataset as synchronized scenes rather than isolated images. Every method consumes a particular sensor subset and temporal window, then transforms measurements through shared coordinate frames.

```text
Camera / LiDAR / radar streams + calibration + ego pose
                       ↓
             Annotated 20-second scenes
                       ↓
       Detection / tracking / prediction / mapping tasks
```

## How It Works

Keyframes link sensor packets, ego pose, and 3D annotations. The development kit defines transformations among sensor, ego, and global coordinates and exposes train/validation/test splits and official metrics. Annotated scenes were selected for traffic density, rare classes, dangerous situations, maneuvers, weather, and lighting diversity.

The cameras capture at 12 Hz with 1600×900 resolution. The 32-beam LiDAR captures at 20 Hz, and the five 77 GHz FMCW radars provide range and velocity measurements. Sensor timestamps and calibration are therefore part of the data, not implementation details.

## Training and Evaluation

Detection mAP uses center distance on the ground plane instead of 3D IoU. NDS combines mAP with translation, scale, orientation, velocity, and attribute errors. Tracking and later task extensions have their own metrics, so “nuScenes performance” is incomplete without the task, split, sensor modalities, and benchmark version.

## Key Results

The dataset contains approximately **1.4M 3D bounding boxes** and **40k annotated keyframes**. Its significance is the shared multimodal evaluation protocol: [[PointPillars]] represents LiDAR detection, [[BEVFormer]] camera-only BEV perception, and [[UniAD]] planning-oriented multi-task learning.

## Limitations and Failure Cases

Collection locations, weather distribution, sensor configuration, scene selection, and annotation conventions shape what models learn. Short scenes limit long-horizon evaluation, and open-loop planning metrics do not capture reactive behavior. A leaderboard improvement need not transfer to another fleet or operational domain.

## Why It Matters

nuScenes became a common interface between perception, prediction, and planning research. Its calibrated multimodal scenes enabled direct comparison across architectures, while [[NAVSIM]] and [[nuPlan]] address additional behavior-evaluation questions.

## See Also

[[Sensor Calibration]] · [[3D Object Detection]] · [[Multi-Object Tracking]] · [[Coordinate Frames]] · [[BEVFormer]]
