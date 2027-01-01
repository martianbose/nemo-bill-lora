# nemo-bill-lora

Domain QLoRA/LoRA fine-tuning and zero-leakage evaluation harness for autonomous billing dispute resolution.

## Structure
- configs/qlora_example.yaml: Training hyperparameters and MLflow experiment name.
- scripts/generate_splits.py: Deterministic synthetic train/val/test JSONL generator.
- scripts/split_check.py: Asserts zero dispute_id overlap across splits.
- eval/schema_eval.py: Validates structured resolution outputs against required fields.

## Quickstart
Run: python3 scripts/generate_splits.py --out-dir data
Run: python3 scripts/split_check.py data
Run: python3 eval/schema_eval.py --input data/test.jsonl
