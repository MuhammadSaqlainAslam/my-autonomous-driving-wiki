---
title: Argoverse 2
note_type: dataset
authors: Benjamin Wilson, William Qi, Tanmay Agarwal, John Lambert, Jagjeet Singh, Siddhesh Khandelwal,
  Bowen Pan, Ratnesh Kumar, Andrew Hartnett, Jhony Kaesemodel Pontes, Deva Ramanan, Peter Carr, James
  Hays
year: 2023
venue: NeurIPS 2023 Datasets and Benchmarks
arxiv: '2301.00493'
created: '2026-12-29'
theme: datasets-benchmarks
task: dataset
task_detail: next-generation perception and forecasting dataset
modalities:
- camera
- lidar
- hd-map
datasets:
- Argoverse 2
code: https://github.com/argoverse/av2-api
eval_protocol: offline
tags:
- datasets-benchmarks
- autonomous-driving
citation_count: 1361
tldr: Provide large-scale camera-LiDAR driving data with annotated 3D objects, agent histories, and detailed
  HD maps.
---

## The Driving Problem

Perception and motion-forecasting research needs diverse scenes, accurate tracks, rich maps, and evaluation protocols that support both tasks.

## Inputs and Outputs

The work addresses **next-generation perception and forecasting dataset** using **camera, lidar, hd-map**. Evaluation uses **Argoverse 2**.

## Architecture Intuition

Provide large-scale camera-LiDAR driving data with annotated 3D objects, agent histories, and detailed HD maps.

## How It Works

Fleet recordings are synchronized and annotated for detection, tracking, and forecasting. Official APIs expose scenarios, maps, labels, and task-specific metrics and splits.

## Training and Evaluation

Argoverse 2 supports sensor-based detection and tracking plus marginal and joint motion forecasting with standardized evaluation.

## Research Significance

Argoverse 2 became a central benchmark for interaction-aware forecasting methods such as [[QCNeXt]] and multimodal perception research.

## Limitations and Failure Cases

Geography, fleet sensors, map availability, and annotation policy shape the distribution. Dataset versions and forecasting task definitions must accompany scores.

## Source

[Original paper](https://arxiv.org/abs/2301.00493) · [Code](https://github.com/argoverse/av2-api)

## See Also

[[Trajectory Prediction]] · [[Multi-Object Tracking]] · [[HD Map]] · [[QCNeXt]]
