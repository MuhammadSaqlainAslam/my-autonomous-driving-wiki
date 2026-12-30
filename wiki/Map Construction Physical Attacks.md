---
title: Asymmetry Vulnerability and Physical Attacks on Online Map Construction for Autonomous Driving
note_type: paper
authors: Yang Lou, Haibo Hu, Qun Song, Qian Xu, Yi Zhu, Rui Tan, Wei-Bin Lee, Jianping Wang
year: 2025
venue: ACM CCS 2025
arxiv: '2509.06071'
created: '2026-12-29'
theme: safety-deployment
task: adversarial-security
task_detail: physical attacks against online HD-map construction
modalities:
- camera
- lidar
- hd-map
datasets:
- online mapping benchmarks
- physical attack scenarios
eval_protocol: closed-loop
citation_count: 5
tags:
- safety-deployment
- autonomous-driving
tldr: Exploit directional and viewpoint asymmetries in online map construction so a physical perturbation
  produces unsafe map geometry for a victim vehicle.
---

## The Driving Problem

Online maps guide prediction and planning, but physically manipulated scenes may create map errors that asymmetrically affect different driving directions or viewpoints.

## Inputs and Outputs

The work addresses **physical attacks against online HD-map construction** using **camera, lidar, hd-map**. Evaluation uses **online mapping benchmarks, physical attack scenarios**.

## Architecture Intuition

Exploit directional and viewpoint asymmetries in online map construction so a physical perturbation produces unsafe map geometry for a victim vehicle.

## How It Works

The work analyzes how physical objects and observation direction affect learned map outputs, then develops attacks that target vulnerable map elements and downstream behavior.

## Training and Evaluation

The paper evaluates physical attack feasibility and map-construction degradation across online mapping models and driving scenarios.

## Research Significance

This paper extends autonomous-driving security from object detection and prediction into online mapping, an increasingly important interface for vectorized planners.

## Limitations and Failure Cases

Attack transfer depends on model, sensor placement, viewpoint, and environment. Defenses require testing complete mapping and planning pipelines, not only perception scores.

## Source

[Original paper](https://arxiv.org/abs/2509.06071)

## See Also

[[HD Map]] · [[MapTR]] · [[Trajectory Planning]] · [[Physical Trajectory Prediction Attack]]
