---
title: "Multi-Object Tracking"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Associate detections over time and estimate persistent object states."
---

## Intuition

Associate detections over time and estimate persistent object states. Identity stability and velocity estimates matter to prediction, while false detections can create false tracks.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[CenterPoint]] provides a concrete paper or system in which this concept appears.

## See Also

[[Coordinate Frames]] · [[Trajectory Prediction]]
