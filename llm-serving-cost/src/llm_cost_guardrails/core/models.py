from dataclasses import dataclass


@dataclass(frozen=True)
class CostInput:
    model: str
    input_tokens: int
    output_tokens: int
    price_in: float
    price_out: float
    currency: str = "EUR"


@dataclass(frozen=True)
class GuardrailResult:
    estimated_cost: float
    budget: float
    is_within_budget: bool
    overage: float


@dataclass(frozen=True)
class FallbackDecision:
    chosen_model: str
    reason: str
    expected_cost: float
    expected_quality: float
