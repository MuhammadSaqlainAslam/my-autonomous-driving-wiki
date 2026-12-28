---
title: BEVFusion
note_type: paper
authors: Zhijian Liu, Haotian Tang, Alexander Amini, Xinyu Yang, Huizi Mao, Daniela Rus, Song Han
year: 2022
venue: ICRA 2023
arxiv: '2205.13542'
created: 2026-12-24
theme: sensor-fusion
task: sensor-fusion
task_detail: multi-sensor BEV perception
modalities:
- camera
- lidar
datasets:
- nuScenes
code: https://github.com/mit-han-lab/bevfusion
eval_protocol: offline
tags:
- sensor-fusion
- autonomous-driving
citation_count: 2023
tldr: Transform both sensor streams into a shared bird's-eye representation before task-specific fusion.
---

## The Driving Problem

Camera and LiDAR provide complementary information, but their raw representations have different geometry and density.

## Inputs and Outputs

The method addresses **multi-sensor BEV perception** using **camera, lidar**. The reported evaluation uses **nuScenes**.

## Architecture Intuition

Transform both sensor streams into a shared bird's-eye representation before task-specific fusion.

## How It Works

A view transform lifts image features into BEV while a point encoder produces LiDAR BEV features. A convolutional fusion module combines them for detection and segmentation.

## Training and Evaluation

The work reports 3D detection and BEV map segmentation on nuScenes, with ablations of the fusion design and efficient view transformation.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2205.13542) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Fusion depends on accurate extrinsic calibration and synchronization. Performance can degrade when one modality is missing or corrupted.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Camera-LiDAR Fusion]] · [[Bird's-Eye View]] · [[Sensor Calibration]] · [[Temporal Fusion]]
