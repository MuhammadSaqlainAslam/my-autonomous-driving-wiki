---
title: Learning from All Vehicles
note_type: paper
authors: Dian Chen, Philipp Krähenbühl
year: 2022
venue: CVPR 2022
arxiv: '2203.11934'
created: 2026-12-24
theme: end-to-end-driving
task: end-to-end-driving
task_detail: closed-loop imitation learning
modalities:
- camera
- lidar
datasets:
- CARLA
code: https://github.com/dotchen/LAV
eval_protocol: closed-loop
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 305
tldr: Learn from trajectories and sensor views associated with every vehicle in the simulator, greatly
  expanding supervision.
---

## The Driving Problem

Expert data collected only from the ego vehicle provides limited coverage of other behaviors and viewpoints in the same traffic scene.

## Inputs and Outputs

The method addresses **closed-loop imitation learning** using **camera, lidar**. The reported evaluation uses **CARLA**.

## Architecture Intuition

Learn from trajectories and sensor views associated with every vehicle in the simulator, greatly expanding supervision.

## How It Works

The method collects per-vehicle experiences, learns perception and driving features, and distills useful privileged information into a deployable policy.

## Training and Evaluation

The authors evaluate closed-loop driving in CARLA and study data scaling, supervision, and sensor configurations.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2203.11934) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Simulator-generated experts and privileged information can create a simulation-to-reality gap. Additional viewpoints do not by themselves cover real-world long-tail events.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Imitation Learning]] · [[Closed-Loop Evaluation]] · [[CARLA]] · [[Covariate Shift]]
