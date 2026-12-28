---
title: EMMA
note_type: paper
authors: Jyh-Jing Hwang, Runsheng Xu, Hubert Lin, Wei-Chih Hung, Jingwei Ji, Kristy Choi, Di Huang, Tong
  He, Paul Covington, Benjamin Sapp, Yin Zhou, James Guo, Dragomir Anguelov, Mingxing Tan
year: 2024
venue: arXiv
arxiv: '2410.23262'
created: 2026-12-24
theme: vlm-vla-driving
task: end-to-end-driving
task_detail: end-to-end multimodal driving with a language model
modalities:
- camera
- text
- route
datasets:
- Waymo Open Dataset
- nuScenes
eval_protocol: open-loop
tags:
- vlm-vla-driving
- autonomous-driving
citation_count: 334
tldr: Represent driving inputs and outputs in a multimodal language-model interface and train one model
  for several driving tasks.
---

## The Driving Problem

Different driving tasks use separate representations and heads, limiting shared reasoning and transfer across perception, planning, and explanation.

## Inputs and Outputs

The method addresses **end-to-end multimodal driving with a language model** using **camera, text, route**. The reported evaluation uses **Waymo Open Dataset, nuScenes**.

## Architecture Intuition

Represent driving inputs and outputs in a multimodal language-model interface and train one model for several driving tasks.

## How It Works

Images and textual task context enter a multimodal model that generates trajectories, scene descriptions, and other structured outputs through a unified sequence interface.

## Training and Evaluation

The report evaluates motion planning, perception, and road-graph tasks and studies cross-task transfer and chain-of-thought supervision.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2410.23262) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Autoregressive output latency, geometric precision, and safety validation are important constraints. Strong benchmark results do not alone establish deployability.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Vision-Language-Action Model]] · [[End-to-End Driving]] · [[Trajectory Planning]]
