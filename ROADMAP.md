# Five-day learning roadmap

## Official sources

The course is Google's **5-Day AI Agents: Intensive Vibe Coding Course**, hosted on Kaggle in June 2026. The learner supplied PDFs of Kaggle's welcome email, the assignments for Days 1, 3, 4, and 5, and the wrap-up and capstone emails. Those emails verify the assignments listed here. Both official Day 1 codelabs have also been reviewed. The readings, podcasts, and later codelabs still need review. The Day 2 assignment email is missing. [Official Kaggle course guide](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding)

## Official syllabus and Codex Cloud practice

For each verified unit, Kaggle assigned a summary podcast and a whitepaper in addition to the codelabs. The Codex Cloud practice below is our proposed equivalent. The quiz and tests are tutoring additions.

| Day | Official unit and material | Codex Cloud practice | Quiz and automated checks |
| --- | --- | --- | --- |
| 1 | **Introduction to Agents & Vibe Coding.** Read *The New SDLC with Vibe Coding*. Get started with Antigravity 2.0 and its IDE. Build a web app in AI Studio and deploy it to Cloud Run. | In Codex Cloud, specify a small Python web app and use Codex to build it in increments. Run it locally and verify the user-facing workflow. Use an authenticated Cloud preview if you want to view it in the browser, and arrange a shareable deployment if you want to reproduce the sharing part of the lab. The evidence-routing exercise we already completed was a warm-up for specifying and testing behavior. | Explain what intent, constraints, and checks the developer supplies. Test a core behavior and make a functional request to the running app. |
| 2 | **Assignment pending.** The wrap-up refers to tools and protocols across the course. The capstone names MCP as a course concept. Neither email assigns specific readings or labs to Day 2. | The existing Responses API lesson on structured explanations is supplementary. Use the official Day 2 assignment to determine its equivalent lab once the assignment is available. | For the supplementary lesson, explain who owns the routing decision. Test valid output, unexpected fields, refusals, and API errors with a fake transport. |
| 3 | **Agent Skills.** Read *Agent Skills*. Explore skills in Antigravity, then build agents in Antigravity with Agents CLI and ADK. | Create a small Codex skill with a `SKILL.md` and a reference loaded only when relevant. Use the skill to guide building, linting, and testing a Python agent with the OpenAI Agents SDK. | Explain progressive disclosure and when the agent should load the reference. Verify the skill files and run deterministic tests of the agent's allowed tool behavior. |
| 4 | **Vibe Coding Agent Security and Evaluation.** Read the whitepaper of the same name. Build an expense-approval agent with human-in-the-loop triage and local evaluations. Practice automated threat scans, safety guards, and security testing. | Use the Agents SDK and synthetic expense records. Encode the approval policy in Python, require a person to approve designated cases, and inspect traces of the decision flow. Review dependencies and use local defensive checks. | Explain why model confidence cannot authorize an expense. Test approval gates, denied actions, missing evidence, and failure handling. Run a small labeled evaluation set and inspect mismatches. |
| 5 | **Spec-Driven Production Grade Development in the Age of Vibe Coding.** Read the whitepaper of the same name. Optional codelabs deploy an agent to Google Cloud and connect a web frontend through an asynchronous expense-submission flow. | Write Gherkin scenarios for the expense workflow, automate acceptance checks, and enforce policy at a trusted application boundary. For the optional deployment exercise, connect a small frontend to a Python service and validate asynchronous submission locally before considering a hosted deployment. | Explain which constraints belong in a spec and which must be enforced at runtime. Run acceptance checks for authorized requests, rejection, and duplicate or failed submissions. |

## Optional capstone

The Kaggle capstone asked participants to build an agent that demonstrates at least three course concepts. Examples in the email include multi-agent systems, MCP servers, agent skills, and security features. The four tracks were Agents for Good, Agents for Business, Concierge Agents, and Freestyle. The email stated a submission deadline of July 6, 2026 at 11:59 p.m. Pacific time. We can use the brief as a self-paced project rubric.

A possible Codex Cloud capstone is an expense-triage agent for the Agents for Business track. It could demonstrate a reusable skill, a read-only MCP lookup, and a human approval gate with automated evaluations.

## Tutoring loop

1. Review the official assignment and explain the concept.
2. Define observable behavior and predict a failure case.
3. Work on one increment with hints and code review.
4. Run tests, explain the result, and record the evidence.
5. Start the next lesson when the learner asks.
