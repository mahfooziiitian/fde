"""One current outcome per eligible ticket in a synthetic pilot."""

from typing import Literal

from pydantic import BaseModel, Field


class Outcome(BaseModel):
    status: Literal["completed", "overridden", "escalated", "reopened"]
    seconds: int = Field(gt=0, le=86400)
    cost_cents: int = Field(ge=0, le=100000)


def summarize(eligible: int, rows: list[Outcome]) -> dict[str, float | int | None]:
    counts = {
        status: sum(r.status == status for r in rows)
        for status in ("completed", "overridden", "escalated", "reopened")
    }
    completed = counts["completed"]
    return {
        **counts,
        "eligible": eligible,
        "recorded": len(rows),
        "assisted_share": completed / eligible if eligible else None,
        "mean_seconds": sum(r.seconds for r in rows) / len(rows) if rows else None,
        "cents_per_success": sum(r.cost_cents for r in rows) / completed if completed else None,
    }
