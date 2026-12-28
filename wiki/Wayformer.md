---
title: Wayformer
note_type: paper
authors: Nigamaa Nayakanti, Rami Al-Rfou, Aurick Zhou, Kratarth Goel, Khaled S. Refaat, Benjamin Sapp
year: 2022
venue: ICRA 2023
arxiv: '2207.05844'
created: 2026-12-24
theme: prediction
task: motion-prediction
task_detail: multi-agent motion forecasting
modalities:
- agent-tracks
- hd-map
datasets:
- Waymo Open Motion Dataset
eval_protocol: offline
tags:
- prediction
- autonomous-driving
citation_count: 539
tldr: Factor attention across scene dimensions so interaction modeling remains expressive without one
  monolithic attention computation.
---

## The Driving Problem

A forecaster must model interactions among agents and roads while producing several plausible futures efficiently.

## Inputs and Outputs

The method addresses **multi-agent motion forecasting** using **agent-tracks, hd-map**. The reported evaluation uses **Waymo Open Motion Dataset**.

## Architecture Intuition

Factor attention across scene dimensions so interaction modeling remains expressive without one monolithic attention computation.

## How It Works

The model encodes agent histories and map context, then applies factorized or latent-query attention variants before decoding multiple future trajectories.

## Training and Evaluation

The paper compares attention designs on motion-forecasting benchmarks using standard trajectory error and probabilistic metrics.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2207.05844) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Predicted distributions can miss rare behavior outside the data. Forecasts depend on upstream tracking and map quality.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Trajectory Prediction]] · [[Multimodal Prediction]] · [[HD Map]]
