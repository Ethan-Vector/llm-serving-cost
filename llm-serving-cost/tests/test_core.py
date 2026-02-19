import pytest

from llm_cost_guardrails.core.calculator import estimate_monthly_cost
from llm_cost_guardrails.core.fallback import choose_model
from llm_cost_guardrails.core.guardrails import evaluate_budget
from llm_cost_guardrails.core.models import CostInput


def test_estimate_monthly_cost_basic() -> None:
    result = estimate_monthly_cost(CostInput("m", 1000, 500, 0.001, 0.002))
    assert result == 2.0


def test_estimate_monthly_cost_rejects_negative_tokens() -> None:
    with pytest.raises(ValueError):
        estimate_monthly_cost(CostInput("m", -1, 100, 0.1, 0.1))


def test_guardrail_within_budget() -> None:
    result = evaluate_budget(300, 500)
    assert result.is_within_budget is True
    assert result.overage == 0.0


def test_guardrail_over_budget() -> None:
    result = evaluate_budget(650, 500)
    assert result.is_within_budget is False
    assert result.overage == 150


def test_fallback_uses_primary_when_affordable() -> None:
    result = choose_model("a", "b", 0.9, 0.8, 100, 90, 120)
    assert result.chosen_model == "a"


def test_fallback_uses_fallback_when_primary_too_expensive() -> None:
    result = choose_model("a", "b", 0.9, 0.8, 200, 90, 120)
    assert result.chosen_model == "b"
