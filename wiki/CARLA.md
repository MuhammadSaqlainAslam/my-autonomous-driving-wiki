---
title: "CARLA"
note_type: simulator
year: 2017
venue: "CoRL 2017"
arxiv: "1711.03938"
created: 2026-12-24
theme: simulation
task: "open urban driving simulator"
modalities: [camera, lidar, semantic-state]
datasets: [CARLA]
eval_protocol: closed-loop
tags: [simulation, autonomous-driving]
citation_count: 0
tldr: "Provide an open-source urban simulator with sensor suites, maps, traffic, weather, and programmatic scenario control."
---

## The Driving Problem

Driving research needs controllable, repeatable experiments where rare or dangerous situations can be tested without risking people.

## Inputs and Outputs

The method addresses **open urban driving simulator** using **camera, lidar, semantic-state**. The reported evaluation uses **CARLA**.

## Architecture Intuition

Provide an open-source urban simulator with sensor suites, maps, traffic, weather, and programmatic scenario control.

## How It Works

An Unreal Engine environment exposes vehicle control and sensor measurements through a client-server API, enabling data generation and closed-loop policy evaluation.

## Training and Evaluation

The original work demonstrates imitation and reinforcement-learning baselines under varying environments and conditions.

## Key Results

Consult the [original paper](https://arxiv.org/abs/1711.03938) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Rendered appearance, agent behavior, and vehicle dynamics differ from reality. A simulator score is meaningful only together with its scenario and metric protocol.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Closed-Loop Evaluation]] · [[Scenario Generation]] · [[Simulation-to-Reality Gap]]
