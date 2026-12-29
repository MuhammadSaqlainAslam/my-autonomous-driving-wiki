---
title: PointPillars
note_type: paper
authors: Alex H. Lang, Sourabh Vora, Holger Caesar, Lubing Zhou, Jiong Yang, Oscar Beijbom
year: 2019
venue: CVPR 2019
arxiv: '1812.05784'
created: 2026-12-24
theme: perception
task: 3d-detection
task_detail: 3D object detection
modalities:
- lidar
datasets:
- KITTI
code: https://github.com/nutonomy/second.pytorch
eval_protocol: offline
results:
- benchmark: KITTI BEV
  split: test
  metric: mAP (moderate mean across car, pedestrian, cyclist)
  value: 0.6619
  unit: ratio
  direction: higher
  protocol: offline
  page: 6
  table: '1'
  evidence: PointPillars Lidar 62 66.19 88.35 86.10 79.83 58.66 50.23 47.19 79.14 62.25 56.00
  context_evidence: Table 1. Results on the KITTI test BEV detection benchmark.
  source: arXiv:1812.05784, Table 1; 66.19% converted to ratio; manually verified
  review_status: verified
- benchmark: KITTI 3D
  split: test
  metric: mAP (moderate mean across car, pedestrian, cyclist)
  value: 0.592
  unit: ratio
  direction: higher
  protocol: offline
  page: 6
  table: '2'
  evidence: PointPillars Lidar 62 59.20 79.05 74.99 68.30 52.08 43.53 41.49 75.78 59.07 52.92
  context_evidence: Table 2. Results on the KITTI test 3D detection benchmark.
  source: arXiv:1812.05784, Table 2; 59.20% converted to ratio; manually verified
  review_status: verified
tags:
- perception
- autonomous-driving
- 3d
citation_count: 5171
tldr: Organize points into vertical pillars and learn a 2D pseudo-image representation for a standard
  detection backbone.
---

## The Driving Problem

A LiDAR detector must turn a sparse, unordered point cloud into oriented 3D boxes quickly enough to run with the rest of the driving stack. Voxel methods preserve 3D structure but spend computation on many empty vertical cells.

## Inputs and Outputs

Input: a LiDAR point cloud, with point coordinates and reflectance. Output: class scores and oriented 3D boxes for vehicles, pedestrians, and cyclists. The paper evaluates on KITTI's BEV and 3D benchmarks.

## Architecture Intuition

Collapse the vertical dimension immediately. A pillar is still a spatial bin, but there is only one bin per ground-plane cell, so the learned representation can become a 2D image.

```text
Point cloud
   ↓ group into vertical pillars
Per-point features → PointNet → one feature vector per occupied pillar
   ↓ scatter by ground-plane position
2D pseudo-image → convolutional backbone → 3D detection heads
```

## How It Works

Points in each pillar are augmented with offsets from the pillar center and geometric context. A shared point encoder produces a fixed-size pillar embedding independent of the number of points. Scattering places these embeddings at their ground-plane coordinates, allowing a conventional 2D convolutional backbone and SSD-style detection head to operate on the pseudo-image.

This removes explicit 3D convolution while retaining the spatial location needed for detection. It also makes runtime depend mainly on occupied pillars and the 2D backbone rather than a dense 3D volume.

## Training and Evaluation

The paper uses KITTI's easy, moderate, and hard strata and official BEV/3D average-precision protocols. Ground-truth database sampling, local box augmentation, and global point-cloud transforms expand the training distribution. Runtime is measured on an Intel i7 and NVIDIA 1080 Ti, including a TensorRT deployment discussion.

## Key Results

| Reported result | Value | Source |
|---|---:|---|
| KITTI test BEV mAP, moderate mean across three classes | 66.19% | Table 1 |
| KITTI test 3D mAP, moderate mean across three classes | 59.20% | Table 2 |
| Reported inference speed | 62 Hz | Tables 1–2 |

The detailed runtime breakdown totals **16.2 ms** for the analyzed pipeline. These measurements come from a desktop GPU and KITTI's front-camera-visible point subset; they are not embedded-vehicle latency guarantees.

## Limitations and Failure Cases

The paper reports false negatives for distant or occluded objects, confusion between pedestrians and cyclists, and confusion with narrow structures such as poles. Fixed-size pillars also trade away fine vertical detail, and runtime changes with range, point density, hardware, and batch settings.

## Why It Matters

PointPillars made a learned BEV representation practical with ordinary 2D convolution. Later center-based systems reuse pillar or voxel BEV encoders while replacing the anchor-heavy detection head, including [[CenterPoint]].

## See Also

[[Bird's-Eye View]] · [[3D Object Detection]] · [[LiDAR]] · [[CenterPoint]]
