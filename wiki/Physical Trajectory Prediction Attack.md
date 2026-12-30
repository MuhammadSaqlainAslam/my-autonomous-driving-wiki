---
title: A First Physical-World Trajectory Prediction Attack via LiDAR-induced Deceptions in Autonomous
  Driving
note_type: paper
authors: Yang Lou, Yi Zhu, Qun Song, Rui Tan, Chunming Qiao, Wei-Bin Lee, Jianping Wang
year: 2024
venue: USENIX Security 2024
technical_report: https://www.usenix.org/system/files/usenixsecurity24-lou.pdf
created: '2026-12-29'
theme: safety-deployment
task: adversarial-security
task_detail: physical LiDAR-induced attacks against trajectory prediction
modalities:
- lidar
- agent-tracks
datasets:
- public autonomous driving dataset
- physical testbed
eval_protocol: closed-loop
tags:
- safety-deployment
- autonomous-driving
tldr: Find a velocity-insensitive trajectory-state perturbation first, then match it to a physically feasible
  object location instead of assuming direct control of historical tracks.
---

## The Driving Problem

A victim vehicle's predictor can be attacked indirectly through perception: a physical object changes LiDAR detections, which then corrupt predicted trajectories and driving decisions.

## Inputs and Outputs

The work addresses **physical LiDAR-induced attacks against trajectory prediction** using **lidar, agent-tracks**. Evaluation uses **public autonomous driving dataset, physical testbed**.

## Architecture Intuition

Find a velocity-insensitive trajectory-state perturbation first, then match it to a physically feasible object location instead of assuming direct control of historical tracks.

## How It Works

The prediction-side stage uses distributions of object-attack detection outcomes to identify effective single-point state perturbations. Location matching then searches for physical placements that induce those states.

## Training and Evaluation

The paper evaluates a public driving dataset and a real testbed car, reporting collision rates up to 63% and hazardous victim responses under the studied attack conditions.

## Research Significance

This work connects perception security to downstream behavioral safety and shows why robust prediction evaluation must include the complete sensor-to-decision pipeline.

## Limitations and Failure Cases

Results depend on the victim stack, object placement, sensor geometry, and scenario. A demonstrated attack is not a universal collision probability for other vehicles or predictors.

## Source

[Original paper](https://www.usenix.org/system/files/usenixsecurity24-lou.pdf)

## See Also

[[Trajectory Prediction]] · [[LiDAR]] · [[Closed-Loop Evaluation]] · [[Collision Rate]]
