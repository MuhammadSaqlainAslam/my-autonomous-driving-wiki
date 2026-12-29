---
title: VADv2
note_type: paper
authors: Bo Jiang, Shaoyu Chen, Hao Gao, Bencheng Liao, Qian Zhang, Wenyu Liu, Xinggang Wang
year: 2024
venue: arXiv
arxiv: '2402.13243'
created: '2026-12-29'
theme: end-to-end-driving
task: end-to-end-driving
task_detail: probabilistic vectorized planning
modalities:
- camera
datasets:
- nuScenes
- CARLA
code: https://github.com/hustvl/VAD
eval_protocol: both
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 436
tldr: Learn a distribution over future ego actions and sample or score trajectories from a vectorized
  scene representation.
---

## The Driving Problem

A single deterministic trajectory cannot represent the multiple maneuvers that may be valid in an uncertain traffic scene.

## Inputs and Outputs

The work addresses **probabilistic vectorized planning** using **camera**. Evaluation uses **nuScenes, CARLA**.

## Architecture Intuition

Learn a distribution over future ego actions and sample or score trajectories from a vectorized scene representation.

## How It Works

Vectorized agent and map features condition a probabilistic planning policy. Candidate actions are generated and evaluated through learned planning objectives rather than treating one recorded trajectory as the only possibility.

## Training and Evaluation

The work reports open-loop and closed-loop planning experiments and analyzes probabilistic action generation, safety, and efficiency.

## Research Significance

VADv2 moved the VAD line from deterministic prediction toward probabilistic planning, making action uncertainty an explicit part of end-to-end driving.

## Limitations and Failure Cases

A learned action distribution can omit rare safe maneuvers or assign probability to invalid ones. Probability calibration and evaluation protocol matter as much as displacement.

## Source

[Original paper](https://arxiv.org/abs/2402.13243) · [Code](https://github.com/hustvl/VAD)

## See Also

[[VAD]] · [[Multimodal Prediction]] · [[Trajectory Planning]] · [[Closed-Loop Evaluation]]
