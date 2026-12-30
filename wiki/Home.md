---
title: Autonomous Driving Wiki
note_type: navigation
created: 2026-12-24
tags: [index, meta]
tldr: Reading paths and a concept map for autonomous-driving research.
---

# Autonomous Driving Wiki

An intuition-first knowledge base for the full driving stack. Start with a driving problem, understand the representation and system pipeline, then inspect the evaluation protocol and reported numbers.

## System Map

**Sensors → Perception → Prediction → Planning → Control**

Simulation, datasets, world models, and safety evaluation connect every stage.

## Reading Paths

### 1. Modern BEV perception

[[LiDAR]] → [[PointPillars]] → [[PV-RCNN]] → [[CenterPoint]] → [[Bird's-Eye View]] → [[DETR3D]] → [[BEVFormer]] → [[StreamPETR]] → [[BEVFusion]] → [[OpenOccupancy]] → [[SurroundOcc]]

### 2. Prediction and planning

[[Trajectory Prediction]] → [[VectorNet]] → [[Wayformer]] → [[QCNet]] → [[QCNeXt]] → [[ModeSeq]] → [[NDPNet]] → [[Trajectory Planning]] → [[PDM]] → [[NAVSIM]]

### 3. End-to-end driving

[[Imitation Learning]] → [[ChauffeurNet]] → [[TransFuser]] → [[ST-P3]] → [[UniAD]] → [[VAD]] → [[VADv2]] → [[DiffusionDrive]] → [[Closed-Loop Evaluation]]

### 4. World models and language-based driving

[[World Model]] → [[GAIA-1]] → [[DriveDreamer]] → [[Drive-WM]] → [[Vista]] → [[Vision-Language-Action Model]] → [[DriveLM]] → [[DriveGPT4]] → [[LingoQA]] → [[EMMA]]

### 5. Datasets and evaluation

[[KITTI]] → [[nuScenes]] → [[Argoverse 2]] → [[Waymo Open Dataset]] → [[CARLA]] → [[Bench2Drive]] → [[Open-Loop Evaluation]] → [[Closed-Loop Evaluation]] → [[Simulation-to-Reality Gap]]

### 6. Online maps and vectorized scenes

[[HD Map]] → [[HDMapNet]] → [[MapTR]] → [[SATMapTR]] → [[VectorNet]] → [[VAD]] → [[VADv2]]

### 7. Closed-loop driving and safety

[[CARLA]] → [[TransFuser]] → [[ST-P3]] → [[VADv2]] → [[Bench2Drive]] → [[BehaviorGPT]] → [[Scenario Generation]]

### 8. Adversarial robustness and physical security

[[LiDAR]] → [[Physical Trajectory Prediction Attack]] → [[HD Map]] → [[Map Construction Physical Attacks]] → [[Closed-Loop Evaluation]]

## Research Questions

- What sensors and history does the method consume?
- What representation connects modules?
- Does evaluation measure open-loop imitation or interactive behavior?
- Which dataset version, split, and metric definition produced the number?
- What happens under occlusion, missing sensors, unusual agents, and distribution shift?

## Full Index

See [[000 Index]] for every paper and concept.
