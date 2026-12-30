---
title: 'SATMapTR: Satellite Image Enhanced Online HD Map Construction'
note_type: paper
authors: Bingyuan Huang, Guanyi Zhao, Qian Xu, Yang Lou, Yung-Hui Li, Jianping Wang
year: 2025
venue: arXiv
arxiv: '2512.11319'
created: '2026-12-29'
theme: maps-localization
task: mapping
task_detail: satellite-image-enhanced online HD-map construction
modalities:
- camera
- satellite-image
datasets:
- online HD-map benchmarks
eval_protocol: offline
citation_count: 3
tags:
- maps-localization
- autonomous-driving
tldr: Use satellite imagery as complementary global context for local online HD-map construction instead
  of relying only on the ego vehicle's current view.
---

## The Driving Problem

Vehicle sensors have limited range and suffer occlusion, while satellite imagery offers broad road context that can be stale or misaligned with the current scene.

## Inputs and Outputs

The work addresses **satellite-image-enhanced online HD-map construction** using **camera, satellite-image**. Evaluation uses **online HD-map benchmarks**.

## Architecture Intuition

Use satellite imagery as complementary global context for local online HD-map construction instead of relying only on the ego vehicle's current view.

## How It Works

SATMapTR aligns satellite context with ego-centric map queries and fuses it with onboard features to improve vectorized road-element prediction.

## Training and Evaluation

The paper evaluates online HD-map construction with satellite augmentation and analyzes alignment, map quality, and fusion choices.

## Research Significance

SATMapTR connects global aerial context with local vectorized mapping, extending the online mapping direction established by [[MapTR]].

## Limitations and Failure Cases

Registration errors, satellite age, resolution, cloud cover, and road changes can introduce incorrect priors. Satellite context should not override contradictory current observations.

## Source

[Original paper](https://arxiv.org/abs/2512.11319)

## See Also

[[HD Map]] · [[MapTR]] · [[HDMapNet]] · [[Camera-LiDAR Fusion]]
