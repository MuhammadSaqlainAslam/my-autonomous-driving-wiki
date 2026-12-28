---
title: Motion Transformer
note_type: paper
authors: Shaoshuai Shi, Li Jiang, Dengxin Dai, Bernt Schiele
year: 2022
venue: NeurIPS 2022
arxiv: '2209.13508'
created: 2026-12-24
theme: prediction
task: motion-prediction
task_detail: multimodal motion prediction
modalities:
- agent-tracks
- hd-map
datasets:
- Waymo Open Motion Dataset
- Argoverse
code: https://github.com/sshaoshuai/MTR
eval_protocol: offline
tags:
- prediction
- autonomous-driving
citation_count: 622
tldr: Combine a global scene encoder with iterative motion-query refinement and contrastive training for
  plausible futures.
---

## The Driving Problem

Motion forecasting requires both global scene context and fine-grained, multimodal trajectory generation.

## Inputs and Outputs

The method addresses **multimodal motion prediction** using **agent-tracks, hd-map**. The reported evaluation uses **Waymo Open Motion Dataset, Argoverse**.

## Architecture Intuition

Combine a global scene encoder with iterative motion-query refinement and contrastive training for plausible futures.

## How It Works

Scene tokens encode agents and map elements. Motion queries generate candidate trajectories, then refinement modules improve candidates and score their likelihood.

## Training and Evaluation

The work evaluates trajectory accuracy, diversity, and calibration on large motion-forecasting datasets.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2209.13508) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Candidate generation can still collapse onto common behaviors. Long-horizon uncertainty and unusual interactions remain difficult.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Trajectory Prediction]] · [[Multimodal Prediction]] · [[HD Map]]
