from llm_cost_guardrails.core.models import GuardrailResult


def evaluate_budget(estimated_cost: float, budget: float) -> GuardrailResult:
    if estimated_cost < 0 or budget <= 0:
        raise ValueError("Estimated cost must be >= 0 and budget must be > 0")

    within = estimated_cost <= budget
    overage = 0.0 if within else round(estimated_cost - budget, 6)
    return GuardrailResult(
        estimated_cost=round(estimated_cost, 6),
        budget=round(budget, 6),
        is_within_budget=within,
        overage=overage,
    )
