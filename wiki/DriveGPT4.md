---
title: DriveGPT4
note_type: paper
authors: Zhenhua Xu, Yujia Zhang, Enze Xie, Zhen Zhao, Yong Guo, Kwan-Yee. K. Wong, Zhenguo Li, Hengshuang
  Zhao
year: 2023
venue: IEEE RA-L 2024
arxiv: '2310.01412'
created: '2026-12-29'
theme: vlm-vla-driving
task: driving-reasoning
task_detail: interpretable end-to-end driving with a large language model
modalities:
- camera
- text
datasets:
- BDD-X
eval_protocol: offline
tags:
- vlm-vla-driving
- autonomous-driving
citation_count: 894
tldr: Use a multimodal language model to generate driving actions together with natural-language explanations.
---

## The Driving Problem

A driving policy is difficult to inspect when it outputs only control actions without describing relevant scene evidence or intent.

## Inputs and Outputs

The work addresses **interpretable end-to-end driving with a large language model** using **camera, text**. Evaluation uses **BDD-X**.

## Architecture Intuition

Use a multimodal language model to generate driving actions together with natural-language explanations.

## How It Works

Video features and task prompts enter a large language model. Fine-tuning teaches the model to answer driving questions and produce interpretable action-related outputs from video context.

## Training and Evaluation

The work evaluates driving question answering and action-related tasks on BDD-X and compares language-model variants and supervision.

## Research Significance

DriveGPT4 illustrates the appeal and evaluation challenge of combining driving actions with language-based interpretability.

## Limitations and Failure Cases

An explanation can sound plausible without being faithful to the policy's internal decision. Language metrics and action accuracy must be evaluated separately.

## Source

[Original paper](https://arxiv.org/abs/2310.01412)

## See Also

[[Vision-Language-Action Model]] · [[End-to-End Driving]] · [[DriveLM]] · [[Closed-Loop Evaluation]]
