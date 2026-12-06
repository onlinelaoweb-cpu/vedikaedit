#!/usr/bin/env bash
# Build the site from src/ and publish it to the repo root (GitHub Pages). Run from anywhere.
set -euo pipefail
cd "$(dirname "$0")"
SITE_URL=https://vedikaedit.in python3 build.py
python3 validate.py | tail -1 | grep -q "problems 0" || { echo "VALIDATION FAILED"; python3 validate.py | tail -20; exit 1; }
for f in out/*; do b=$(basename "$f"); [ "$b" = index.fragment.html ] && continue; cp -r "$f" ..; done
cd ..
git add -A
git commit -m "${1:-Update site}

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01B5k7HPJ1QA4Rt1rVLLUZtH" || echo "nothing to commit"
git push
