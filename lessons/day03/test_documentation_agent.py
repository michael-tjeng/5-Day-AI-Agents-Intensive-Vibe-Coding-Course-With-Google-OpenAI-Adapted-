import asyncio
import json
from unittest.mock import Mock

import pytest
from agents import ModelResponse, OutputGuardrailTripwireTriggered, RunConfig, Runner
from agents.models.interface import Model
from agents.usage import Usage
from openai.types.responses import (
    ResponseFunctionToolCall,
    ResponseOutputMessage,
    ResponseOutputText,
)

from documentation_agent import (
    DocumentationAnswer,
    Evidence,
    LookupContext,
    build_documentation_agent,
)

QUESTION = "What port does a Cloud Run service use by default?"
SOURCE = "https://docs.cloud.google.com/run/docs/container-contract#port"
PASSAGE = Evidence(excerpt="Cloud Run sends requests to port 8080 by default.", source_url=SOURCE)


class ScriptedModel(Model):
    """Return a tool call followed by a fixed answer without contacting a model service."""

    def __init__(self, answer: DocumentationAnswer):
        self.responses = iter([
            ResponseFunctionToolCall(
                type="function_call",
                id="fc_docs",
                call_id="call_docs",
                name="search_docs",
                arguments=json.dumps({"query": QUESTION}),
                status="completed",
            ),
            ResponseOutputMessage(
                type="message",
                id="msg_docs",
                role="assistant",
                status="completed",
                content=[
                    ResponseOutputText(
                        type="output_text", text=answer.model_dump_json(), annotations=[]
                    )
                ],
            ),
        ])

    async def get_response(self, *args, **kwargs):
        return ModelResponse(
            output=[next(self.responses)], usage=Usage(), response_id=None
        )

    def stream_response(self, *args, **kwargs):
        raise NotImplementedError("The exercise uses non-streaming runs.")


def run_lookup(answer: DocumentationAnswer, search: Mock) -> DocumentationAnswer:
    result = asyncio.run(
        Runner.run(
            build_documentation_agent(ScriptedModel(answer)),
            QUESTION,
            context=LookupContext(search=search),
            run_config=RunConfig(tracing_disabled=True),
            max_turns=2,
        )
    )
    return result.final_output_as(DocumentationAnswer, raise_if_incorrect_type=True)


def test_accepts_citation_returned_by_read_only_tool():
    search = Mock(return_value=PASSAGE)
    answer = DocumentationAnswer(answer="8080", source_url=SOURCE)

    assert run_lookup(answer, search) == answer
    search.assert_called_once_with(QUESTION)


def test_rejects_correct_number_with_a_url_the_tool_never_returned():
    answer = DocumentationAnswer(answer="8080", source_url="https://example.com/other")
    search = Mock(return_value=PASSAGE)

    with pytest.raises(OutputGuardrailTripwireTriggered):
        run_lookup(answer, search)

    search.assert_called_once_with(QUESTION)


def test_allows_an_unverified_response_without_a_citation():
    search = Mock(return_value=None)
    answer = DocumentationAnswer(answer=None, source_url=None)

    assert run_lookup(answer, search) == answer
    search.assert_called_once_with(QUESTION)
