#!/usr/bin/env python3
"""The committed app/dist was built from the current app source.

Reviewers run the committed build, so they don't need Node. `make app` rebuilds it and
records the source hash in app/dist/.source-hash; this fails if the source has changed since.

Run: python3 -m tests.test_app_build            (--stamp records the hash; make app does it)
"""
import hashlib, os, sys

APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app")
SOURCES = ["src", "public", "index.html", "package-lock.json", "vite.config.js"]
STAMP = os.path.join(APP, "dist", ".source-hash")


def source_hash():
    h = hashlib.sha256()
    for top in SOURCES:
        root = os.path.join(APP, top)
        files = [root] if os.path.isfile(root) else sorted(
            os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs if f != ".DS_Store")
        for path in files:
            h.update(os.path.relpath(path, APP).replace(os.sep, "/").encode() + b"\0")
            with open(path, "rb") as f:
                h.update(f.read() + b"\0")
    return h.hexdigest()


if __name__ == "__main__":
    if "--stamp" in sys.argv:
        with open(STAMP, "w") as f:
            f.write(source_hash() + "\n")
    else:
        stamp = open(STAMP).read().strip() if os.path.exists(STAMP) else None
        assert stamp == source_hash(), "app/dist is out of date with app/: run make app and commit app/dist"
        print("ok app/dist matches app/")
