---
title: "PointPillars"
note_type: paper
year: 2019
venue: "CVPR 2019"
arxiv: "1812.05784"
created: 2026-12-24
theme: perception
task: "3D object detection"
modalities: [lidar]
datasets: [KITTI]
tags: [perception, autonomous-driving, 3d]
citation_count: 0
tldr: "Organize points into vertical pillars and learn a 2D pseudo-image representation for a standard detection backbone."
---

## The Driving Problem

A detector must localize objects in sparse, unordered point clouds while remaining fast enough for driving.

## Inputs and Outputs

The method addresses **3D object detection** using **lidar**. The reported evaluation uses **KITTI**.

## Architecture Intuition

Organize points into vertical pillars and learn a 2D pseudo-image representation for a standard detection backbone.

## How It Works

A point encoder produces features for each occupied pillar. Scattering places those features on a bird's-eye grid, after which a 2D convolutional network predicts oriented 3D boxes.

## Training and Evaluation

The paper evaluates 3D and bird's-eye detection on KITTI, including its standard difficulty levels, and studies accuracy together with runtime.

## Key Results

Consult the [original paper](https://arxiv.org/abs/1812.05784) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Fixed grids and hand-designed input features can lose fine geometric detail; performance also depends on the LiDAR and object distribution represented in training.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Bird's-Eye View]] · [[3D Object Detection]] · [[LiDAR]]
