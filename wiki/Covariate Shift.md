---
title: "Covariate Shift"
note_type: concept
created: 2026-12-24
theme: foundations
tags: [glossary, foundations]
tldr: "A mismatch between training and deployment inputs."
---

## Intuition

A mismatch between training and deployment inputs. In driving, small policy errors can create new states, which induce further errors in a closed loop.

## Why It Matters in Driving

Treat this as a systems concept: its input, coordinate frame, timestamp, uncertainty, and downstream consumer all matter. A benchmark improvement is useful only when the evaluation protocol matches the intended driving task.

## Example Connection

[[ChauffeurNet]] provides a concrete paper or system in which this concept appears.

## See Also

[[Simulation-to-Reality Gap]] · [[Scenario Generation]]
