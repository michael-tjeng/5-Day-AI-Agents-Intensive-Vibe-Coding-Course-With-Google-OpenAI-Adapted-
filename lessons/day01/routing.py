"""Evidence routing for the Day 1 exercise."""

from typing import Literal


def route_evidence(
    score: float | None, minimum_score: float
) -> Literal["draft", "review"]:
    """Choose the next step for the supplied evidence score."""
    if score is not None and score >= minimum_score:
        return "draft"
    return "review"
