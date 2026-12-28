---
title: "Temporal Fusion"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Aggregate information across frames after compensating for ego and agent motion."
---

## Intuition

Aggregate information across frames after compensating for ego and agent motion. History can reveal occluded structure and velocity but can also smear moving objects when alignment is wrong.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[BEVFormer]] provides a concrete paper or system in which this concept appears.

## See Also

[[Ego Motion]] · [[Occupancy Grid]]
