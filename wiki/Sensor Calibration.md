---
title: "Sensor Calibration"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Estimation and maintenance of intrinsic and extrinsic sensor parameters plus time alignment."
---

## Intuition

Estimation and maintenance of intrinsic and extrinsic sensor parameters plus time alignment. Small angular or timing errors can become large spatial errors at long range.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[DETR3D]] provides a concrete paper or system in which this concept appears.

## See Also

[[Camera-LiDAR Fusion]] · [[Temporal Fusion]]
