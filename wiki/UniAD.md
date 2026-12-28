---
title: UniAD
note_type: paper
authors: Yihan Hu, Jiazhi Yang, Li Chen, Keyu Li, Chonghao Sima, Xizhou Zhu, Siqi Chai, Senyao Du, Tianwei
  Lin, Wenhai Wang, Lewei Lu, Xiaosong Jia, Qiang Liu, Jifeng Dai, Yu Qiao, Hongyang Li
year: 2022
venue: CVPR 2023
arxiv: '2212.10156'
created: 2026-12-24
theme: end-to-end-driving
task: end-to-end-driving
task_detail: planning-oriented unified autonomous driving
modalities:
- camera
datasets:
- nuScenes
code: https://github.com/OpenDriveLab/UniAD
eval_protocol: open-loop
results:
- benchmark: nuScenes
  split: val
  metric: Planning L2 (average over 1s, 2s, 3s)
  value: 1.03
  unit: m
  direction: lower
  protocol: open-loop
  page: 7
  table: '7'
  evidence: UniAD 0.48 0.96 1.65 1.03 0.05 0.17 0.71 0.31
  context_evidence: Table 7. Planning.
  source: arXiv:2212.10156, Table 7; manually verified against PDF
  review_status: verified
- benchmark: nuScenes
  split: val
  metric: Planning collision rate (average over 1s, 2s, 3s)
  value: 0.0031
  unit: ratio
  direction: lower
  protocol: open-loop
  page: 7
  table: '7'
  evidence: UniAD 0.48 0.96 1.65 1.03 0.05 0.17 0.71 0.31
  context_evidence: Table 7. Planning.
  source: arXiv:2212.10156, Table 7; 0.31% converted to ratio; manually verified
  review_status: verified
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 2000
tldr: Coordinate tracking, mapping, motion forecasting, occupancy, and planning through shared query-based
  representations with planning as the final objective.
---

## The Driving Problem

A conventional stack optimizes detection, mapping, forecasting, and planning separately. Errors compound at module boundaries, and improving an intermediate metric does not necessarily improve the ego plan.

## Inputs and Outputs

Input: surround-camera images and temporal history. Intermediate outputs include tracks, map elements, future agent motion, and occupancy. Final output: an ego trajectory. The paper evaluates all modules on the nuScenes validation set.

## Architecture Intuition

Keep explicit driving tasks, but pass structured queries between them so downstream modules can use rich intermediate representations rather than only boxes or rasterized labels.

```text
Camera stream → BEV encoder
                  ├─ TrackFormer → agent queries
                  ├─ MapFormer → map queries
                  ├─ MotionFormer → future agent trajectories
                  ├─ OccFormer → occupancy
                  └─ ego query + scene context → planner
```

## How It Works

A BEV encoder produces shared spatial features. TrackFormer maintains agent identities, MapFormer represents road elements, and MotionFormer models agent-goal and agent-agent interaction. OccFormer predicts future occupied space. The planner's ego query attends to these signals and produces waypoints while planning-oriented objectives and constraints shape training.

The important distinction is that UniAD is not a single black-box sensor-to-control network. It preserves inspectable task interfaces while training them as one planning-oriented system.

## Training and Evaluation

Training jointly supervises detection, tracking, online mapping, motion forecasting, occupancy, and planning. The paper reports modular metrics for each task and ablates how preceding tasks affect planning. Planning displacement and collision rates are measured at 1, 2, and 3 seconds and averaged over that horizon.

## Key Results

| nuScenes validation planning metric | UniAD | Source |
|---|---:|---|
| L2 at 1s / 2s / 3s | 0.48 / 0.96 / 1.65 m | Table 7 |
| Average L2 | **1.03 m** | Table 7 |
| Collision rate at 1s / 2s / 3s | 0.05 / 0.17 / 0.71% | Table 7 |
| Average collision rate | **0.31%** | Table 7 |

The same paper reports **0.71 m minADE** and **1.02 m minFDE** for motion forecasting in Table 5. These are open-loop log-replay measurements; they do not show how other agents would react to the ego policy.

## Limitations and Failure Cases

Joint training requires many task annotations and a complex optimization setup. Open-loop evaluation cannot reveal error accumulation or interaction effects. The supplementary analysis identifies difficult long-tail scenes, including large trucks and trailers, where mistakes in earlier modules can still affect the plan.

## Why It Matters

UniAD made planning the organizing objective for a complete camera-based driving architecture. [[VAD]] retains that orientation while replacing dense occupancy and rasterized map computation with vectorized scene queries; [[NAVSIM]] later provides a more behavior-oriented way to compare such planners.

## See Also

[[End-to-End Driving]] · [[BEVFormer]] · [[Trajectory Prediction]] · [[Occupancy Grid]] · [[Open-Loop Evaluation]] · [[VAD]]
