---
title: "Camera-LiDAR Fusion"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Combine camera appearance with LiDAR geometry at raw, feature, or decision level."
---

## Intuition

Combine camera appearance with LiDAR geometry at raw, feature, or decision level. The design must handle different density, field of view, noise, and failure modes.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[BEVFusion]] provides a concrete paper or system in which this concept appears.

## See Also

[[Temporal Fusion]] · [[Ego Motion]]
