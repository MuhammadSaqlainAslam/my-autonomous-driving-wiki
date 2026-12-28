---
title: "Waymo Open Dataset"
note_type: dataset
year: 2019
venue: "CVPR 2019"
arxiv: "1912.04838"
created: 2026-12-24
theme: datasets-benchmarks
task: "large-scale multimodal driving dataset"
modalities: [camera, lidar]
datasets: [Waymo Open Dataset]
tags: [datasets-benchmarks, autonomous-driving]
citation_count: 0
tldr: "Release driving scenes with multiple cameras and LiDAR sensors, 3D labels, camera labels, and benchmark tooling; later releases add motion and other tasks."
---

## The Driving Problem

High-quality perception research needs diverse, accurately synchronized camera and LiDAR data at a larger scale.

## Inputs and Outputs

The method addresses **large-scale multimodal driving dataset** using **camera, lidar**. The reported evaluation uses **Waymo Open Dataset**.

## Architecture Intuition

Release driving scenes with multiple cameras and LiDAR sensors, 3D labels, camera labels, and benchmark tooling; later releases add motion and other tasks.

## How It Works

Recorded segments contain calibrated sensor streams and object annotations. Versioned evaluation servers and development kits define task-specific comparisons.

## Training and Evaluation

The dataset supports 2D and 3D detection, tracking, domain adaptation, and motion tasks, with metrics that vary by task and release.

## Key Results

Consult the [original paper](https://arxiv.org/abs/1912.04838) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Dataset versions and splits must be stated for reproducibility. Sensor and geographic coverage reflect the collection fleet and operational domain.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[3D Object Detection]] · [[Multi-Object Tracking]] · [[Trajectory Prediction]] · [[Sensor Calibration]]
