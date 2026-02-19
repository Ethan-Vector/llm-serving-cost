from llm_cost_guardrails.core.models import CostInput


def estimate_monthly_cost(cost_input: CostInput) -> float:
    if cost_input.input_tokens < 0 or cost_input.output_tokens < 0:
        raise ValueError("Token counts must be non-negative")
    if cost_input.price_in < 0 or cost_input.price_out < 0:
        raise ValueError("Prices must be non-negative")

    input_cost = cost_input.input_tokens * cost_input.price_in
    output_cost = cost_input.output_tokens * cost_input.price_out
    return round(input_cost + output_cost, 6)
