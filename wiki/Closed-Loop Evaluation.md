---
title: "Closed-Loop Evaluation"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Feed the policy's chosen action back into the environment and evaluate the resulting trajectory."
---

## Intuition

Feed the policy's chosen action back into the environment and evaluate the resulting trajectory. It exposes recovery, interaction, and error accumulation that log replay hides.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[GameFormer]] provides a concrete paper or system in which this concept appears.

## See Also

[[Open-Loop Evaluation]] · [[Collision Rate]]
