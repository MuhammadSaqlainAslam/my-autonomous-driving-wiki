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

[[LiDAR]] → [[3D Object Detection]] → [[PointPillars]] → [[CenterPoint]] → [[Bird's-Eye View]] → [[DETR3D]] → [[BEVFormer]] → [[BEVFusion]] → [[Occupancy Grid]] → [[SurroundOcc]]

### 2. Prediction and planning

[[Trajectory Prediction]] → [[Wayformer]] → [[Motion Transformer]] → [[GameFormer]] → [[Trajectory Planning]] → [[PDM]] → [[nuPlan]] → [[NAVSIM]]

### 3. End-to-end driving

[[Imitation Learning]] → [[Covariate Shift]] → [[ChauffeurNet]] → [[Learning from All Vehicles]] → [[UniAD]] → [[VAD]] → [[Closed-Loop Evaluation]]

### 4. World models and language-based driving

[[World Model]] → [[GAIA-1]] → [[DriveDreamer]] → [[Vision-Language-Action Model]] → [[DriveLM]] → [[EMMA]]

### 5. Datasets and evaluation

[[nuScenes]] → [[Waymo Open Dataset]] → [[CARLA]] → [[Open-Loop Evaluation]] → [[Closed-Loop Evaluation]] → [[Simulation-to-Reality Gap]]

## Research Questions

- What sensors and history does the method consume?
- What representation connects modules?
- Does evaluation measure open-loop imitation or interactive behavior?
- Which dataset version, split, and metric definition produced the number?
- What happens under occlusion, missing sensors, unusual agents, and distribution shift?

## Full Index

See [[000 Index]] for every paper and concept.
