---
title: 'QCNet: Query-Centric Trajectory Prediction'
note_type: paper
authors: Zikang Zhou, Jianping Wang, Yung-Hui Li, Yu-Kai Huang
year: 2023
venue: CVPR 2023
technical_report: https://openaccess.thecvf.com/content/CVPR2023/papers/Zhou_Query-Centric_Trajectory_Prediction_CVPR_2023_paper.pdf
created: '2026-12-29'
theme: prediction
task: motion-prediction
task_detail: query-centric streaming multi-agent trajectory prediction
modalities:
- agent-tracks
- hd-map
datasets:
- Argoverse
- Argoverse 2
code: https://github.com/ZikangZhou/QCNet
eval_protocol: offline
tags:
- prediction
- autonomous-driving
tldr: Encode scene elements in invariant local spacetime frames so past computation can be reused, then
  generate trajectory proposals before refining them with better anchors.
---

## The Driving Problem

Online prediction repeatedly re-normalizes and re-encodes the scene as the observation window moves, while long-horizon futures remain highly multimodal.

## Inputs and Outputs

The work addresses **query-centric streaming multi-agent trajectory prediction** using **agent-tracks, hd-map**. Evaluation uses **Argoverse, Argoverse 2**.

## Architecture Intuition

Encode scene elements in invariant local spacetime frames so past computation can be reused, then generate trajectory proposals before refining them with better anchors.

## How It Works

Query-centric scene encoding shares invariant features across target agents. Anchor-free recurrent queries propose futures, and anchor-based queries refine them, supporting streaming encoding and parallel multi-agent decoding.

## Training and Evaluation

QCNet reports first-place Argoverse 1 and Argoverse 2 motion-forecasting results across the paper's main metrics, with analyses of streaming and multimodal decoding.

## Research Significance

QCNet connected efficient online scene encoding with strong multimodal forecasting. [[QCNeXt]] later extended this query-centric direction to joint multi-agent prediction.

## Limitations and Failure Cases

Invariant encoding still depends on accurate tracks and maps. Streaming reuse reduces computation but does not remove interaction uncertainty or long-horizon behavior ambiguity.

## Source

[Original paper](https://openaccess.thecvf.com/content/CVPR2023/papers/Zhou_Query-Centric_Trajectory_Prediction_CVPR_2023_paper.pdf) · [Code](https://github.com/ZikangZhou/QCNet)

## See Also

[[Trajectory Prediction]] · [[Multimodal Prediction]] · [[QCNeXt]] · [[Argoverse 2]]
