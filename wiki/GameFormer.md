---
title: GameFormer
note_type: paper
authors: Zhiyu Huang, Haochen Liu, Chen Lv
year: 2023
venue: ICCV 2023
arxiv: '2303.05760'
created: 2026-12-24
theme: prediction
task: motion-prediction
task_detail: interaction-aware joint motion prediction
modalities:
- agent-tracks
- hd-map
datasets:
- Waymo Open Motion Dataset
- nuScenes
code: https://github.com/MCZhi/GameFormer
eval_protocol: offline
tags:
- prediction
- autonomous-driving
citation_count: 319
tldr: Model prediction as iterative interaction among agents, with each agent refining its future in response
  to the others.
---

## The Driving Problem

Independent marginal forecasts can overlook how one agent's chosen action changes another agent's response.

## Inputs and Outputs

The method addresses **interaction-aware joint motion prediction** using **agent-tracks, hd-map**. The reported evaluation uses **Waymo Open Motion Dataset, nuScenes**.

## Architecture Intuition

Model prediction as iterative interaction among agents, with each agent refining its future in response to the others.

## How It Works

An encoder represents the scene, and repeated decoder stages update agent futures using cross-agent interaction before producing joint predictions.

## Training and Evaluation

The paper studies joint prediction and interaction on motion-forecasting datasets using benchmark trajectory metrics.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2303.05760) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

A learned response model is only an approximation of human decision-making. Joint futures are harder to evaluate than marginal trajectories.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Trajectory Prediction]] · [[Multimodal Prediction]] · [[Closed-Loop Evaluation]]
