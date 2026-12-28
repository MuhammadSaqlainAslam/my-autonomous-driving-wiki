---
title: "NAVSIM"
note_type: benchmark
year: 2024
venue: "NeurIPS 2024 Datasets and Benchmarks"
arxiv: "2406.15349"
created: 2026-12-24
theme: datasets-benchmarks
task: "non-reactive pseudo-closed-loop planning evaluation"
modalities: [camera, lidar, agent-tracks]
datasets: [NAVSIM, OpenScene]
tags: [datasets-benchmarks, autonomous-driving]
citation_count: 0
tldr: "Evaluate short-horizon plans with a non-reactive simulator and a score combining progress, collisions, drivable area, time-to-collision, and comfort."
---

## The Driving Problem

Open-loop error ignores closed-loop behavior, while full reactive simulation is expensive and can be difficult to reproduce.

## Inputs and Outputs

The method addresses **non-reactive pseudo-closed-loop planning evaluation** using **camera, lidar, agent-tracks**. The reported evaluation uses **NAVSIM, OpenScene**.

## Architecture Intuition

Evaluate short-horizon plans with a non-reactive simulator and a score combining progress, collisions, drivable area, time-to-collision, and comfort.

## How It Works

Methods consume sensor and scene inputs and output a planned trajectory. NAVSIM rolls out the ego proposal under a simplified environment model and computes the PDM-style score.

## Training and Evaluation

The benchmark reports component metrics and an aggregate driving score under a specified split and sensor setup.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2406.15349) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Non-reactive agents do not respond to ego behavior. The pseudo-simulation metric is a proxy, not a substitute for interactive or real-world validation.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Closed-Loop Evaluation]] · [[Open-Loop Evaluation]] · [[Collision Rate]] · [[Trajectory Planning]]
