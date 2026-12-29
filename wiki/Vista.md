---
title: Vista
note_type: paper
authors: Shenyuan Gao, Jiazhi Yang, Li Chen, Kashyap Chitta, Yihang Qiu, Andreas Geiger, Jun Zhang, Hongyang
  Li
year: 2024
venue: NeurIPS 2024
arxiv: '2405.17398'
created: '2026-12-29'
theme: world-models
task: video-generation
task_detail: generalizable controllable driving world model
modalities:
- video
- action
- text
datasets:
- proprietary driving data
code: https://github.com/OpenDriveLab/Vista
eval_protocol: offline
tags:
- world-models
- autonomous-driving
citation_count: 528
tldr: Learn a generalizable driving world model with high-fidelity generation and versatile action and
  scene control.
---

## The Driving Problem

Driving generators need high-resolution, temporally stable video and controls that generalize beyond a fixed dataset or camera setup.

## Inputs and Outputs

The work addresses **generalizable controllable driving world model** using **video, action, text**. Evaluation uses **proprietary driving data**.

## Architecture Intuition

Learn a generalizable driving world model with high-fidelity generation and versatile action and scene control.

## How It Works

A spatiotemporal video generator models driving sequences and incorporates controllable conditions for ego actions and scene variation. Training emphasizes temporal consistency and generalization.

## Training and Evaluation

The report analyzes video fidelity, controllability, and generalization across driving scenarios and downstream uses.

## Research Significance

Vista advanced high-fidelity controllable driving simulation and illustrates the evaluation gap between visually convincing video and reliable world models.

## Limitations and Failure Cases

Proprietary data limits direct reproduction. Controllability and visual realism can still conceal geometric errors and unsafe imagined behavior.

## Source

[Original paper](https://arxiv.org/abs/2405.17398) · [Code](https://github.com/OpenDriveLab/Vista)

## See Also

[[World Model]] · [[Scenario Generation]] · [[Simulation-to-Reality Gap]] · [[Drive-WM]]
