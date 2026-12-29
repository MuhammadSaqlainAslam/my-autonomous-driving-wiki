---
title: Bench2Drive
note_type: benchmark
authors: Xiaosong Jia, Zhenjie Yang, Qifeng Li, Zhiyuan Zhang, Junchi Yan
year: 2024
venue: NeurIPS 2024 Datasets and Benchmarks
arxiv: '2406.03877'
created: '2026-12-29'
theme: datasets-benchmarks
task: benchmark
task_detail: multi-ability closed-loop end-to-end driving benchmark
modalities:
- camera
- lidar
datasets:
- CARLA
code: https://github.com/Thinklab-SJTU/Bench2Drive
eval_protocol: closed-loop
tags:
- datasets-benchmarks
- autonomous-driving
citation_count: 485
tldr: Organize evaluation into targeted scenario groups that test distinct driving abilities and safety-critical
  interactions.
---

## The Driving Problem

A single aggregate closed-loop score can hide which driving ability fails, while short route averages overrepresent easy behavior.

## Inputs and Outputs

The work addresses **multi-ability closed-loop end-to-end driving benchmark** using **camera, lidar**. Evaluation uses **CARLA**.

## Architecture Intuition

Organize evaluation into targeted scenario groups that test distinct driving abilities and safety-critical interactions.

## How It Works

The benchmark constructs CARLA scenarios with varied traffic behaviors and evaluates closed-loop success, infractions, and ability-specific performance.

## Training and Evaluation

Bench2Drive evaluates end-to-end agents across scenario families to expose strengths, weaknesses, and generalization rather than only one route-average score.

## Research Significance

Bench2Drive made ability-level diagnosis a more explicit part of closed-loop evaluation and complements simulation benchmarks such as [[NAVSIM]].

## Limitations and Failure Cases

Scenario difficulty and metric weighting influence conclusions. CARLA behavior and sensing still differ from real-world long-tail conditions.

## Source

[Original paper](https://arxiv.org/abs/2406.03877) · [Code](https://github.com/Thinklab-SJTU/Bench2Drive)

## See Also

[[Closed-Loop Evaluation]] · [[Scenario Generation]] · [[CARLA]] · [[NAVSIM]]
