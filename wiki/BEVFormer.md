---
title: "BEVFormer"
note_type: paper
year: 2022
venue: "ECCV 2022"
arxiv: "2203.17270"
created: 2026-12-24
theme: perception
task: "camera-only BEV perception"
modalities: [camera]
datasets: [nuScenes]
tags: [perception, autonomous-driving, camera-only]
citation_count: 0
tldr: "Learn a bird's-eye grid using spatial cross-attention across cameras and temporal self-attention across previous BEV states."
---

## The Driving Problem

Multi-camera perception needs a shared spatial representation and temporal context without relying on LiDAR.

## Inputs and Outputs

The method addresses **camera-only BEV perception** using **camera**. The reported evaluation uses **nuScenes**.

## Architecture Intuition

Learn a bird's-eye grid using spatial cross-attention across cameras and temporal self-attention across previous BEV states.

## How It Works

BEV queries gather multi-scale features from camera views using projection geometry. Ego-motion aligns historical BEV features, and task heads decode detections and map elements.

## Training and Evaluation

The paper evaluates 3D detection and map segmentation on nuScenes and includes ablations of spatial and temporal attention.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2203.17270) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Attention over many cameras and BEV cells is computationally demanding. Misestimated ego-motion or calibration can corrupt spatial and temporal alignment.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Bird's-Eye View]] · [[Temporal Fusion]] · [[Ego Motion]] · [[Camera Geometry]]
