#!/bin/sh
# Builds all three invitations and puts them online:  ./push.sh "what changed"
set -e
cd "$(dirname "$0")"
python3 build.py
git add -A
git diff --cached --quiet || git commit -q -m "${1:-Update invitation}"
git push -u origin main
