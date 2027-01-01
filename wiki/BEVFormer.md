---
title: BEVFormer
note_type: paper
authors: Zhiqi Li, Wenhai Wang, Hongyang Li, Enze Xie, Chonghao Sima, Tong Lu, Qiao Yu, Jifeng Dai
year: 2022
venue: ECCV 2022
arxiv: '2203.17270'
created: 2026-12-24
theme: perception
task: 3d-detection
task_detail: camera-only BEV perception
modalities:
- camera
datasets:
- nuScenes
code: https://github.com/fundamentalvision/BEVFormer
eval_protocol: offline
results:
- benchmark: nuScenes
  split: test
  metric: NDS
  value: 0.569
  unit: ratio
  direction: higher
  protocol: offline
  backbone: V2-99
  page: 8
  table: '1'
  evidence: BEVFormer C V2-99∗ 0.569 0.481 0.582 0.256 0.375 0.378 0.126
  context_evidence: 'Table 1: 3D detection results on nuScenes test set.'
  source: arXiv:2203.17270, Table 1; manually verified against PDF
  review_status: verified
- benchmark: nuScenes
  split: test
  metric: mAP
  value: 0.481
  unit: ratio
  direction: higher
  protocol: offline
  backbone: V2-99
  page: 8
  table: '1'
  evidence: BEVFormer C V2-99∗ 0.569 0.481 0.582 0.256 0.375 0.378 0.126
  context_evidence: 'Table 1: 3D detection results on nuScenes test set.'
  source: arXiv:2203.17270, Table 1; manually verified against PDF
  review_status: verified
tags:
- perception
- autonomous-driving
- camera-only
citation_count: 2310
tldr: Learn a bird's-eye grid using spatial cross-attention across cameras and temporal self-attention
  across previous BEV states.
---

## The Driving Problem

Each camera sees a different 2D projection of the same scene. Detection needs one metric 3D representation, while occlusion and velocity estimation benefit from previous frames. BEVFormer addresses both without LiDAR input.

## Inputs and Outputs

Input: synchronized multi-camera images, camera calibration, ego pose, and temporal history. Output: a learned BEV feature map consumed by 3D-detection and map-segmentation heads. Experiments cover nuScenes and Waymo.

## Architecture Intuition

Give each ground-plane cell a query. Let that query look only at image locations where its 3D reference points project, then let the resulting BEV grid attend to its motion-aligned past.

```text
Multi-camera features       Previous BEV
        ↓                        ↓ ego-motion alignment
Spatial cross-attention → Temporal self-attention
        ↓
Current BEV features → detection / map heads
```

## How It Works

BEV queries correspond to grid cells in ego coordinates. Spatial cross-attention uses camera intrinsics and extrinsics to project 3D reference points into valid camera views and sample multi-scale features with deformable attention. Temporal self-attention aligns the previous BEV state using ego motion and mixes it with current queries. Repeated encoder layers produce the final BEV representation.

The spatial step solves cross-camera association; the temporal step adds evidence about occluded structure and motion. They are separate mechanisms and can be ablated independently with BEVFormer-S.

## Training and Evaluation

The main experiments report nuScenes test and validation detection with NDS, mAP, and true-positive error metrics, plus map segmentation and Waymo experiments. Ablations vary temporal history, attention design, BEV resolution, backbone, and camera-extrinsic noise. The default high-resolution configuration is computationally substantial, so backbone and scale must accompany any score comparison.

## Key Results

| Configuration | NDS | mAP | Source |
|---|---:|---:|---|
| nuScenes test, V2-99 backbone | 0.569 | 0.481 | Table 1 |
| nuScenes validation, R101 backbone | 0.517 | 0.416 | Table 2 |

Temporal modeling has a particularly large effect on velocity error: the paper reports **0.378 m/s mAVE** for the V2-99 test configuration. Table 6 separately analyzes latency on a V100 across model scales; these configurations should not be collapsed into one hardware-independent FPS number.

## Limitations and Failure Cases

Calibration errors misdirect spatial sampling, and ego-pose errors misalign historical BEV features. High BEV resolution, multiple encoder layers, and multi-camera attention increase memory and latency. Camera-only detection remains sensitive to lighting, weather, and distant or heavily occluded objects.

## Why It Matters

BEVFormer established a reusable camera-to-BEV encoder rather than only a detector. Its BEV representation and query-based modules became a foundation for unified systems such as [[UniAD]] and [[VAD]].

## See Also

[[Bird's-Eye View]] · [[Temporal Fusion]] · [[Ego Motion]] · [[Camera Geometry]] · [[DETR3D]]
