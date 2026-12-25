import asyncio
import json

import httpx2
from agents import function_tool
from agents.tool_context import ToolContext
from openai import OpenAI


def test_responses_sdk_handles_text_over_mock_transport():
    def respond(request: httpx2.Request) -> httpx2.Response:
        assert request.method == "POST"
        assert request.url.path == "/v1/responses"
        assert json.loads(request.content)["input"] == "Return a status."
        return httpx2.Response(
            200,
            json={
                "id": "resp_offline",
                "object": "response",
                "status": "completed",
                "output": [
                    {
                        "type": "message",
                        "id": "msg_offline",
                        "role": "assistant",
                        "status": "completed",
                        "content": [
                            {"type": "output_text", "text": "ready", "annotations": []}
                        ],
                    }
                ],
            },
        )

    transport = httpx2.MockTransport(respond)
    with OpenAI(
        api_key="offline-test",
        base_url="https://offline.invalid/v1",
        http_client=httpx2.Client(transport=transport),
    ) as client:
        response = client.responses.create(
            model="offline-model",
            input="Return a status.",
        )

    assert response.output_text == "ready"


def test_agents_sdk_invokes_local_function_tool():
    @function_tool
    def count_words(text: str) -> int:
        """Count whitespace-separated words."""
        return len(text.split())

    arguments = '{"text": "offline setup check"}'
    context = ToolContext(
        context=None,
        tool_name=count_words.name,
        tool_call_id="call_offline",
        tool_arguments=arguments,
    )
    result = asyncio.run(count_words.on_invoke_tool(context, arguments))
    assert result == 3
