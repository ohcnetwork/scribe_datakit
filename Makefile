# Reviewers don't need make: `uv run review_server.py` is all. The rest is for the maintainer.
# The Hugging Face org and dataset come from .env (read by the Python scripts).

.PHONY: review app test ingest hf-export

# Same as what reviewers run. Your work is kept in review_work/.
review:
	uv run review_server.py

# Rebuild app/dist after changing app/. Commit app/dist: reviewers run it without Node.
app:
	cd app && npm ci --silent && npm run --silent build
	python3 -m tests.test_app_build --stamp

test:
	@for m in $(basename $(notdir $(wildcard tests/test_*.py))); do echo "== $$m"; python3 -m tests.$$m || exit 1; done

# Run new files in audio/ through the pipeline. See docs/ingesting-a-collection.md.
ingest:
	@test -n "$(COLLECTION)" || { echo "usage: make ingest COLLECTION=<name>"; exit 1; }
	python3 build_metadata.py --collection $(COLLECTION)
	python3 segment_audio.py
	python3 extract_peaks.py
	python3 transcribe.py
	python3 -m tests.test_metadata

# Export the corpus as a HuggingFace dataset in hf/. See docs/huggingface.md.
hf-export:
	python3 hf_export.py
