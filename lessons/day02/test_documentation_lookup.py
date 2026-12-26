from unittest.mock import Mock

import pytest

from documentation_lookup import SearchRateLimited, lookup_documentation

QUESTION = "What is the default Cloud Run container port?"
CONTAINER_CONTRACT = "https://docs.cloud.google.com/run/docs/container-contract"
VERIFIED_ANSWER = ("Cloud Run defaults to port 8080.", CONTAINER_CONTRACT)


def test_web_search_supplies_answer_and_source_when_mcp_finds_nothing():
    mcp_search = Mock(return_value=None)
    web_search = Mock(return_value=VERIFIED_ANSWER)

    assert lookup_documentation(QUESTION, mcp_search, web_search) == VERIFIED_ANSWER
    mcp_search.assert_called_once_with(QUESTION)
    web_search.assert_called_once_with(QUESTION)


def test_both_searches_empty_reports_that_the_answer_could_not_be_verified():
    mcp_search = Mock(return_value=None)
    web_search = Mock(return_value=None)

    assert lookup_documentation(QUESTION, mcp_search, web_search) == (
        "I couldn't verify the answer from a reliable source.",
        None,
    )
    web_search.assert_called_once_with(QUESTION)


def test_rate_limited_mcp_uses_verified_web_result():
    mcp_search = Mock(side_effect=SearchRateLimited)
    web_search = Mock(return_value=VERIFIED_ANSWER)

    assert lookup_documentation(QUESTION, mcp_search, web_search) == VERIFIED_ANSWER
    mcp_search.assert_called_once_with(QUESTION)
    web_search.assert_called_once_with(QUESTION)


def test_rate_limit_with_no_verified_fallback_reports_why_mcp_could_not_run():
    mcp_search = Mock(side_effect=SearchRateLimited)
    web_search = Mock(return_value=None)

    assert lookup_documentation(QUESTION, mcp_search, web_search) == (
        "The MCP search was rate-limited, and I couldn't verify the answer from another source.",
        None,
    )


def test_blank_query_is_rejected_before_contacting_either_search():
    mcp_search = Mock()
    web_search = Mock()

    with pytest.raises(ValueError, match="Enter a documentation question"):
        lookup_documentation("  ", mcp_search, web_search)

    mcp_search.assert_not_called()
    web_search.assert_not_called()
