import json
from dataclasses import asdict
from pathlib import Path
from .evaluator import Finding

def write_report(path: str | Path, result: dict) -> None:
    Path(path).write_text(json.dumps(result, indent=2), encoding="utf-8")

def redacted_finding(finding: Finding) -> dict:
    data = asdict(finding)
    data["response"] = "[redacted; inspect only within the authorized run workspace]"
    return data
