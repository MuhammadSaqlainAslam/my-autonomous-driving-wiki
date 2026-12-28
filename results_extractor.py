"""Propose and verify benchmark results from paper text.

The language model proposes rows. Verification requires quoted result and context
passages, an explicit reference to the paper's own method, and finite numeric values.
Automatically extracted rows still require human review before publication.
"""
import json
import math
import re
from pathlib import Path

import yaml

PROMPT = """You extract headline benchmark results from an autonomous-driving paper.

Return ONLY a JSON array (no prose, no code fence). Each element:
{"benchmark": "<dataset/benchmark name>", "split": "<val|test|...>", "metric": "<metric name>",
 "value_text": "<the number exactly as printed>", "unit": "<ratio|m|s|Hz|...>",
 "direction": "higher|lower", "protocol": "open-loop|closed-loop|offline",
 "backbone": "<if stated>", "page": <1-based PDF page if known>, "table": "<if stated>",
 "evidence": "<verbatim passage containing BOTH the own-method name and value_text>",
 "context_evidence": "<verbatim passage containing benchmark, split, and metric>"}

Rules:
- Only the paper's OWN main reported results, never baselines or ablations.
- The result evidence must contain the own-method name (for example UniAD or Ours) and value.
- At most 6 rows. Skip anything not explicitly printed. Never compute or estimate a number.
- Use ratio for unitless scores and fractions. Percentages are converted to ratios by code.
- direction is lower for errors/collision rates/L2, higher for accuracy/mAP/NDS/scores.
- If there are no clear headline results with both passages, return [].

PAPER TEXT:
"""

RESULT_PROTOCOLS = {"open-loop", "closed-loop", "offline"}
RESULT_DIRECTIONS = {"higher", "lower"}


def _norm(text):
    return re.sub(r"\s+", " ", str(text)).strip().lower()


def _contains_term(text, term):
    return bool(re.search(r"(?<![a-z0-9])" + re.escape(_norm(term)) + r"(?![a-z0-9])", text))


def parse_candidates(raw):
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    return [d for d in data if isinstance(d, dict)][:6] if isinstance(data, list) else []


def verify_candidates(candidates, source_text, method_terms=None):
    """Return (kept, rejected) rows after source and semantic-anchor checks."""
    source = _norm(source_text)
    terms = list(method_terms or ["ours", "our method"])
    kept, rejected = [], []
    for c in candidates:
        evidence = _norm(c.get("evidence", ""))
        context = _norm(c.get("context_evidence", ""))
        value_text = str(c.get("value_text", "")).strip()
        try:
            value = float(value_text.replace(",", "").rstrip("%"))
        except ValueError:
            rejected.append((c, "non-numeric value"))
            continue
        if not math.isfinite(value):
            rejected.append((c, "non-finite value"))
            continue
        if len(evidence) < 8 or evidence not in source:
            rejected.append((c, "evidence not found in paper text"))
            continue
        if not re.search(r"(?<![\d.])" + re.escape(_norm(value_text)) + r"(?!\d)", evidence):
            rejected.append((c, "value missing from evidence"))
            continue
        if not any(_contains_term(evidence, term) for term in terms if str(term).strip()):
            rejected.append((c, "own-method anchor missing from result evidence"))
            continue
        if len(context) < 8 or context not in source:
            rejected.append((c, "context evidence not found in paper text"))
            continue
        missing_context = [
            key for key in ("benchmark", "split", "metric")
            if not _contains_term(context, c.get(key, ""))
        ]
        if missing_context:
            rejected.append((c, "context missing " + "/".join(missing_context)))
            continue
        direction = str(c.get("direction", "")).lower()
        protocol = str(c.get("protocol", "")).lower()
        if direction not in RESULT_DIRECTIONS or protocol not in RESULT_PROTOCOLS:
            rejected.append((c, "invalid direction or protocol"))
            continue
        is_percent = value_text.rstrip().endswith("%")
        unit = "ratio" if is_percent else str(c.get("unit", "ratio")).strip()
        kept.append({
            "benchmark": str(c["benchmark"]).strip(),
            "split": str(c["split"]).strip(),
            "metric": str(c["metric"]).strip(),
            "value": value / 100 if is_percent else value,
            "unit": unit,
            "direction": direction,
            "protocol": protocol,
            "backbone": str(c.get("backbone", "")).strip(),
            "page": c.get("page") if isinstance(c.get("page"), int) else None,
            "table": str(c.get("table", "")).strip(),
            "evidence": str(c["evidence"]).strip(),
            "context_evidence": str(c["context_evidence"]).strip(),
            "source": "paper text (auto-extracted; human review required)",
            "review_status": "pending",
        })
    return kept, rejected


def write_results(note_path, rows):
    """Insert `results:` and evaluation metadata into frontmatter once."""
    path = Path(note_path)
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m or not rows or re.search(r"^results:", m.group(1), re.M):
        return False
    protocols = {r["protocol"] for r in rows if r["protocol"] in {"open-loop", "closed-loop"}}
    extra = ""
    if not re.search(r"^eval_protocol:", m.group(1), re.M) and protocols:
        extra += "eval_protocol: " + (next(iter(protocols)) if len(protocols) == 1 else "both") + "\n"
    clean = [{k: v for k, v in r.items() if v not in ("", None)} for r in rows]
    block = "results:\n" + "".join("  " + line + "\n" for line in yaml.safe_dump(clean, sort_keys=False, allow_unicode=True).splitlines())
    path.write_text(f"---\n{m.group(1)}\n{extra}{block}---\n{text[m.end():]}", encoding="utf-8")
    return True
