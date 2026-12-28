---
title: "Ego Motion"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "The ego vehicle's change of pose between observations."
---

## Intuition

The ego vehicle's change of pose between observations. Compensating for it separates sensor movement from the movement of other road users.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[BEVFormer]] provides a concrete paper or system in which this concept appears.

## See Also

[[Occupancy Grid]] · [[Multi-Object Tracking]]
