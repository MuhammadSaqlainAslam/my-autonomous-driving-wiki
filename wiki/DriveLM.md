---
title: DriveLM
note_type: paper
authors: Chonghao Sima, Katrin Renz, Kashyap Chitta, Li Chen, Hanxue Zhang, Chengen Xie, Jens Beißwenger,
  Ping Luo, Andreas Geiger, Hongyang Li
year: 2023
venue: ECCV 2024
arxiv: '2312.14150'
created: 2026-12-24
theme: vlm-vla-driving
task: driving-reasoning
task_detail: language-based driving reasoning
modalities:
- camera
- text
datasets:
- nuScenes
- DriveLM-nuScenes
code: https://github.com/OpenDriveLab/DriveLM
eval_protocol: offline
tags:
- vlm-vla-driving
- autonomous-driving
citation_count: 909
tldr: Represent driving reasoning as graph-structured visual question answering over scene context and
  planning decisions.
---

## The Driving Problem

A driving system may need to explain perception, prediction, and planning relationships that a single trajectory score does not capture.

## Inputs and Outputs

The method addresses **language-based driving reasoning** using **camera, text**. The reported evaluation uses **nuScenes, DriveLM-nuScenes**.

## Architecture Intuition

Represent driving reasoning as graph-structured visual question answering over scene context and planning decisions.

## How It Works

The method links questions and answers about objects, interactions, and plans, and adapts a vision-language model to this driving-specific supervision.

## Training and Evaluation

The work introduces language annotations and evaluates generated answers with language and task-oriented metrics.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2312.14150) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Fluent explanations can be inconsistent with the underlying scene or policy. Language metrics alone do not demonstrate improved closed-loop safety.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Vision-Language-Action Model]] · [[End-to-End Driving]] · [[Closed-Loop Evaluation]]
