---
title: PDM
note_type: paper
authors: Daniel Dauner, Marcel Hallgarten, Andreas Geiger, Kashyap Chitta
year: 2023
venue: CoRL 2023
arxiv: '2306.07962'
created: 2026-12-24
theme: planning-control
task: planning
task_detail: closed-loop trajectory planning
modalities:
- perception-state
- hd-map
datasets:
- nuPlan
eval_protocol: both
tags:
- planning-control
- autonomous-driving
citation_count: 465
tldr: Combine a learned proposal and selection mechanism with rule-based trajectory refinement and evaluate
  the resulting planner in simulation.
---

## The Driving Problem

Imitation performance alone does not reveal whether a planner remains safe and comfortable in a reactive closed loop.

## Inputs and Outputs

The method addresses **closed-loop trajectory planning** using **perception-state, hd-map**. The reported evaluation uses **nuPlan**.

## Architecture Intuition

Combine a learned proposal and selection mechanism with rule-based trajectory refinement and evaluate the resulting planner in simulation.

## How It Works

PDM generates candidate trajectories, scores them using learned and driving-cost signals, and applies closed-loop corrections before vehicle control.

## Training and Evaluation

The work uses nuPlan closed-loop and open-loop settings and emphasizes progress, collisions, comfort, and rule compliance.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2306.07962) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Handcrafted costs can encode assumptions that fail in unusual scenes. Simulator scores may not transfer directly to real-road safety.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Trajectory Planning]] · [[Closed-Loop Evaluation]] · [[Vehicle Dynamics]]
