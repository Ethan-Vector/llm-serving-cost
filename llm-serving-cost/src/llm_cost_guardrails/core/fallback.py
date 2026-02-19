from llm_cost_guardrails.core.models import FallbackDecision


def choose_model(
    primary: str,
    fallback: str,
    primary_quality: float,
    fallback_quality: float,
    primary_cost: float,
    fallback_cost: float,
    budget: float,
) -> FallbackDecision:
    if budget <= 0:
        raise ValueError("Budget must be > 0")
    if min(primary_quality, fallback_quality) < 0:
        raise ValueError("Quality must be non-negative")
    if min(primary_cost, fallback_cost) < 0:
        raise ValueError("Costs must be non-negative")

    if primary_cost <= budget:
        return FallbackDecision(primary, "primary-within-budget", primary_cost, primary_quality)

    if fallback_cost <= budget:
        return FallbackDecision(
            fallback, "fallback-used-for-budget", fallback_cost, fallback_quality
        )

    better_efficiency_is_primary = (primary_quality / max(primary_cost, 1e-9)) >= (
        fallback_quality / max(fallback_cost, 1e-9)
    )
    if better_efficiency_is_primary:
        return FallbackDecision(
            primary, "both-over-budget-primary-more-efficient", primary_cost, primary_quality
        )
    return FallbackDecision(
        fallback, "both-over-budget-fallback-more-efficient", fallback_cost, fallback_quality
    )
