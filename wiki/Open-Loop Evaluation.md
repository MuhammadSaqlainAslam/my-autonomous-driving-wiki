---
title: "Open-Loop Evaluation"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Compare a predicted trajectory with a recorded future without letting the prediction change the scene."
---

## Intuition

Compare a predicted trajectory with a recorded future without letting the prediction change the scene. It is efficient for imitation analysis but does not measure interactive safety.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[UniAD]] provides a concrete paper or system in which this concept appears.

## See Also

[[Collision Rate]] · [[Vehicle Dynamics]]
