---
title: ChauffeurNet
note_type: paper
authors: Mayank Bansal, Alex Krizhevsky, Abhijit Ogale
year: 2018
venue: arXiv
arxiv: '1812.03079'
created: 2026-12-24
theme: end-to-end-driving
task: end-to-end-driving
task_detail: imitation-learning driving policy
modalities:
- rendered-scene
- route
datasets:
- proprietary driving data
eval_protocol: both
tags:
- end-to-end-driving
- autonomous-driving
citation_count: 972
tldr: Train a mid-level policy on a top-down scene representation with targeted perturbations and auxiliary
  reasoning losses.
---

## The Driving Problem

Pure behavioral cloning can learn average demonstrations yet fail after small errors move the vehicle away from the training distribution.

## Inputs and Outputs

The method addresses **imitation-learning driving policy** using **rendered-scene, route**. The reported evaluation uses **proprietary driving data**.

## Architecture Intuition

Train a mid-level policy on a top-down scene representation with targeted perturbations and auxiliary reasoning losses.

## How It Works

The network consumes rendered agents, map, traffic controls, and route, then predicts waypoints and auxiliary outputs. Chauffeur-style perturbations expose the learner to recovery situations.

## Training and Evaluation

The paper studies real and simulated driving, perturbation robustness, and difficult traffic situations using the authors' internal evaluation setup.

## Key Results

Consult the [original paper](https://arxiv.org/abs/1812.03079) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

A privileged scene renderer hides some perception difficulty. Proprietary data and evaluation make direct comparison and reproduction difficult.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[Imitation Learning]] · [[Covariate Shift]] · [[Trajectory Planning]]
