import argparse
import json
import os
from typing import List, Optional

import uvicorn

from llm_cost_guardrails.core.calculator import estimate_monthly_cost
from llm_cost_guardrails.core.fallback import choose_model
from llm_cost_guardrails.core.guardrails import evaluate_budget
from llm_cost_guardrails.core.models import CostInput
from llm_cost_guardrails.logging_utils import JsonLogger, setup_logging
from llm_cost_guardrails.storage import save_report


def _default_budget() -> float:
    return float(os.getenv("DEFAULT_MONTHLY_BUDGET", "500"))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="llm-cost", description="LLM serving cost guardrails toolkit"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    est = sub.add_parser("estimate", help="Estimate monthly bill from tokens")
    est.add_argument("--model", required=True)
    est.add_argument("--input-tokens", type=int, required=True)
    est.add_argument("--output-tokens", type=int, required=True)
    est.add_argument("--price-in", type=float, required=True)
    est.add_argument("--price-out", type=float, required=True)
    est.add_argument("--currency", default=os.getenv("DEFAULT_CURRENCY", "EUR"))
    est.add_argument("--out", default="reports/estimate.json")

    grd = sub.add_parser("guardrail", help="Check estimated cost against budget")
    grd.add_argument("--estimated-monthly-cost", type=float, required=True)
    grd.add_argument("--budget", type=float, default=_default_budget())

    fb = sub.add_parser("fallback", help="Select fallback route under budget pressure")
    fb.add_argument("--primary", required=True)
    fb.add_argument("--fallback", required=True)
    fb.add_argument("--primary-quality", type=float, required=True)
    fb.add_argument("--fallback-quality", type=float, required=True)
    fb.add_argument("--primary-cost", type=float, required=True)
    fb.add_argument("--fallback-cost", type=float, required=True)
    fb.add_argument("--budget", type=float, default=_default_budget())

    srv = sub.add_parser("serve", help="Run local API service")
    srv.add_argument("--host", default="127.0.0.1")
    srv.add_argument("--port", type=int, default=8080)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    setup_logging()
    log = JsonLogger("llm-cost")
    args = build_parser().parse_args(argv)

    if args.command == "estimate":
        cost_input = CostInput(
            model=args.model,
            input_tokens=args.input_tokens,
            output_tokens=args.output_tokens,
            price_in=args.price_in,
            price_out=args.price_out,
            currency=args.currency,
        )
        total = estimate_monthly_cost(cost_input)
        payload = {
            "model": args.model,
            "currency": args.currency,
            "input_tokens": args.input_tokens,
            "output_tokens": args.output_tokens,
            "estimated_monthly_cost": total,
        }
        save_report(args.out, payload)
        log.info("estimate_completed", path=args.out, estimated_monthly_cost=total)
        print(json.dumps(payload, indent=2, sort_keys=True))
        return 0

    if args.command == "guardrail":
        result = evaluate_budget(args.estimated_monthly_cost, args.budget)
        payload = {
            "estimated_cost": result.estimated_cost,
            "budget": result.budget,
            "is_within_budget": result.is_within_budget,
            "overage": result.overage,
        }
        log.info("guardrail_evaluated", **payload)
        print(json.dumps(payload, indent=2, sort_keys=True))
        return 0

    if args.command == "fallback":
        decision = choose_model(
            primary=args.primary,
            fallback=args.fallback,
            primary_quality=args.primary_quality,
            fallback_quality=args.fallback_quality,
            primary_cost=args.primary_cost,
            fallback_cost=args.fallback_cost,
            budget=args.budget,
        )
        payload = {
            "chosen_model": decision.chosen_model,
            "reason": decision.reason,
            "expected_cost": decision.expected_cost,
            "expected_quality": decision.expected_quality,
        }
        log.info("fallback_decided", **payload)
        print(json.dumps(payload, indent=2, sort_keys=True))
        return 0

    if args.command == "serve":
        uvicorn.run("llm_cost_guardrails.api:app", host=args.host, port=args.port, reload=False)
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
