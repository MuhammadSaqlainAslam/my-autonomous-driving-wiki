---
title: "VAD"
note_type: paper
year: 2023
venue: "ICCV 2023"
arxiv: "2303.12077"
created: 2026-12-24
theme: end-to-end-driving
task: "vectorized end-to-end driving"
modalities: [camera]
datasets: [nuScenes]
eval_protocol: open-loop
tags: [end-to-end-driving, autonomous-driving]
citation_count: 0
tldr: "Represent agents and map elements as vectors and use their interactions to constrain and guide ego trajectory planning."
---

## The Driving Problem

Rasterized scene representations can be expensive and may discard precise geometry needed for agent interaction and planning.

## Inputs and Outputs

The method addresses **vectorized end-to-end driving** using **camera**. The reported evaluation uses **nuScenes**.

## Architecture Intuition

Represent agents and map elements as vectors and use their interactions to constrain and guide ego trajectory planning.

## How It Works

Vectorized queries model agent motion and map structure. Interaction losses and planning constraints discourage trajectories inconsistent with other agents, boundaries, and road direction.

## Training and Evaluation

The work evaluates planning and intermediate perception tasks on nuScenes and examines vectorization and safety-oriented constraints.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2303.12077) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Open-loop metrics do not capture errors induced by the planner's own actions. Vectorized map and agent outputs still depend on accurate upstream perception.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[End-to-End Driving]] · [[Trajectory Planning]] · [[HD Map]] · [[Open-Loop Evaluation]]
