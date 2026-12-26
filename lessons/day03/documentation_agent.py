"""Day 3 Agents SDK exercise for checking citation provenance."""

from collections.abc import Callable
from dataclasses import dataclass, field

from agents import (
    Agent,
    GuardrailFunctionOutput,
    RunContextWrapper,
    function_tool,
    output_guardrail,
)
from agents.models.interface import Model
from pydantic import BaseModel


class Evidence(BaseModel):
    excerpt: str
    source_url: str


class DocumentationAnswer(BaseModel):
    answer: str | None
    source_url: str | None


@dataclass
class LookupContext:
    """Create a fresh evidence context for each agent run."""

    search: Callable[[str], Evidence | None]
    observed_sources: set[str] = field(default_factory=set)


@function_tool
def search_docs(context: RunContextWrapper[LookupContext], query: str) -> str:
    """Search read-only documentation for evidence and its source URL."""
    evidence = context.context.search(query)
    if evidence is None:
        return "No documentation evidence found."

    context.context.observed_sources.add(evidence.source_url)
    return evidence.model_dump_json()


@output_guardrail
def check_citation(
    context: RunContextWrapper[LookupContext],
    agent: Agent[LookupContext],
    output: DocumentationAnswer,
) -> GuardrailFunctionOutput:
    if output.answer is None:
        valid = output.source_url is None
    else:
        valid = output.source_url in context.context.observed_sources

    return GuardrailFunctionOutput(
        output_info={"citation_matches_tool_evidence": valid},
        tripwire_triggered=not valid,
    )


def build_documentation_agent(model: Model) -> Agent[LookupContext]:
    return Agent(
        name="Documentation lookup",
        model=model,
        instructions=(
            "Search for documentation before answering. Cite the exact source URL "
            "returned by the tool. If the evidence does not support an answer, "
            "return null for both the answer and source URL."
        ),
        tools=[search_docs],
        output_type=DocumentationAnswer,
        output_guardrails=[check_citation],
    )
