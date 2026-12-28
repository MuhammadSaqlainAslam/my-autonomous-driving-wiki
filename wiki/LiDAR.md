---
title: "LiDAR"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "An active sensor that estimates distance from laser returns."
---

## Intuition

An active sensor that estimates distance from laser returns. It provides direct geometry but produces sparse, irregular point clouds whose density changes with range and surface properties.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[PointPillars]] provides a concrete paper or system in which this concept appears.

## See Also

[[Camera Geometry]] · [[Sensor Calibration]]
