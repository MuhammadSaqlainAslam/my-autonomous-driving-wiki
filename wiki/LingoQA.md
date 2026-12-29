---
title: LingoQA
note_type: paper
authors: Ana-Maria Marcu, Long Chen, Jan Hünermann, Alice Karnsund, Benoit Hanotte, Prajwal Chidananda,
  Saurabh Nair, Vijay Badrinarayanan, Alex Kendall, Jamie Shotton, Elahe Arani, Oleg Sinavski
year: 2023
venue: ECCV 2024
arxiv: '2312.14115'
created: '2026-12-29'
theme: vlm-vla-driving
task: driving-reasoning
task_detail: visual question answering for autonomous driving
modalities:
- camera
- text
datasets:
- LingoQA
code: https://github.com/wayveai/LingoQA
eval_protocol: offline
tags:
- vlm-vla-driving
- autonomous-driving
citation_count: 260
tldr: Build a driving video question-answering benchmark with questions targeting perception, reasoning,
  and action justification.
---

## The Driving Problem

Driving-language evaluations can reward generic fluent answers without testing whether a model attended to the actual video evidence.

## Inputs and Outputs

The work addresses **visual question answering for autonomous driving** using **camera, text**. Evaluation uses **LingoQA**.

## Architecture Intuition

Build a driving video question-answering benchmark with questions targeting perception, reasoning, and action justification.

## How It Works

The dataset pairs driving video with human questions and answers. Baseline video-language models are evaluated using language scores and human-oriented analysis of grounding and hallucination.

## Training and Evaluation

LingoQA evaluates answer quality and truthfulness across driving-reasoning categories and compares multimodal model behavior.

## Research Significance

LingoQA made hallucination and evidence grounding central to driving-language evaluation rather than relying only on answer fluency.

## Limitations and Failure Cases

Automatic language metrics do not fully measure visual grounding. Dataset question style and annotation choices shape model performance.

## Source

[Original paper](https://arxiv.org/abs/2312.14115) · [Code](https://github.com/wayveai/LingoQA)

## See Also

[[Vision-Language-Action Model]] · [[DriveLM]] · [[Closed-Loop Evaluation]]
