---
title: 'NDPNet: Perceiving the Near, Reasoning the Distant'
note_type: paper
authors: Hua Hu, Zikang Zhou, Qian Zhou, Zihao Wen, Junjie Hu, Xinhong Chen, Zhengmin Jiang, Yung-Hui
  Li, Jianping Wang
year: 2026
venue: CVPR 2026
technical_report: https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf
created: '2026-12-29'
theme: prediction
task: motion-prediction
task_detail: coherent long-horizon trajectory prediction with dual-stage decoding
modalities:
- agent-tracks
- hd-map
datasets:
- Argoverse 2
- Waymo Open Motion Dataset
eval_protocol: offline
tags:
- prediction
- autonomous-driving
tldr: Separate near- and distant-horizon decoding, then connect them explicitly so semantic long-horizon
  predictions remain physically coherent with near-term motion.
---

## The Driving Problem

Near-future motion depends strongly on recent dynamics, while distant futures need semantic intent. A single decoder can blur these regimes and produce kinematically inconsistent paths.

## Inputs and Outputs

The work addresses **coherent long-horizon trajectory prediction with dual-stage decoding** using **agent-tracks, hd-map**. Evaluation uses **Argoverse 2, Waymo Open Motion Dataset**.

## Architecture Intuition

Separate near- and distant-horizon decoding, then connect them explicitly so semantic long-horizon predictions remain physically coherent with near-term motion.

## How It Works

NDPNet uses specialized near- and distant-horizon pathways, a transition module for temporal bridging, and a motion-aware coherence loss that regularizes heading and kinematic evolution.

## Training and Evaluation

The paper reports state-of-the-art Argoverse 2 and WOMD results. On WOMD it reports leading minADE6 and minFDE6 at 3, 5, and 8 seconds, with sub-1.75 minFDE6 at 8 seconds.

## Research Significance

NDPNet treats horizon-dependent reasoning and temporal coherence as separate architectural requirements rather than simply extending the output length of one decoder.

## Limitations and Failure Cases

Long-horizon leaderboard accuracy does not prove calibrated intent or closed-loop safety. Coherence losses encode chosen kinematic priors that may not cover every agent or road situation.

## Source

[Original paper](https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf)

## See Also

[[Trajectory Prediction]] · [[Multimodal Prediction]] · [[ModeSeq]] · [[QCNeXt]]
