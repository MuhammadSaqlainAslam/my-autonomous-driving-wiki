---
title: KITTI
note_type: dataset
authors: Andreas Geiger, Philip Lenz, Raquel Urtasun
year: 2012
venue: CVPR 2012
created: '2026-12-29'
theme: datasets-benchmarks
task: dataset
task_detail: early real-world autonomous-driving vision benchmark
modalities:
- camera
- lidar
- gps-imu
datasets:
- KITTI
project: https://www.cvlibs.net/datasets/kitti/
technical_report: https://www.cvlibs.net/publications/Geiger2012CVPR.pdf
eval_protocol: offline
tags:
- datasets-benchmarks
- autonomous-driving
citation_count: 0
tldr: Collect synchronized camera, LiDAR, and GPS/IMU data from a real vehicle and define shared tasks
  and evaluation protocols.
---

## The Driving Problem

Early driving algorithms were evaluated on inconsistent datasets, making it difficult to compare stereo, optical flow, visual odometry, and 3D detection fairly.

## Inputs and Outputs

The work addresses **early real-world autonomous-driving vision benchmark** using **camera, lidar, gps-imu**. Evaluation uses **KITTI**.

## Architecture Intuition

Collect synchronized camera, LiDAR, and GPS/IMU data from a real vehicle and define shared tasks and evaluation protocols.

## How It Works

The benchmark packages calibrated sensor recordings, annotations, development tools, and task-specific train/test evaluation for urban driving research.

## Training and Evaluation

KITTI defines established detection, tracking, stereo, flow, odometry, and related benchmarks. 3D detection uses easy, moderate, and hard strata and class-specific average precision.

## Research Significance

KITTI shaped a generation of driving-perception research and provided the evaluation setting for methods including [[PointPillars]] and [[PV-RCNN]].

## Limitations and Failure Cases

Front-camera-oriented sensing, limited scale, geography, weather, and older annotation conventions constrain coverage. Modern surround-view datasets address different questions.

## Source

[Original paper](https://www.cvlibs.net/publications/Geiger2012CVPR.pdf)

## See Also

[[3D Object Detection]] · [[Sensor Calibration]] · [[PointPillars]] · [[PV-RCNN]]
