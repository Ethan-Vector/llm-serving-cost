from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Union

from llm_cost_guardrails.core.calculator import estimate_monthly_cost
from llm_cost_guardrails.core.fallback import choose_model
from llm_cost_guardrails.core.guardrails import evaluate_budget
from llm_cost_guardrails.core.models import CostInput

app = FastAPI(title="LLM Cost Guardrails API", version="0.1.0")


class EstimateRequest(BaseModel):
    model: str
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)
    price_in: float = Field(ge=0)
    price_out: float = Field(ge=0)
    currency: str = "EUR"


class GuardrailRequest(BaseModel):
    estimated_cost: float = Field(ge=0)
    budget: float = Field(gt=0)


class FallbackRequest(BaseModel):
    primary: str
    fallback: str
    primary_quality: float = Field(ge=0)
    fallback_quality: float = Field(ge=0)
    primary_cost: float = Field(ge=0)
    fallback_cost: float = Field(ge=0)
    budget: float = Field(gt=0)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/estimate")
def estimate(req: EstimateRequest) -> Dict[str, Union[float, str]]:
    try:
        total = estimate_monthly_cost(
            CostInput(
                model=req.model,
                input_tokens=req.input_tokens,
                output_tokens=req.output_tokens,
                price_in=req.price_in,
                price_out=req.price_out,
                currency=req.currency,
            )
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"model": req.model, "currency": req.currency, "estimated_monthly_cost": total}


@app.post("/guardrail")
def guardrail(req: GuardrailRequest) -> Dict[str, Union[float, bool]]:
    result = evaluate_budget(req.estimated_cost, req.budget)
    return {
        "estimated_cost": result.estimated_cost,
        "budget": result.budget,
        "is_within_budget": result.is_within_budget,
        "overage": result.overage,
    }


@app.post("/fallback")
def fallback(req: FallbackRequest) -> Dict[str, Union[float, str]]:
    decision = choose_model(
        req.primary,
        req.fallback,
        req.primary_quality,
        req.fallback_quality,
        req.primary_cost,
        req.fallback_cost,
        req.budget,
    )
    return {
        "chosen_model": decision.chosen_model,
        "reason": decision.reason,
        "expected_cost": decision.expected_cost,
        "expected_quality": decision.expected_quality,
    }
