---
title: "Trajectory Planning"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "Choose a time-parametrized ego path that balances progress, safety, legality, and comfort."
---

## Intuition

Choose a time-parametrized ego path that balances progress, safety, legality, and comfort. It must respect vehicle limits and uncertainty in other agents' futures.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[PDM]] provides a concrete paper or system in which this concept appears.

## See Also

[[Closed-Loop Evaluation]] · [[Open-Loop Evaluation]]
