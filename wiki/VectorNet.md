---
title: VectorNet
note_type: paper
authors: Jiyang Gao, Chen Sun, Hang Zhao, Yi Shen, Dragomir Anguelov, Congcong Li, Cordelia Schmid
year: 2020
venue: NeurIPS 2020
arxiv: '2005.04259'
created: '2026-12-29'
theme: prediction
task: motion-prediction
task_detail: vectorized HD-map and agent motion forecasting
modalities:
- agent-tracks
- hd-map
datasets:
- Argoverse
eval_protocol: offline
tags:
- prediction
- autonomous-driving
citation_count: 1257
tldr: Represent lanes, agents, and map elements as polylines, then learn interactions directly among their
  vector nodes.
---

## The Driving Problem

Rendering maps and trajectories into images discards geometric precision and spends computation on empty pixels.

## Inputs and Outputs

The work addresses **vectorized HD-map and agent motion forecasting** using **agent-tracks, hd-map**. Evaluation uses **Argoverse**.

## Architecture Intuition

Represent lanes, agents, and map elements as polylines, then learn interactions directly among their vector nodes.

## How It Works

Polyline subgraphs encode each vector sequence. A global interaction graph exchanges information among polylines, and a decoder predicts future agent trajectories.

## Training and Evaluation

The paper evaluates motion forecasting on Argoverse and includes comparisons with rasterized scene encodings and trajectory decoders.

## Research Significance

VectorNet helped move prediction away from raster images toward structured geometric representations, anticipating later vectorized planners such as [[VAD]].

## Limitations and Failure Cases

Vectorization assumes useful map and track inputs. Missing map elements and noisy upstream tracks can change the interaction graph.

## Source

[Original paper](https://arxiv.org/abs/2005.04259)

## See Also

[[Trajectory Prediction]] · [[HD Map]] · [[Multimodal Prediction]] · [[VAD]]
