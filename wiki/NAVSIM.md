---
title: NAVSIM
note_type: benchmark
authors: Daniel Dauner, Marcel Hallgarten, Tianyu Li, Xinshuo Weng, Zhiyu Huang, Zetong Yang, Hongyang
  Li, Igor Gilitschenski, Boris Ivanovic, Marco Pavone, Andreas Geiger, Kashyap Chitta
year: 2024
venue: NeurIPS 2024 Datasets and Benchmarks
arxiv: '2406.15349'
created: 2026-12-24
theme: datasets-benchmarks
task: benchmark
task_detail: non-reactive pseudo-closed-loop planning evaluation
modalities:
- camera
- lidar
- agent-tracks
datasets:
- NAVSIM
- OpenScene
code: https://github.com/autonomousvision/navsim
eval_protocol: closed-loop
tags:
- datasets-benchmarks
- autonomous-driving
citation_count: 710
tldr: Evaluate short-horizon plans with a non-reactive simulator and a score combining progress, collisions,
  drivable area, time-to-collision, and comfort.
---

## The Driving Problem

Displacement to a human trajectory is easy to compute but poorly describes whether a proposed plan is safe, legal, comfortable, or makes progress. Reactive simulation captures more behavior but is expensive and sensitive to simulator fidelity.

## Inputs and Outputs

An agent receives sensor history and scene information and returns an ego trajectory. NAVSIM simulates that trajectory for **4 seconds at 10 Hz**, then reports subscores and an aggregate PDM Score (PDMS).

## Architecture Intuition

Keep other agents on their recorded behavior, but simulate the consequences of the ego plan. This makes evaluation reproducible while scoring driving outcomes rather than similarity to one human action.

```text
Proposed ego trajectory
        ↓ LQR steering / acceleration
Kinematic bicycle rollout at 10 Hz for 4 s
        ↓
NC · DAC · TTC · comfort · progress → PDMS
```

## How It Works

An LQR controller converts the trajectory into steering and acceleration, and a kinematic bicycle model propagates the ego vehicle. The environment is non-reactive: other agents do not change their recorded future in response to ego behavior.

Subscores include no at-fault collision (NC), drivable-area compliance (DAC), time-to-collision (TTC), comfort, and ego progress. NAVSIM combines them into PDMS in the range [0, 1]. Report the benchmark version, navsplit, sensor configuration, and any privileged inputs alongside this number.

## Training and Evaluation

NAVSIM is an evaluation framework, not a single learned planner. The paper compares ego-status, camera, LiDAR-camera, and rule-based agents and studies how open-loop scores correlate with closed-loop behavior. These baselines expose cases where a model can imitate recorded motion yet receive a weak driving score.

## Key Results

On the paper's Navtest table, ego-status MLP reaches **65.6 PDMS**, while the evaluated sensor agents exceed **83 PDMS**. TransFuser and PARA-Drive reach **84.0**, camera-only LTF reaches **83.8**, and [[UniAD]] reaches **83.4**. Human performance is substantially higher at **94.8 PDMS**.

These are benchmark results from the paper's stated configuration, not a permanent leaderboard. Later NAVSIM versions and splits require separate tables.

## Limitations and Failure Cases

Non-reactive agents cannot respond to dangerous ego behavior, and a four-second kinematic rollout omits longer-horizon recovery and detailed vehicle dynamics. PDMS is a weighted proxy whose components and thresholds matter; a high score does not establish real-road safety.

## Why It Matters

NAVSIM moved comparison beyond open-loop L2 while staying cheaper and more reproducible than fully reactive simulation. It is useful for evaluating systems such as [[VAD]] and [[PDM]], provided results are labeled non-reactive rather than presented as full closed-loop evidence.

## See Also

[[Closed-Loop Evaluation]] · [[Open-Loop Evaluation]] · [[Collision Rate]] · [[Trajectory Planning]] · [[Vehicle Dynamics]]
