---
description: Check 8 foundational autonomous-driving papers for new high-impact citing papers
argument-hint: "[min_citations] (default 100)"
allowed-tools: Bash(python3 agent.py citations:*)
---

If the current directory isn't the wiki repo root (no `agent.py` here), find and `cd` into it first.

Run:
```bash
python3 agent.py citations $ARGUMENTS
```

This checks PointPillars, CenterPoint, DETR3D, BEVFormer, BEVFusion, UniAD,
nuScenes, and CARLA for citing papers above the threshold. Use `/topic` for other
papers' citation graphs.

Auto-commits locally only if any new citing papers were added.

> **Git policy:** default is commit-only. Pass `--push` to `agent.py` (or push manually) to publish to `origin/main`.
