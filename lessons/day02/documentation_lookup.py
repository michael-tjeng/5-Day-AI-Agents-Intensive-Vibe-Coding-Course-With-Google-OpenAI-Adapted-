"""Offline exercise for answering from documentation evidence."""

from collections.abc import Callable

type Evidence = tuple[str, str]
type Search = Callable[[str], Evidence | None]


class SearchRateLimited(Exception):
    """The MCP search could not run because of a rate limit."""


def lookup_documentation(
    question: str, mcp_search: Search, web_search: Search
) -> tuple[str, str | None]:
    """Use the first verified answer. Search adapters return None when they find no evidence."""
    if not question.strip():
        raise ValueError("Enter a documentation question.")

    unverified = "I couldn't verify the answer from a reliable source."
    try:
        evidence = mcp_search(question)
    except SearchRateLimited:
        evidence = None
        unverified = "The MCP search was rate-limited, and I couldn't verify the answer from another source."

    if evidence is None:
        evidence = web_search(question)

    if evidence is None:
        return unverified, None
    return evidence
