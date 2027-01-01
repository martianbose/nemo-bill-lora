.PHONY: check
check:
	python3 -m py_compile scripts/generate_splits.py scripts/split_check.py eval/schema_eval.py
	python3 scripts/generate_splits.py --out-dir data
	python3 scripts/split_check.py data
	python3 eval/schema_eval.py --input data/test.jsonl
