---
title: "Bird's-Eye View"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "A top-down spatial representation in which image or point features occupy ground-plane cells."
---

## Intuition

A top-down spatial representation in which image or point features occupy ground-plane cells. It gives multiple sensors and tasks a common geometry for detection, mapping, occupancy, and planning.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[PointPillars]] provides a concrete paper or system in which this concept appears.

## See Also

[[LiDAR]] · [[Camera Geometry]]
