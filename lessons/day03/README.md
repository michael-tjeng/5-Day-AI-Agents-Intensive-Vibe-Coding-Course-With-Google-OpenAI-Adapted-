# Day 3 · Agent Skills

## Official assignment

The Kaggle Day 3 email assigns a summary podcast, the whitepaper *Agent Skills*, and two codelabs. One explores how skills work in Antigravity. The other uses Antigravity with Agents CLI and Google's Agent Development Kit (ADK) to build, lint, and test an agent. The assignment email and both codelabs have been reviewed. The whitepaper and podcast are still pending. [Official course guide](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding)

## How the official codelabs map to our work

| Official codelab | Codex Cloud equivalent |
| --- | --- |
| [Authoring Google Antigravity Skills](https://codelabs.developers.google.com/getting-started-with-antigravity-skills?hl=en#4) | We authored a repository-scoped skill under `.agents/skills/`, moved troubleshooting details to a reference, verified discovery, and tried one matching and one unrelated request in chat. |
| [Managing the Agent Lifecycle with Agents CLI and ADK 2.0](https://codelabs.developers.google.com/agents-cli-adk-lifecycle#0) | We built a smaller read-only documentation agent using the OpenAI Agents SDK and ran its pytest checks from the terminal with simulated model responses. The official lab uses a customer-support agent and includes ADK-specific linting, a local playground, and interactive CLI execution. Those steps were not run in our adaptation. |

## Codex Cloud adaptation

We will package the Day 2 documentation lookup as a reusable Codex skill. Then we will use the skill to guide one small Python agent exercise with the OpenAI Agents SDK and test its behavior offline.

An MCP tool performs an operation, such as searching developer docs. A skill gives the agent reusable instructions about when to use that tool, how to evaluate its results, and what to do when it cannot verify an answer.

A skill uses **progressive disclosure**. The name and short description help the agent decide whether the skill applies. When the skill applies, the agent reads the instructions in `SKILL.md`. It opens detailed references only when the instructions call for them.

## First checkpoint · Decide when the skill applies

A teammate asks Codex, “What port does Cloud Run use by default?” Another teammate asks, “Make the Noodles calculator button bigger.” Which request should trigger the documentation lookup skill? Explain why in one sentence.

## Draft skill

The [skill file](../../.agents/skills/google-cloud-docs/SKILL.md) puts the selection rule in its description and the basic workflow in the body. Its [lookup reference](../../.agents/skills/google-cloud-docs/references/lookup.md) holds tool discovery and troubleshooting details for the requests that need them. The files have passed a local metadata and link check. The Codex CLI also discovered the skill and reported it enabled. The chat exercise used the skill for the Cloud Run question and answered the unrelated CSS question directly from the repository.

## Agents SDK checkpoint

The skill guides Codex while we build the exercise. The Python agent we build will have one read-only documentation tool. The model can request the tool, the SDK runner executes it, and the tool returns an excerpt and its source URL. An offline test will give the tool a fixed excerpt so we can see whether the agent uses and cites it.

The learner identified that an answer can contain the right port and still cite an unexpected source. The example agent runs a read-only search, records the URL returned by that tool, and checks the final structured answer against the recorded URL. This checks where the citation came from. Verifying that the source actually supports the claim is a separate check.

Run the exercise with `uv run --locked --no-managed-python pytest -q lessons/day03`. The tests use scripted model responses and simulated search results, so no live model or API key is needed.

## Later checkpoints

1. Draft the skill description and decide what belongs in a separate reference.
2. Write the minimal skill and compare its behavior on matching and unrelated requests.
3. Use it to guide an Agents SDK exercise with a read-only documentation tool.
4. Verify that an evidence-backed answer includes a source and that a missing result is reported honestly. Keep these checks offline with simulated tool results.
