---
title: HDMapNet
note_type: paper
authors: Qi Li, Yue Wang, Yilun Wang, Hang Zhao
year: 2021
venue: ICRA 2022
arxiv: '2107.06307'
created: '2026-12-29'
theme: maps-localization
task: mapping
task_detail: online HD-map construction and evaluation
modalities:
- camera
- lidar
datasets:
- nuScenes
eval_protocol: offline
tags:
- maps-localization
- autonomous-driving
citation_count: 528
tldr: Predict semantic map elements from surround sensors and convert the resulting representation into
  vectorized map instances.
---

## The Driving Problem

Prebuilt HD maps are costly to maintain, while online map predictions need both geometric learning and a meaningful instance-level evaluation protocol.

## Inputs and Outputs

The work addresses **online HD-map construction and evaluation** using **camera, lidar**. Evaluation uses **nuScenes**.

## Architecture Intuition

Predict semantic map elements from surround sensors and convert the resulting representation into vectorized map instances.

## How It Works

Camera and/or LiDAR features enter a BEV encoder. Prediction heads estimate semantic maps, instance structure, and directions before vectorization and map evaluation.

## Training and Evaluation

The work introduces online mapping experiments and metrics on nuScenes, comparing sensor configurations and map-construction components.

## Research Significance

HDMapNet helped define online HD-map construction as a learning problem with explicit evaluation rather than a by-product of segmentation.

## Limitations and Failure Cases

Post-processing can affect map-instance quality as much as network predictions. Local maps do not by themselves provide global topology or long-term map maintenance.

## Source

[Original paper](https://arxiv.org/abs/2107.06307)

## See Also

[[HD Map]] · [[Bird's-Eye View]] · [[Camera-LiDAR Fusion]] · [[Sensor Calibration]]
