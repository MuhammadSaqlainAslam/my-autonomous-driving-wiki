---
title: "3D Object Detection"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Estimate oriented 3D boxes, classes, and often velocities for road users and obstacles."
---

## Intuition

Estimate oriented 3D boxes, classes, and often velocities for road users and obstacles. Unlike a 2D box, a 3D box gives the planner position, extent, and heading in a shared spatial frame.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[PointPillars]] provides a concrete paper or system in which this concept appears.

## See Also

[[Bird's-Eye View]] · [[LiDAR]]
