---
title: DiffusionDrive
note_type: paper
authors: Bencheng Liao, Shaoyu Chen, Haoran Yin, Bo Jiang, Cheng Wang, Sixu Yan, Xinbang Zhang, Xiangyu
  Li, Ying Zhang, Qian Zhang, Xinggang Wang
year: 2024
venue: CVPR 2025
arxiv: '2411.15139'
created: '2026-12-29'
theme: end-to-end-driving
task: end-to-end-driving
task_detail: truncated diffusion for real-time trajectory planning
modalities:
- camera
datasets:
- nuScenes
- NAVSIM
eval_protocol: both
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 604
tldr: Use a truncated diffusion process with a strong anchored prior so only a few denoising steps are
  needed.
---

## The Driving Problem

Diffusion planners can generate diverse trajectories, but many denoising iterations conflict with real-time driving.

## Inputs and Outputs

The work addresses **truncated diffusion for real-time trajectory planning** using **camera**. Evaluation uses **nuScenes, NAVSIM**.

## Architecture Intuition

Use a truncated diffusion process with a strong anchored prior so only a few denoising steps are needed.

## How It Works

A perception encoder conditions a diffusion-based trajectory decoder. Truncated denoising generates multiple candidate plans, and a selection mechanism chooses the final trajectory.

## Training and Evaluation

The paper evaluates open-loop nuScenes and NAVSIM planning with accuracy, diversity, and runtime comparisons.

## Research Significance

DiffusionDrive made diffusion-based planning more practical by reducing inference cost while retaining multimodal trajectory generation.

## Limitations and Failure Cases

Candidate diversity does not guarantee coverage of rare safe actions. Denoising and selection add computation, and scores depend on the evaluation protocol.

## Source

[Original paper](https://arxiv.org/abs/2411.15139)

## See Also

[[Multimodal Prediction]] · [[Trajectory Planning]] · [[NAVSIM]] · [[VADv2]]
