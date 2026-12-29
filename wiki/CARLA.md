---
title: CARLA
note_type: simulator
authors: Alexey Dosovitskiy, German Ros, Felipe Codevilla, Antonio Lopez, Vladlen Koltun
year: 2017
venue: CoRL 2017
arxiv: '1711.03938'
created: 2026-12-24
theme: simulation
task: simulation
task_detail: open urban driving simulator
modalities:
- camera
- lidar
- semantic-state
datasets:
- CARLA
code: https://github.com/carla-simulator/carla
eval_protocol: closed-loop
tags:
- simulation
- autonomous-driving
citation_count: 7998
tldr: Provide an open-source urban simulator with sensor suites, maps, traffic, weather, and programmatic
  scenario control.
---

## The Driving Problem

Closed-loop driving experiments can create collisions, unusual traffic, and recovery states that are unsafe or impractical to collect on public roads. Researchers need a repeatable environment where the policy's actions change what happens next.

## Inputs and Outputs

A client receives sensor measurements and scene state, then sends steering, throttle, brake, or higher-level vehicle commands. The simulator provides camera, LiDAR, semantic information, maps, traffic, weather, and vehicle dynamics.

## Architecture Intuition

CARLA separates the simulated world from the learning agent. The server advances the world; clients observe it and act through an API.

```text
Agent → controls → CARLA server / vehicle dynamics
  ↑                     ↓
  └──── sensors, poses, traffic and map state
```

## How It Works

The Unreal Engine world contains vehicles, pedestrians, roads, and sensor models. Python clients configure actors and sensors, collect synchronized measurements, and control ego vehicles. Scenario and traffic-manager components support repeatable routes and interactions, while recording and replay tools help diagnose failures.

A meaningful evaluation therefore specifies more than “CARLA accuracy”: record the simulator version, town, route set, traffic seed, weather, sensor suite, controller, timestep, and success metrics.

## Training and Evaluation

The original paper demonstrates imitation-learning and reinforcement-learning baselines across conditions and compares generalization to previously unseen environments. Later work uses CARLA for data generation, closed-loop planning, and scenario-based testing; those protocols should be documented independently of the original benchmark.

## Key Results

The original contribution is an open simulation platform and its baseline experiments, not one permanent leaderboard score. For an example of a later planning protocol, [[VAD]] reports CARLA Town05 Driving Score and Route Completion alongside its nuScenes open-loop results.

## Limitations and Failure Cases

Rendered appearance, sensor noise, traffic behavior, contact physics, and vehicle dynamics differ from real roads. Deterministic scenarios can also be overfit. Strong performance requires testing across routes, seeds, traffic densities, and conditions before drawing deployment conclusions.

## Why It Matters

CARLA made closed-loop experimentation accessible to a broad research community. It connects imitation-learning systems such as [[Learning from All Vehicles]] with evaluation concepts including [[Scenario Generation]] and [[Simulation-to-Reality Gap]].

## See Also

[[Closed-Loop Evaluation]] · [[Scenario Generation]] · [[Simulation-to-Reality Gap]] · [[NAVSIM]]
