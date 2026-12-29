---
title: Drive-WM
note_type: paper
authors: Yuqi Wang, Jiawei He, Lue Fan, Hongxin Li, Yuntao Chen, Zhaoxiang Zhang
year: 2023
venue: CVPR 2024
arxiv: '2311.17918'
created: '2026-12-29'
theme: world-models
task: video-generation
task_detail: multiview visual forecasting and planning with a world model
modalities:
- video
- action
datasets:
- nuScenes
eval_protocol: offline
tags:
- world-models
- autonomous-driving
citation_count: 523
tldr: Learn joint multiview video prediction and use imagined futures to support planning.
---

## The Driving Problem

A world model for driving must keep multiple camera views geometrically consistent while predicting how actions change the future.

## Inputs and Outputs

The work addresses **multiview visual forecasting and planning with a world model** using **video, action**. Evaluation uses **nuScenes**.

## Architecture Intuition

Learn joint multiview video prediction and use imagined futures to support planning.

## How It Works

A multiview generative model encodes spatial and temporal context, predicts future camera sequences with action conditioning, and evaluates candidate plans using imagined outcomes.

## Training and Evaluation

The work studies multiview video generation, visual forecasting, and planning-oriented evaluation on driving data.

## Research Significance

Drive-WM connected multiview generative forecasting with planning rather than treating driving video generation as only a data-generation task.

## Limitations and Failure Cases

Generated frames can violate 3D consistency, object identity, or physical constraints. Visual quality alone does not validate a planning world model.

## Source

[Original paper](https://arxiv.org/abs/2311.17918)

## See Also

[[World Model]] · [[Temporal Fusion]] · [[Trajectory Planning]] · [[GAIA-1]]
