"""Validate JSONL records for required billing resolution schema fields."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

REQUIRED_KEYS = {"dispute_id", "prompt", "expected_action", "route"}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()

    count = 0
    with args.input.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            if not line.strip():
                continue
            obj = json.loads(line)
            missing = REQUIRED_KEYS - set(obj.keys())
            if missing:
                raise ValueError(f"Line {line_no} missing keys: {sorted(missing)}")
            count += 1
    print(f"OK: validated {count} records in {args.input}")


if __name__ == "__main__":
    main()
