---
title: BEVerse
note_type: paper
authors: Yunpeng Zhang, Zheng Zhu, Wenzhao Zheng, Junjie Huang, Guan Huang, Jie Zhou, Jiwen Lu
year: 2022
venue: arXiv
arxiv: '2205.09743'
created: '2026-12-29'
theme: perception
task: motion-prediction
task_detail: unified BEV perception and future prediction
modalities:
- camera
datasets:
- nuScenes
eval_protocol: offline
tags:
- perception
- autonomous-driving
citation_count: 306
tldr: Use one BEV encoder and jointly learn present perception and future motion or occupancy.
---

## The Driving Problem

Perception and future prediction share scene structure, but separate models cannot easily exchange that information.

## Inputs and Outputs

The work addresses **unified BEV perception and future prediction** using **camera**. Evaluation uses **nuScenes**.

## Architecture Intuition

Use one BEV encoder and jointly learn present perception and future motion or occupancy.

## How It Works

Multi-camera features are transformed into spatial-temporal BEV states. Shared and task-specific modules decode detection, map elements, and future scene representations.

## Training and Evaluation

The work evaluates multiple perception and prediction tasks on nuScenes and analyzes joint training and temporal modeling.

## Research Significance

BEVerse helped establish unified BEV perception and prediction as a precursor to planning-oriented systems such as [[UniAD]].

## Limitations and Failure Cases

Joint objectives can interfere, and a shared representation does not guarantee better planning. Dense future prediction is computationally demanding.

## Source

[Original paper](https://arxiv.org/abs/2205.09743)

## See Also

[[Bird's-Eye View]] · [[Temporal Fusion]] · [[Trajectory Prediction]] · [[UniAD]]
