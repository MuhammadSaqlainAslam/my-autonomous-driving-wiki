---
title: QCNeXt
note_type: paper
authors: Zikang Zhou, Zihao Wen, Jianping Wang, Yung-Hui Li, Yu-Kai Huang
year: 2023
venue: arXiv
arxiv: '2306.10508'
created: '2026-12-29'
theme: prediction
task: motion-prediction
task_detail: joint multi-agent trajectory prediction with query-centric encoding
modalities:
- agent-tracks
- hd-map
datasets:
- Argoverse 2
code: https://github.com/ZikangZhou/QCNet
eval_protocol: offline
tags:
- prediction
- autonomous-driving
citation_count: 73
tldr: Encode every scene element in its own local spacetime frame and use query-centric attention to exchange
  information without a global raster grid.
---

## The Driving Problem

Joint prediction must preserve each agent's geometric frame while modeling interactions and producing coherent multi-agent futures.

## Inputs and Outputs

The work addresses **joint multi-agent trajectory prediction with query-centric encoding** using **agent-tracks, hd-map**. Evaluation uses **Argoverse 2**.

## Architecture Intuition

Encode every scene element in its own local spacetime frame and use query-centric attention to exchange information without a global raster grid.

## How It Works

Local agent and map encoders provide roto-translation-invariant features. Attention models temporal and social interactions, and a two-stage decoder generates and refines multimodal joint trajectories.

## Training and Evaluation

The work evaluates joint multi-agent prediction on Argoverse 2 and reports challenge-oriented motion-forecasting results.

## Research Significance

QCNeXt extended [[QCNet]] from efficient query-centric marginal prediction toward scalable joint multi-agent forecasting and won the 2023 Argoverse 2 multi-agent challenge. The two notes are related but describe distinct publications.

## Limitations and Failure Cases

Joint futures are difficult to evaluate and can still be behaviorally inconsistent. Map and tracking errors propagate into local frames and interaction reasoning.

## Source

[Original paper](https://arxiv.org/abs/2306.10508) · [Code](https://github.com/ZikangZhou/QCNet)

## See Also

[[QCNet]] · [[Trajectory Prediction]] · [[Multimodal Prediction]] · [[HD Map]] · [[Argoverse 2]]
