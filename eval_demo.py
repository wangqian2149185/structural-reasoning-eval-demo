"""Score structured answers and summarize repeated attempts."""
import argparse
import json
import math
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def within_tolerance(value, expected, tolerance):
    if type(value) not in (int, float):
        return False
    if isinstance(value, float) and not math.isfinite(value):
        return False
    return abs(Decimal(str(value)) - Decimal(str(expected))) <= Decimal(str(tolerance))


def score_attempt(fields, answer):
    if answer is None:
        return {"outcome": "no_answer"}
    if not isinstance(answer, dict):
        return {"outcome": "incorrect", "fields": dict.fromkeys(fields, False)}
    checks = {}
    for name, rule in fields.items():
        value = answer.get(name)
        expected = rule["expected"]
        if "abs_tol" in rule:
            checks[name] = within_tolerance(value, expected, rule["abs_tol"])
        else:
            checks[name] = type(value) is type(expected) and value == expected
    return {"outcome": "pass" if all(checks.values()) else "incorrect", "fields": checks}


def wilson_interval(passed, attempts):
    z = 1.959963984540054
    rate = passed / attempts
    scale = 1 + z**2 / attempts
    center = (rate + z**2 / (2 * attempts)) / scale
    half_width = z * math.sqrt(rate * (1 - rate) / attempts + z**2 / (4 * attempts**2)) / scale
    return [round(max(0, center - half_width), 4), round(min(1, center + half_width), 4)]


def summarize(fixture):
    fields = fixture["grading"]
    if not fields:
        raise ValueError("At least one field is required for scoring")
    groups = defaultdict(lambda: dict(pass_count=0, incorrect=0, no_answer=0, infra_error=0))
    outcomes = []
    for attempt in fixture["attempts"]:
        model = attempt["model"]
        counts = groups[model]
        status = attempt["status"]
        if status == "infra_error":
            counts["infra_error"] += 1
            outcome = {"outcome": "infra_error"}
        elif status == "ok":
            outcome = score_attempt(fields, attempt["answer"])
            key = "pass_count" if outcome["outcome"] == "pass" else outcome["outcome"]
            counts[key] += 1
        else:
            raise ValueError(f"Unknown attempt status: {status}")
        outcomes.append({"model": model, **outcome})
    models = {}
    for model, counts in sorted(groups.items()):
        n = counts["pass_count"] + counts["incorrect"] + counts["no_answer"]
        models[model] = {
            **counts,
            "scored": n,
            "pass_rate": round(counts["pass_count"] / n, 4) if n else None,
            "wilson_95": wilson_interval(counts["pass_count"], n) if n else None,
        }
    return {"models": models, "attempts": outcomes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path, help="JSON fixture with grading rules and attempt records")
    args = parser.parse_args()
    fixture = json.loads(args.fixture.read_text(encoding="utf-8"))
    print(json.dumps(summarize(fixture), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
