# LLM Serving Cost Guardrails

A local-first toolkit to model monthly LLM serving costs, enforce budget guardrails, and pick fallback model routes when projected spend exceeds limits.

It solves a common operations gap: teams can estimate monthly bill from token volumes, validate spend against budgets, and simulate fallback decisioning before deployment.

## Architecture

```text
+------------------+      +----------------------+      +------------------+
| CLI / API Input  | ---> | Cost + Guardrail     | ---> | JSON Report / DB |
| (scenarios)      |      | Decision Engine      |      | + API responses  |
+------------------+      +----------------------+      +------------------+
           \\                         |
            \\------------------------+
                     fallback planner
```

## Quickstart

```bash
cd /Users/dariovalvo/Desktop/github/llm-serving-cost-r
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e .[dev]
cp .env.example .env
make test
make lint
make run
```

## Configuration

Environment variables are loaded from `.env` (optional for local use):

- `DEFAULT_CURRENCY`: output currency label (default: `EUR`)
- `DEFAULT_MONTHLY_BUDGET`: default budget if not provided per command
- `LOG_LEVEL`: `DEBUG|INFO|WARNING|ERROR`

See `.env.example` for defaults.

## Usage Examples

Estimate monthly cost:

```bash
python -m llm_cost_guardrails.cli estimate \
  --model gpt-4.1-mini \
  --input-tokens 1200000 \
  --output-tokens 400000 \
  --price-in 0.0000003 \
  --price-out 0.0000012
```

Check budget guardrail:

```bash
python -m llm_cost_guardrails.cli guardrail \
  --estimated-monthly-cost 820 \
  --budget 700
```

Simulate fallback decisioning:

```bash
python -m llm_cost_guardrails.cli fallback \
  --primary monthly-pro \
  --fallback monthly-lite \
  --primary-quality 0.92 \
  --fallback-quality 0.82 \
  --primary-cost 950 \
  --fallback-cost 520 \
  --budget 700
```

Start local API:

```bash
python -m llm_cost_guardrails.cli serve --host 127.0.0.1 --port 8080
```

## Testing

```bash
make test
```

## Troubleshooting

- `ModuleNotFoundError`: run `pip install -e .[dev]` inside active virtualenv.
- `ruff: command not found`: install dev dependencies with `pip install -e .[dev]`.
- API not reachable: verify `python -m llm_cost_guardrails.cli serve --host 127.0.0.1 --port 8080` and check port conflicts.

## License

MIT
