---
title: ST-P3
note_type: paper
authors: Shengchao Hu, Li Chen, Penghao Wu, Hongyang Li, Junchi Yan, Dacheng Tao
year: 2022
venue: ECCV 2022
arxiv: '2207.07601'
created: '2026-12-29'
theme: end-to-end-driving
task: end-to-end-driving
task_detail: spatial-temporal feature learning for vision-based driving
modalities:
- camera
datasets:
- nuScenes
- CARLA
code: https://github.com/OpenDriveLab/ST-P3
eval_protocol: both
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 650
tldr: Accumulate spatial-temporal BEV features and use future prediction to guide end-to-end trajectory
  planning.
---

## The Driving Problem

A planner needs spatial understanding, temporal dynamics, and future context rather than independent single-frame perception.

## Inputs and Outputs

The work addresses **spatial-temporal feature learning for vision-based driving** using **camera**. Evaluation uses **nuScenes, CARLA**.

## Architecture Intuition

Accumulate spatial-temporal BEV features and use future prediction to guide end-to-end trajectory planning.

## How It Works

Multi-camera frames are lifted into BEV and aggregated over time. Prediction modules estimate future scene structure, and a planning head produces the ego trajectory with imitation and auxiliary objectives.

## Training and Evaluation

The paper reports open-loop nuScenes planning and closed-loop CARLA experiments, with analyses of temporal accumulation and future prediction.

## Research Significance

ST-P3 provided a direct spatial-temporal baseline for later unified and vectorized planners, including [[UniAD]] and [[VAD]].

## Limitations and Failure Cases

Open-loop displacement and simulator behavior cover different distributions. Temporal misalignment and future-prediction errors can affect the plan.

## Source

[Original paper](https://arxiv.org/abs/2207.07601) · [Code](https://github.com/OpenDriveLab/ST-P3)

## See Also

[[Temporal Fusion]] · [[Bird's-Eye View]] · [[UniAD]] · [[VAD]] · [[Closed-Loop Evaluation]]
