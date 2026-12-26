# Day 2 · Agent Tools & Interoperability

## Official assignment

Kaggle's Day 2 email assigns the summary podcast, the *Agent Tools & Interoperability* whitepaper, and two codelabs:

- Get started with Antigravity CLI.
- [Explore the Google Developer Knowledge MCP server in Google Antigravity](https://codelabs.developers.google.com/developer-knowledge-mcp-antigravity).

The email describes Model Context Protocol (MCP) for connecting AI applications to external tools and data. It also introduces Agent2Agent (A2A), Agent-to-User Interface (A2UI), Agent Payments Protocol (AP2), and Universal Commerce Protocol (UCP). Both assigned codelabs and Google's MCP setup reference have been reviewed. The whitepaper and podcast are still pending. [Official course guide](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding)

## Verified source details

The CLI codelab covers installation, an interactive session, settings and permissions, non-interactive prompts, shell mode, and repository tasks. Google's MCP reference documents Codex setup and read-only tools for searching and retrieving developer documentation. It also documents unauthenticated read-only access with shared rate limits. A live unauthenticated lookup succeeded in this workspace. The assigned codelab takes the authenticated route. It enables the Developer Knowledge API in a Google Cloud project, creates a restricted API key, configures Antigravity, and tests prompts. The Cloud adaptation used the same MCP server through a Python client and verified a source without setting up a project key.

## Codex Cloud adaptation

1. **Terminal workflow.** Use the existing course checkout and run a scoped task through Codex CLI when available. Inspect the working directory, review the agent's proposed change, and verify the result from the shell. Use the Codex Cloud terminal to practice the inspect and verify steps if a separate CLI session is unavailable.
2. **MCP tools.** Use an MCP client to discover read-only documentation tools, inspect a tool's input schema, and retrieve a source for a concrete developer question. Use the Google Developer Knowledge MCP server when access is available. Keep a local fixture for the offline protocol exercise and regression tests.
3. **Model integration.** Once the tool works independently, use the OpenAI Agents SDK or the Responses API where appropriate to demonstrate how a model can use the retrieved evidence. Keep source references in the output and handle failed lookups without inventing a citation.

The official materials introduce the other interoperability protocols. Start with the CLI checkpoint below and then move to MCP.

## Checkpoint 1 · Inspect a repository with Codex CLI

An interactive session lets you refine a prompt in conversation. A non-interactive run takes one prompt and returns a result to the shell. For an inspection task, the read-only sandbox gives the agent a technical constraint that matches the task.

From the course repository, run:

```bash
codex exec --sandbox read-only "Inspect docs/index.html and docs/shop.js. Explain what happens from entering 10 to seeing the subtotal. Cite file paths and line numbers. Read files only and make no changes."
```

Review the response against the files it cites. Then run `git status --short -- docs` to check for changes to the published calculator files. The learner can give the same scoped prompt in chat if a terminal is unavailable. The CLI help and syntax were checked in the Cloud workspace. The model call is part of the learner exercise.

## Checkpoint 2 · Explain an MCP lookup

An MCP client discovers and calls tools. The server exposes those tools and returns their results. For this lab, imagine asking where Cloud Run expects the app to listen for requests. What should the documentation tool return so you can check the answer yourself?

## Live MCP demonstration

The Python MCP client connected to Google's public Developer Knowledge server and discovered three tools. The tutor called `search_documents` with a `query` about the Cloud Run port. The server returned excerpts and a parent document identifier. The relevant excerpt explains that Cloud Run sets `PORT` and sends requests to port 8080 by default. The parent identifier resolves to the [Cloud Run container contract](https://docs.cloud.google.com/run/docs/container-contract).

## Offline fallback exercise

The learner proposed web search after an empty MCP result. In the exercise, each simulated search returns a verified answer and its URL, or `None` if it found no evidence. A second empty result produces a message that the answer could not be verified, with no citation. The same tests simulate an MCP rate limit and verify that a blank query calls neither tool. The exercise uses an immediate web fallback for a rate limit. It leaves retries and scheduling out of scope.

```bash
uv run --locked --no-managed-python pytest -q lessons/day02
```

## Checks for later increments

- Confirm discovery lists the expected read-only tool and its argument schema.
- Verify valid lookups return evidence with a source reference.
- The offline tests cover blank queries, empty results, and a simulated MCP rate limit. The live documentation demo is separate.

[Antigravity CLI codelab](https://codelabs.developers.google.com/antigravity-cli-hands-on) · [Google Developer Knowledge MCP reference](https://developers.google.com/knowledge/mcp)

The earlier [structured-explanations exercise](structured-explanations.md) remains supplementary.
