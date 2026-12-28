---
title: "Camera Geometry"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "The projection model relating 3D world points to image pixels through intrinsic and extrinsic parameters."
---

## Intuition

The projection model relating 3D world points to image pixels through intrinsic and extrinsic parameters. Multi-camera 3D methods use it to sample image evidence at spatial hypotheses.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[DETR3D]] provides a concrete paper or system in which this concept appears.

## See Also

[[Sensor Calibration]] · [[Camera-LiDAR Fusion]]
