---
title: "UniAD"
note_type: paper
year: 2022
venue: "CVPR 2023"
arxiv: "2212.10156"
created: 2026-12-24
theme: end-to-end-driving
task: "planning-oriented unified autonomous driving"
modalities: [camera]
datasets: [nuScenes]
eval_protocol: open-loop
tags: [end-to-end-driving, autonomous-driving]
citation_count: 0
tldr: "Coordinate tracking, mapping, motion forecasting, occupancy, and planning through shared query-based representations with planning as the final objective."
---

## The Driving Problem

A stack of independently optimized modules can lose information and optimize surrogate objectives that do not directly serve planning.

## Inputs and Outputs

The method addresses **planning-oriented unified autonomous driving** using **camera**. The reported evaluation uses **nuScenes**.

## Architecture Intuition

Coordinate tracking, mapping, motion forecasting, occupancy, and planning through shared query-based representations with planning as the final objective.

## How It Works

Camera features form BEV representations. Queries carry agent and map information through successive task modules, and occupancy and motion estimates inform the ego planner.

## Training and Evaluation

The paper evaluates each task on nuScenes and analyzes how intermediate modules contribute to the planning-oriented system.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2212.10156) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Most reported evaluation is open-loop, so trajectory error alone does not establish closed-loop safety. The unified architecture is complex and training requires many annotations.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[End-to-End Driving]] · [[Bird's-Eye View]] · [[Trajectory Prediction]] · [[Occupancy Grid]] · [[Open-Loop Evaluation]]
