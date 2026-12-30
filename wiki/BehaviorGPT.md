---
title: 'BehaviorGPT: Smart Agent Simulation for Autonomous Driving with Next-Patch Prediction'
note_type: paper
authors: Zikang Zhou, Haibo Hu, Xinhong Chen, Jianping Wang, Nan Guan, Kui Wu, Yung-Hui Li, Yu-Kai Huang,
  Chun Jason Xue
year: 2024
venue: NeurIPS 2024
arxiv: '2405.17372'
created: '2026-12-29'
theme: simulation
task: driver-simulation
task_detail: autoregressive traffic-agent behavior simulation
modalities:
- agent-tracks
- hd-map
datasets:
- Waymo Open Motion Dataset
eval_protocol: closed-loop
citation_count: 83
tags:
- simulation
- autonomous-driving
tldr: Tokenize motion into patches and train an autoregressive model to predict the next patch of agent
  behavior, analogous to next-token generation in language models.
---

## The Driving Problem

Useful traffic simulation needs agents whose long-horizon behaviors are diverse, realistic, and responsive to the surrounding scene.

## Inputs and Outputs

The work addresses **autoregressive traffic-agent behavior simulation** using **agent-tracks, hd-map**. Evaluation uses **Waymo Open Motion Dataset**.

## Architecture Intuition

Tokenize motion into patches and train an autoregressive model to predict the next patch of agent behavior, analogous to next-token generation in language models.

## How It Works

BehaviorGPT discretizes trajectory patches and models their sequence with a transformer. Scene context guides generation of future agent behavior for interactive traffic simulation.

## Training and Evaluation

The paper evaluates realism and behavioral metrics for traffic-agent simulation and analyzes long-horizon generation and agent interactions.

## Research Significance

BehaviorGPT frames traffic behavior as sequential patch generation, connecting trajectory forecasting with controllable multi-agent simulation.

## Limitations and Failure Cases

Discrete patches can introduce approximation artifacts, and realistic behavior metrics do not guarantee closed-loop safety or coverage of rare human responses.

## Source

[Original paper](https://arxiv.org/abs/2405.17372)

## See Also

[[Trajectory Prediction]] · [[Multimodal Prediction]] · [[Scenario Generation]] · [[Closed-Loop Evaluation]]
