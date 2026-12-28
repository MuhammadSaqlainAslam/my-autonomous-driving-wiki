---
title: "Coordinate Frames"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Named reference systems such as sensor, ego, local map, and global coordinates."
---

## Intuition

Named reference systems such as sensor, ego, local map, and global coordinates. Every geometric value should carry an explicit frame and timestamp before transformation.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[nuScenes]] provides a concrete paper or system in which this concept appears.

## See Also

[[Trajectory Prediction]] · [[Multimodal Prediction]]
