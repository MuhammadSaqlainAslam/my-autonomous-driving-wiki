---
title: nuPlan
note_type: benchmark
authors: Holger Caesar, Juraj Kabzan, Kok Seang Tan, Whye Kit Fong, Eric Wolff, Alex Lang, Luke Fletcher,
  Oscar Beijbom, Sammy Omari
year: 2021
venue: arXiv
arxiv: '2106.11810'
created: 2026-12-24
theme: datasets-benchmarks
task: benchmark
task_detail: closed-loop planning dataset and benchmark
modalities:
- lidar
- camera
- hd-map
- agent-tracks
datasets:
- nuPlan
code: https://github.com/motional/nuplan-devkit
eval_protocol: both
tags:
- datasets-benchmarks
- autonomous-driving
citation_count: 844
tldr: Provide a large real-world planning dataset together with a simulation framework for open-loop and
  closed-loop evaluation.
---

## The Driving Problem

Detection-style datasets and displacement errors cannot fully evaluate how a planner behaves when its actions change the future scene.

## Inputs and Outputs

The method addresses **closed-loop planning dataset and benchmark** using **lidar, camera, hd-map, agent-tracks**. The reported evaluation uses **nuPlan**.

## Architecture Intuition

Provide a large real-world planning dataset together with a simulation framework for open-loop and closed-loop evaluation.

## How It Works

Recorded driving scenes and maps feed a planning interface. Simulation replays or reacts to the ego plan and scores progress, safety, comfort, and rule behavior.

## Training and Evaluation

The benchmark distinguishes open-loop imitation metrics from non-reactive and reactive closed-loop simulation, each with its own protocol.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2106.11810) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Log-replay and simulated reactions are approximations. Scores depend on the scenario sampler, metric weights, and simulation version.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Closed-Loop Evaluation]] · [[Open-Loop Evaluation]] · [[Trajectory Planning]]
