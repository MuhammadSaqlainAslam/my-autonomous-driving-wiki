---
title: 'GREATEN: Geometry Reinforced Efficient Attention Tuning Equipped with Normals for Robust Stereo
  Matching'
note_type: paper
authors: Jiahao Li, Xinhong Chen, Zhengmin Jiang, Cheng Huang, Yung-Hui Li, Jianping Wang
year: 2026
venue: arXiv
arxiv: '2604.09142'
created: '2026-12-29'
theme: perception
task: depth-estimation
task_detail: normal-guided geometry-reinforced stereo attention tuning
modalities:
- stereo-camera
datasets:
- standard stereo-matching benchmarks
eval_protocol: offline
citation_count: 0
tags:
- perception
- autonomous-driving
tldr: Add surface-normal geometry as an explicit cue while retaining efficient attention tuning for stereo
  matching.
---

## The Driving Problem

Stereo correspondence remains unreliable around slanted surfaces, depth discontinuities, and difficult geometry where appearance features alone are ambiguous.

## Inputs and Outputs

The work addresses **normal-guided geometry-reinforced stereo attention tuning** using **stereo-camera**. Evaluation uses **standard stereo-matching benchmarks**.

## Architecture Intuition

Add surface-normal geometry as an explicit cue while retaining efficient attention tuning for stereo matching.

## How It Works

GREATEN integrates normal-derived geometric features with attention-tuned stereo representations, using geometry to reinforce correspondence and robustness.

## Training and Evaluation

The work evaluates stereo-matching robustness and generalization with ablations of normal guidance and geometric attention tuning.

## Research Significance

GREATEN extends [[GREAT]] by bringing explicit surface geometry into efficient stereo attention, strengthening the link between learned matching and 3D structure.

## Limitations and Failure Cases

Normal estimates can be noisy near edges and weak-texture regions. Stereo geometry remains sensitive to calibration and camera configuration.

## Source

[Original paper](https://arxiv.org/abs/2604.09142)

## See Also

[[GREAT]] · [[Camera Geometry]] · [[Sensor Calibration]] · [[3D Object Detection]]
