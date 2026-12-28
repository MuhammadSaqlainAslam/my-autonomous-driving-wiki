---
title: "Occupancy Grid"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "A spatial grid describing whether cells are occupied and optionally their semantic class or motion."
---

## Intuition

A spatial grid describing whether cells are occupied and optionally their semantic class or motion. It represents obstacles that do not fit predefined object categories or boxes.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[SurroundOcc]] provides a concrete paper or system in which this concept appears.

## See Also

[[Multi-Object Tracking]] · [[Coordinate Frames]]
