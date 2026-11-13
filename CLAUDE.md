# Scribe dataset

Speech dataset tooling. See README.md for the maintainer view and design_spec.md for the
data model. `generated_*` is machine text and `final_*` is human text: never copy one into
the other.

To add recordings, follow docs/ingesting-a-collection.md. For batches, claims and merging,
see docs/maintaining.md.

## Setting up the review app for a reviewer

When someone asks you to set up or run the review app, follow these steps. Reviewers need
only Git and uv: uv provides Python and the app's one dependency, and the built app is
committed in `app/dist/`. They don't need Node, make, WSL, ffmpeg, Whisper or `audio/`.

1. Check the tools: `git --version` and `uv --version`. If one is missing, say which and
   offer to install it:
   - Mac: `brew install git uv`. If `brew` itself is missing, ask before installing it.
   - Windows (PowerShell, no WSL needed): `winget install Git.Git astral-sh.uv`, then open a
     new terminal so they're on PATH.
   - Linux: Git from the package manager, and uv with
     `curl -LsSf https://astral.sh/uv/install.sh | sh`.
2. If you're not in a clone of this repo yet, ask where to put it, clone it there and `cd` in.
3. Start the app in the background from the repo root: `uv run review_server.py`. The first
   run downloads Python if needed and installs `huggingface_hub`. It serves
   http://127.0.0.1:4321 and opens the browser. If that port is taken, add `--port 4322`.
4. Confirm it's up: `curl -s http://127.0.0.1:4321/api/config` returns the repo name. If it
   doesn't, read the server output and fix that before going on.
5. Tell them to connect Hugging Face in the app, and walk them through "Connect Hugging Face"
   in README.md. **The token goes in the app, never in this chat.** Don't read, print or
   store it, and don't ask for it.
6. Point them to **Reviewer guide** in the app's sidebar for how to review, and tell them
   that next time they only need `uv run review_server.py` in this folder.

If batches won't load, check `uv run --with "huggingface_hub>=1.0" python -c "from huggingface_hub import HfApi; print(HfApi().whoami()['name'])"`.
A 401 or 404 from Hugging Face usually means their account hasn't been given access to
`ohcnetwork/scribe_dataset`, so ask them to contact the maintainer. Never work around that.

Reviewers' unsent work is in `review_work/`. Never delete that folder.

## Changing code

Tests live in `tests/` and run from the repo root as modules: `make test`, or
`python3 -m tests.<name>`. After changing anything in `app/`, run `make app` and commit
`app/dist/` with the change, because reviewers run that build without Node.
