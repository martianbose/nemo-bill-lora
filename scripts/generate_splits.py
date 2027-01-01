"""Generate deterministic synthetic billing dispute splits with zero ID overlap."""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

RESOLUTIONS = [
    ("duplicate_charge", "refund_full", "auto_approve"),
    ("fx_rounding", "credit_delta", "deterministic_rule"),
    ("tier_mismatch", "recalculate_invoice", "review_queue"),
    ("proration_error", "issue_credit_memo", "auto_approve"),
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, default=Path("data"))
    parser.add_argument("--total", type=int, default=300)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    args.out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    for i in range(args.total):
        reason, action, route = RESOLUTIONS[i % len(RESOLUTIONS)]
        amount = round(rng.uniform(12.0, 2400.0), 2)
        rows.append({
            "dispute_id": f"DSP-{i:05d}",
            "prompt": f"Dispute {reason} on invoice amount {amount:.2f}",
            "expected_action": action,
            "route": route,
        })

    rng.shuffle(rows)
    n_train = int(0.7 * len(rows))
    n_val = int(0.15 * len(rows))

    splits = {
        "train.jsonl": rows[:n_train],
        "val.jsonl": rows[n_train:n_train + n_val],
        "test.jsonl": rows[n_train + n_val:],
    }
    for fname, records in splits.items():
        path = args.out_dir / fname
        with path.open("w", encoding="utf-8") as f:
            for rec in records:
                f.write(json.dumps(rec) + "\n")
        print(f"Wrote {len(records)} rows to {path}")


if __name__ == "__main__":
    main()
