"""
build_wiki.py — PDF → wiki note converter
Reads unprocessed PDFs from raw/, extracts text with PyMuPDF,
sends to Claude to generate a structured Obsidian note,
and writes the result to wiki/.

Usage:
    python3 build_wiki.py          # process all unmatched PDFs
    python3 build_wiki.py UniAD.pdf  # process one specific PDF
"""

import anthropic
import os
import re
import sys
from pathlib import Path

# Wiki location: override with WIKI_VAULT env var; defaults to this file's directory.
VAULT = Path(os.environ.get("WIKI_VAULT", Path(__file__).resolve().parent))
RAW   = VAULT / "raw"
WIKI  = VAULT / "wiki"


def _strip_md_fence(text: str) -> str:
    """Strip leading/trailing markdown code fences that the API
    sometimes wraps responses in.

    Handles ```markdown ... ```, ```md ... ```, and bare ``` ... ```.
    """
    text = text.strip()
    # Remove opening fence (```markdown, ```md, ```)
    text = re.sub(r'^```(?:markdown|md|)[\r\n]+', '', text, flags=re.IGNORECASE)
    # Remove closing fence
    text = re.sub(r'[\r\n]+```\s*$', '', text)
    return text.strip() + '\n'

_PROJECT = os.environ.get("ANTHROPIC_VERTEX_PROJECT_ID")
_REGION  = os.environ.get("VERTEX_REGION_CLAUDE_4_6_SONNET", "europe-west1")
_MODEL   = os.environ.get("ANTHROPIC_DEFAULT_SONNET_MODEL", "claude-sonnet-4-6")

client = (
    anthropic.AnthropicVertex(project_id=_PROJECT, region=_REGION)
    if _PROJECT
    else anthropic.Anthropic()
)

SYSTEM = """\
You are an autonomous-driving research writer. Explain the concrete driving problem first,
then the system intuition, and introduce equations only after the pipeline is clear.

Given extracted text from a research paper, produce a complete Obsidian note:

---
title: <Full Paper Title>
note_type: paper
authors: <Author1, Author2, ...>
year: <YYYY>
venue: <peer-reviewed venue if stated, else omit>
arxiv: <verified arXiv ID printed in the source, else omit>
theme: <perception|sensor-fusion|prediction|planning-control|end-to-end-driving|world-models|vlm-vla-driving|maps-localization|simulation|datasets-benchmarks|safety-deployment>
task: <specific driving task>
modalities: [<camera, lidar, radar, hd-map, ...>]
datasets: [<evaluation datasets>]
code: <public repository URL if printed in the source, else omit>
eval_protocol: <open-loop|closed-loop|both, only if the paper states it, else omit>
results: <optional YAML list of the paper's OWN printed headline numbers, each with benchmark, split, metric, value, direction (higher|lower), protocol; omit the whole key if unsure, never estimate>
tags: [<lowercase-hyphenated tags>]
citation_count: 0
tldr: <One sentence naming the problem, method, and a reported result when available>
---

## The Driving Problem
<The operational problem and a concrete failure mode>

## Inputs and Outputs
<Sensors, history, maps, outputs, coordinate frames, and frequency when reported>

## Architecture Intuition
<Complete pipeline in plain language>

## How It Works
<Modules, representation, temporal modeling, fusion, losses, then essential equations>

## Training and Evaluation
<Datasets, splits, annotations, baselines, and open-loop versus closed-loop protocol>

## Key Results
<Only reported numbers, with metric, split, units, and baseline; never invent results>

## Limitations and Failure Cases
<Weather, occlusion, long-tail events, latency, generalization, and safety limitations>

## Why It Matters
<Connection to the autonomous-driving stack and subsequent work>

## See Also
<Only [[wikilinks]] to relevant concept or paper notes>

Rules:
- Use lowercase hyphenated tags and a single theme from the list above.
- Never invent authors, IDs, repositories, benchmark numbers, or implementation details.
- Mark information unavailable in the extracted source as "Not reported" instead of guessing.
- Do not wrap output in a code block.
"""

NOTE_PROMPT = """\
Paper text (may be truncated to first ~12 000 characters):

{text}

Write the complete wiki note for this paper.
"""


def extract_pdf_text(pdf_path: Path, max_chars: int = 12_000) -> str:
    """Extract text from a PDF using PyMuPDF, stopping at max_chars."""
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(str(pdf_path))
        parts = []
        total = 0
        for page in doc:
            chunk = page.get_text()
            parts.append(chunk)
            total += len(chunk)
            if total >= max_chars:
                break
        doc.close()
        return "".join(parts)[:max_chars]
    except Exception as e:
        raise RuntimeError(f"PDF extraction failed for {pdf_path.name}: {e}") from e


def stem_to_wiki_title(stem: str) -> str:
    """Convert a filename stem to a plausible wiki note title for duplicate checking."""
    return stem.replace("_", " ").replace("-", " ")


def already_in_wiki(pdf_path: Path) -> bool:
    """Return True if a matching wiki note already exists for this PDF."""
    stem_lower = pdf_path.stem.lower().replace("_", "").replace("-", "").replace(" ", "")
    for note in WIKI.glob("*.md"):
        note_lower = note.stem.lower().replace("_", "").replace("-", "").replace(" ", "")
        if stem_lower in note_lower or note_lower in stem_lower:
            return True
    return False


def generate_note(pdf_path: Path) -> str:
    """Call Claude to generate a wiki note from the PDF text."""
    text = extract_pdf_text(pdf_path)
    if not text.strip():
        raise RuntimeError(f"No text extracted from {pdf_path.name}")

    response = client.messages.create(
        model=_MODEL,
        max_tokens=4096,
        system=[{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": NOTE_PROMPT.format(text=text)}],
    )
    return _strip_md_fence(response.content[0].text)


def note_filename_from_content(content: str, fallback: str) -> str:
    """Extract the title from YAML frontmatter to use as the filename."""
    m = re.search(r"^title:\s*(.+)$", content, re.MULTILINE)
    if m:
        title = m.group(1).strip().strip('"').strip("'")
        # Sanitise for filesystem
        title = re.sub(r'[<>:"/\\|?*]', "", title)
        return title + ".md"
    return fallback + ".md"


def process_pdf(pdf_path: Path) -> dict:
    """Process one PDF: extract → generate → write. Returns status dict."""
    if already_in_wiki(pdf_path):
        return {"pdf": pdf_path.name, "status": "skipped", "reason": "already in wiki"}

    print(f"  Processing {pdf_path.name}…")
    try:
        content  = generate_note(pdf_path)
        filename = note_filename_from_content(content, pdf_path.stem)
        out_path = WIKI / filename

        if out_path.exists():
            return {"pdf": pdf_path.name, "status": "skipped", "reason": f"{filename} already exists"}

        out_path.write_text(content, encoding="utf-8")
        print(f"    ✓ wrote {filename}")
        return {"pdf": pdf_path.name, "status": "written", "path": str(out_path)}
    except Exception as e:
        print(f"    ✗ {e}")
        return {"pdf": pdf_path.name, "status": "error", "error": str(e)}


def main():
    if len(sys.argv) > 1:
        # Process specific PDFs named on the command line
        targets = [RAW / arg for arg in sys.argv[1:]]
    else:
        # Process every PDF in raw/ that lacks a matching wiki note
        targets = [p for p in sorted(RAW.glob("*.pdf")) if not already_in_wiki(p)]

    if not targets:
        print("build_wiki.py: nothing to process.")
        return

    print(f"build_wiki.py: processing {len(targets)} PDF(s)…")
    results = [process_pdf(p) for p in targets]

    written  = [r for r in results if r["status"] == "written"]
    skipped  = [r for r in results if r["status"] == "skipped"]
    errors   = [r for r in results if r["status"] == "error"]

    print(f"\nDone — {len(written)} written, {len(skipped)} skipped, {len(errors)} errors")
    for r in errors:
        print(f"  ✗ {r['pdf']}: {r.get('error', '?')}")


if __name__ == "__main__":
    main()
