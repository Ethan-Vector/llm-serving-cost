import json

import pytest

from llm_cost_guardrails.cli import main


def test_cli_estimate_writes_report(tmp_path) -> None:
    out = tmp_path / "estimate.json"
    code = main(
        [
            "estimate",
            "--model",
            "x",
            "--input-tokens",
            "1000",
            "--output-tokens",
            "500",
            "--price-in",
            "0.001",
            "--price-out",
            "0.002",
            "--out",
            str(out),
        ]
    )
    assert code == 0
    payload = json.loads(out.read_text(encoding="utf-8"))
    assert payload["estimated_monthly_cost"] == 2.0


def test_cli_guardrail_returns_zero_exit() -> None:
    assert main(["guardrail", "--estimated-monthly-cost", "100", "--budget", "200"]) == 0


def test_cli_fallback_returns_zero_exit() -> None:
    assert (
        main(
            [
                "fallback",
                "--primary",
                "pro",
                "--fallback",
                "lite",
                "--primary-quality",
                "0.9",
                "--fallback-quality",
                "0.8",
                "--primary-cost",
                "200",
                "--fallback-cost",
                "100",
                "--budget",
                "150",
            ]
        )
        == 0
    )


def test_cli_estimate_invalid_tokens_raises() -> None:
    with pytest.raises(ValueError):
        main(
            [
                "estimate",
                "--model",
                "x",
                "--input-tokens",
                "-1",
                "--output-tokens",
                "100",
                "--price-in",
                "0.001",
                "--price-out",
                "0.001",
            ]
        )
