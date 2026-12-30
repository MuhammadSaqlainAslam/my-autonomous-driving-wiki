---
title: 'ModeSeq: Taming Sparse Multimodal Motion Prediction with Sequential Mode Modeling'
note_type: paper
authors: Zikang Zhou, Hengjian Zhou, Haibo Hu, Zihao Wen, Jianping Wang, Yung-Hui Li, Yu-Kai Huang
year: 2025
venue: CVPR 2025
arxiv: '2411.11911'
created: '2026-12-29'
theme: prediction
task: motion-prediction
task_detail: sequential modeling of sparse behavioral modes
modalities:
- agent-tracks
- hd-map
datasets:
- Argoverse
- Argoverse 2
eval_protocol: offline
citation_count: 25
tags:
- prediction
- autonomous-driving
tldr: Generate behavioral modes sequentially so each new mode can account for the modes already generated
  rather than predicting every future independently.
---

## The Driving Problem

A fixed set of mode queries can miss rare behaviors or waste computation on redundant trajectory modes when predicting uncertain motion.

## Inputs and Outputs

The work addresses **sequential modeling of sparse behavioral modes** using **agent-tracks, hd-map**. Evaluation uses **Argoverse, Argoverse 2**.

## Architecture Intuition

Generate behavioral modes sequentially so each new mode can account for the modes already generated rather than predicting every future independently.

## How It Works

ModeSeq models the mode-generation process as a sequence. Earlier trajectory modes condition later ones, supporting sparse but diverse future proposals and subsequent trajectory scoring.

## Training and Evaluation

The paper evaluates multimodal motion forecasting with accuracy, diversity, and mode-efficiency analyses on standard driving benchmarks.

## Research Significance

ModeSeq treats multimodality as an ordered generation problem, offering an alternative to independent fixed queries used by earlier forecasters such as [[QCNet]].

## Limitations and Failure Cases

Sequential modes may share mistakes or converge on common behaviors. Diversity metrics alone do not show that rare safety-critical futures are covered.

## Source

[Original paper](https://arxiv.org/abs/2411.11911)

## See Also

[[Multimodal Prediction]] · [[Trajectory Prediction]] · [[QCNet]] · [[QCNeXt]]
