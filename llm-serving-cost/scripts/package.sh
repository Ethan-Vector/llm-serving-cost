#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

mkdir -p dist
archive="dist/$(basename "$repo_root")-src.tar.gz"
tar -czf "$archive" . --exclude .venv --exclude .git --exclude dist

echo "Created package: $archive"
