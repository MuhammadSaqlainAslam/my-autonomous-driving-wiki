---
title: MapTR
note_type: paper
authors: Bencheng Liao, Shaoyu Chen, Xinggang Wang, Tianheng Cheng, Qian Zhang, Wenyu Liu, Chang Huang
year: 2022
venue: ICLR 2023
arxiv: '2208.14437'
created: '2026-12-29'
theme: maps-localization
task: mapping
task_detail: structured online vectorized HD-map construction
modalities:
- camera
datasets:
- nuScenes
code: https://github.com/hustvl/MapTR
eval_protocol: offline
tags:
- maps-localization
- autonomous-driving
citation_count: 509
tldr: Treat each map element as an ordered point set and use map-element queries to predict vectorized
  polylines directly.
---

## The Driving Problem

Online maps need structured lane geometry, but raster segmentation requires post-processing to recover instances and topology.

## Inputs and Outputs

The work addresses **structured online vectorized HD-map construction** using **camera**. Evaluation uses **nuScenes**.

## Architecture Intuition

Treat each map element as an ordered point set and use map-element queries to predict vectorized polylines directly.

## How It Works

A camera-to-BEV encoder provides spatial features. Hierarchical map queries decode map classes and point sequences with a set-matching objective that handles equivalent point orderings.

## Training and Evaluation

MapTR evaluates vectorized online mapping on nuScenes and analyzes query design, point supervision, and architecture efficiency.

## Research Significance

MapTR made query-based vectorized map construction a mainstream alternative to raster-only online mapping and connects naturally to [[VAD]].

## Limitations and Failure Cases

Sparse or occluded lane evidence produces incomplete polylines. Point-set representations need careful handling of topology, direction, and map-instance matching.

## Source

[Original paper](https://arxiv.org/abs/2208.14437) · [Code](https://github.com/hustvl/MapTR)

## See Also

[[HD Map]] · [[Bird's-Eye View]] · [[VAD]] · [[Coordinate Frames]]
