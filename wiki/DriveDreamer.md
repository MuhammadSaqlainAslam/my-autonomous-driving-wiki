---
title: DriveDreamer
note_type: paper
authors: Xiaofeng Wang, Zheng Zhu, Guan Huang, Xinze Chen, Jiagang Zhu, Jiwen Lu
year: 2023
venue: ECCV 2024
arxiv: '2309.09777'
created: 2026-12-24
theme: world-models
task: video-generation
task_detail: controllable driving video generation
modalities:
- video
- hd-map
- 3d-boxes
- action
datasets:
- nuScenes
code: https://github.com/JeffWang987/DriveDreamer
eval_protocol: offline
tags:
- world-models
- autonomous-driving
citation_count: 353
tldr: Condition driving-video diffusion on structured traffic constraints and actions, then extend generation
  to future prediction.
---

## The Driving Problem

Generated driving data becomes more useful when its road structure, traffic participants, and ego actions can be controlled explicitly.

## Inputs and Outputs

The method addresses **controllable driving video generation** using **video, hd-map, 3d-boxes, action**. The reported evaluation uses **nuScenes**.

## Architecture Intuition

Condition driving-video diffusion on structured traffic constraints and actions, then extend generation to future prediction.

## How It Works

Structured scene information is encoded into a diffusion model. A multi-stage pipeline improves temporal consistency and supports action-conditioned future frames.

## Training and Evaluation

The work evaluates generated video quality and explores whether generated samples support downstream driving perception.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2309.09777) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Flicker and object inconsistency can violate scene structure. Improvements on a downstream model require carefully separated real and generated training data.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[World Model]] · [[Scenario Generation]] · [[HD Map]]
