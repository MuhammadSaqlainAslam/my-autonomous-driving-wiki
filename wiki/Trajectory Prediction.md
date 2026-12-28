---
title: "Trajectory Prediction"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Forecast other agents' future positions over a time horizon from history and scene context."
---

## Intuition

Forecast other agents' future positions over a time horizon from history and scene context. A planner needs uncertainty and interaction assumptions, not only one most-likely path.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[Wayformer]] provides a concrete paper or system in which this concept appears.

## See Also

[[Multimodal Prediction]] · [[HD Map]]
