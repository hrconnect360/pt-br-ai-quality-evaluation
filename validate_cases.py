"""Structural checks only. No live AI evaluation or fact checking."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIMENSIONS = {"accuracy", "evidence", "localization", "intent"}
REQUIRED = {"id", "focus", "prompt", "sample_answer", "expected_answer", "source", "category", "severity", "scores", "total", "decision", "rationale_en", "rationale_pt", "variants"}

def validate(cases):
    errors = []
    seen = set()
    for index, case in enumerate(cases):
        cid = case.get("id", f"row {index}")
        missing = REQUIRED - set(case)
        if missing:
            errors.append(f"{cid}: missing fields {sorted(missing)}")
            continue
        if cid in seen:
            errors.append(f"{cid}: duplicate identifier")
        seen.add(cid)
        for field in ("prompt", "sample_answer", "expected_answer", "rationale_en", "rationale_pt"):
            if not isinstance(case[field], str) or not case[field].strip():
                errors.append(f"{cid}: empty or malformed {field}")
        scores = case["scores"]
        if set(scores) != DIMENSIONS or any(type(v) is not int or not 0 <= v <= 2 for v in scores.values()):
            errors.append(f"{cid}: invalid score dimensions or range")
            continue
        total = sum(scores.values())
        if total != case["total"]:
            errors.append(f"{cid}: score total mismatch")
        if case["severity"] not in ("none", "minor", "major"):
            errors.append(f"{cid}: invalid severity")
        expected = "PASS" if total >= 7 and all(v > 0 for v in scores.values()) and case["severity"] != "major" else "FAIL"
        if expected != case["decision"]:
            errors.append(f"{cid}: decision inconsistent with rubric")
        source = case["source"]
        if not source.get("fact") or not source.get("checked"):
            errors.append(f"{cid}: incomplete evidence record")
        if source.get("url") is not None and not source["url"].startswith("https://"):
            errors.append(f"{cid}: source must be HTTPS or null")
        if len(case["variants"]) < 2:
            errors.append(f"{cid}: fewer than two suggested variants")
    return errors

if __name__ == "__main__":
    data = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))
    errors = validate(data)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS: {len(data)} synthetic cases structurally consistent.")
    print("This does not verify live AI performance, factual truth or human agreement.")
