"""Verify zero record leakage across train/val/test splits by dispute_id."""
import json
import sys
from pathlib import Path


def load_ids(path: Path) -> set[str]:
    ids: set[str] = set()
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                ids.add(str(json.loads(line)["dispute_id"]))
    return ids


def main() -> None:
    data_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "data")
    train_ids = load_ids(data_dir / "train.jsonl")
    val_ids = load_ids(data_dir / "val.jsonl")
    test_ids = load_ids(data_dir / "test.jsonl")

    assert train_ids.isdisjoint(val_ids), "Leakage between train and val"
    assert train_ids.isdisjoint(test_ids), "Leakage between train and test"
    assert val_ids.isdisjoint(test_ids), "Leakage between val and test"
    print(f"OK: train={len(train_ids)}, val={len(val_ids)}, test={len(test_ids)} (0 overlap)")


if __name__ == "__main__":
    main()
