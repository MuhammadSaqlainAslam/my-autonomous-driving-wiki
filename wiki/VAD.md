---
title: VAD
note_type: paper
authors: Bo Jiang, Shaoyu Chen, Qing Xu, Bencheng Liao, Jiajie Chen, Helong Zhou, Qian Zhang, Wenyu Liu,
  Chang Huang, Xinggang Wang
year: 2023
venue: ICCV 2023
arxiv: '2303.12077'
created: 2026-12-24
theme: end-to-end-driving
task: end-to-end-driving
task_detail: vectorized end-to-end driving
modalities:
- camera
datasets:
- nuScenes
code: https://github.com/hustvl/VAD
eval_protocol: both
results:
- benchmark: nuScenes
  split: val
  metric: Planning L2 (average over 1s, 2s, 3s)
  value: 0.72
  unit: m
  direction: lower
  protocol: open-loop
  backbone: ResNet50
  page: 6
  table: '1'
  evidence: VAD-Base 0.41 0.70 1.05 0.72 0.07 0.17 0.41 0.22 224.3 4.5
  context_evidence: Table 1. Open-loop planning performance.
  source: arXiv:2303.12077, Table 1; manually verified against PDF
  review_status: verified
- benchmark: nuScenes
  split: val
  metric: Planning collision rate (average over 1s, 2s, 3s)
  value: 0.0022
  unit: ratio
  direction: lower
  protocol: open-loop
  backbone: ResNet50
  page: 6
  table: '1'
  evidence: VAD-Base 0.41 0.70 1.05 0.72 0.07 0.17 0.41 0.22 224.3 4.5
  context_evidence: Table 1. Open-loop planning performance.
  source: arXiv:2303.12077, Table 1; 0.22% converted to ratio; manually verified
  review_status: verified
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 1095
tldr: Represent agents and map elements as vectors and use their interactions to constrain and guide ego
  trajectory planning.
---

## The Driving Problem

Dense occupancy and semantic maps are costly to compute, and a grid cell does not explicitly represent an agent instance or a lane polyline. Planning needs those structured objects to reason about collision, road boundaries, and direction.

## Inputs and Outputs

Input: multi-camera images and two seconds of history. Output: vectorized agent motion, map polylines, and a three-second ego trajectory. VAD evaluates open-loop planning on nuScenes and closed-loop driving in CARLA Town05.

## Architecture Intuition

Represent the scene as instances instead of pixels. Agent vectors describe possible futures, map vectors describe road structure, and an ego vector describes the plan. Their geometry can then be used directly in planning constraints.

```text
Camera features → BEV queries
                   ├─ agent queries → motion vectors
                   ├─ map queries → map polylines
                   └─ ego query → trajectory
                                      ↑
                collision / boundary / direction constraints
```

## How It Works

Agent and map decoders produce instance-level vectors. The planning module models ego-agent and ego-map interaction. Auxiliary losses penalize ego-agent collision, boundary overstepping, and wrong-way lane direction, alongside scene-learning and imitation losses.

VAD-Base uses 200×200 BEV queries, 100 map-vector queries with 20 points each, and 300 agent queries. VAD-Tiny reduces the BEV grid and decoder depth for faster inference.

## Training and Evaluation

The model uses ResNet50 by default and is trained for 60 epochs on eight RTX 3090 GPUs. Open-loop evaluation disables ego-status input for comparison with [[UniAD]]. Closed-loop evaluation reports Driving Score and Route Completion on CARLA Town05, so these results answer a different question from nuScenes displacement error.

## Key Results

| VAD-Base result | Value | Source |
|---|---:|---|
| nuScenes average planning L2 | **0.72 m** | Table 1 |
| nuScenes average collision rate | **0.22%** | Table 1 |
| VAD-Base inference speed | 4.5 FPS, 224.3 ms | Table 1 |
| VAD-Tiny inference speed | 16.8 FPS, 59.5 ms | Table 1 |
| CARLA Town05 Short Driving Score / Route Completion | 64.29 / 87.26 | Table 4 |

VAD and UniAD latency were measured on different GPUs—RTX 3090 and A100 respectively—so the reported speed ratio combines architecture and hardware effects.

## Limitations and Failure Cases

Vector quality bounds planning quality: missing agents or incorrect lane polylines can invalidate constraints. Open-loop collision estimates do not capture reactive behavior, and the Town05 results cover a limited simulated distribution. Comparing variants also requires checking whether ego-status information and backbone settings match.

## Why It Matters

VAD shows that a planning-oriented system can use compact geometric instances rather than dense scene rasters. Its explicit constraints connect learned representations to quantities a planner must respect, bridging [[UniAD]] and later vectorized planners.

## See Also

[[UniAD]] · [[End-to-End Driving]] · [[Trajectory Planning]] · [[HD Map]] · [[Open-Loop Evaluation]] · [[CARLA]]
