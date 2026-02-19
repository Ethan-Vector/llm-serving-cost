#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

required=(
  "README.md"
  ".env.example"
  "pyproject.toml"
  "src/llm_cost_guardrails/cli.py"
  "tests/test_cli.py"
)

for file in "${required[@]}"; do
  if [[ ! -f "$file" ]]; then
    echo "Missing required file: $file"
    exit 1
  fi
done

grep -q "make test" README.md
grep -q "make lint" README.md

echo "Validation checks passed."
