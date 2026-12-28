---
title: GAIA-1
note_type: paper
authors: Anthony Hu, Lloyd Russell, Hudson Yeo, Zak Murez, George Fedoseev, Alex Kendall, Jamie Shotton,
  Gianluca Corrado
year: 2023
venue: arXiv
arxiv: '2309.17080'
created: 2026-12-24
theme: world-models
task: video-generation
task_detail: generative driving world model
modalities:
- video
- text
- action
datasets:
- proprietary driving data
eval_protocol: offline
tags:
- world-models
- autonomous-driving
citation_count: 896
tldr: Learn a generative model that predicts future driving video conditioned on past context, text, and
  vehicle actions.
---

## The Driving Problem

A driving simulator needs diverse, controllable futures that preserve visual and behavioral consistency.

## Inputs and Outputs

The method addresses **generative driving world model** using **video, text, action**. The reported evaluation uses **proprietary driving data**.

## Architecture Intuition

Learn a generative model that predicts future driving video conditioned on past context, text, and vehicle actions.

## How It Works

The system combines a learned video representation with autoregressive sequence modeling and video generation, using conditioning to control scene content and ego behavior.

## Training and Evaluation

The report presents generated driving sequences and qualitative controllability, with examples of scene, action, and text conditioning.

## Key Results

Consult the [original paper](https://arxiv.org/abs/2309.17080) for exact metric values, benchmark versions, splits, and baselines. Citation counts start at zero until the first Semantic Scholar refresh.

## Limitations and Failure Cases

Visual plausibility does not guarantee geometric or physical correctness. Proprietary training data and limited standardized metrics complicate comparison.

## Why It Matters

This note connects the method to the wider driving stack through its inputs, intermediate representations, output task, and evaluation protocol.

## See Also

[[World Model]] · [[Scenario Generation]] · [[Closed-Loop Evaluation]]
