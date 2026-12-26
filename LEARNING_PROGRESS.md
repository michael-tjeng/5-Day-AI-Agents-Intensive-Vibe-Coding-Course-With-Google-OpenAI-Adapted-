# Learning progress

| Day | Status | Evidence |
| --- | --- | --- |
| 1 | Web-app lab completed | Five acceptance tests passed. The learner predicted the regression and explained the limits of the tests. The official Day 1 email is reviewed. The routing warm-up is complete. The learner specified the first web-app user flow. The first shop version passes the quantity 10 and 0 acceptance scenarios. The learner confirmed the private preview works. Production startup was tested locally. The learner chose GitHub Pages. The static calculator is live on GitHub Pages. Both subtotals were verified in Chromium. |
| 2 | Adapted exercises completed | Read-only source inspection, live MCP demonstration, and five offline fallback tests. The whitepaper and podcast are pending. |
| 3 | Adapted practical lab completed | Authored a repository skill and verified the citation guard with offline Agents SDK tests. Both codelabs have been reviewed. |
| 4 | Awaiting learner instruction | |
| 5 | Awaiting learner instruction | |

## Day 1

- [x] Map the Day 1 assignment email to the Codex Cloud plan.
- [ ] Review the linked Day 1 reading and podcast when available.
- [x] Specify the first web-app user flow. A shopper enters an item quantity and sees the total cost.
- [x] Define the first acceptance example. Ten units of noodles at $2.00 each should display a subtotal of $20.00.
- [x] Build and test the first web-app increment with Codex and verify it over local HTTP.
- [x] Open the private Cloud preview and confirm the calculator works.
- [x] Explain what the browser check adds. The learner observed that the subtotal logic also works through the frontend.
- [x] Prepare the Cloud Run startup command and verify both subtotal scenarios locally.
- [x] Adapt the calculator for GitHub Pages and push the static files.
- [x] The learner enabled GitHub Pages from `main:/docs`. Codex verified $20.00 for 10 and $0.00 for 0 in Chromium on the [hosted calculator](https://michael-tjeng.github.io/5-Day-AI-Agents-Intensive-Vibe-Coding-Course-With-Google-OpenAI-Adapted-/).
- [ ] Explain how the spec, coding agent, and runtime application responsibilities differ.
- [x] Predict the boundary behavior and identify a failure mode outside the routing tests.
- [x] Implement the first routing increment and pass the acceptance tests with Codex.
- [x] Predict which test catches a deliberate regression and verify the prediction with Codex.
- [x] Reflect on what the test suite establishes and where judgment is still needed.

- Correctly predicted the routing decisions at the threshold, just below it, and with a missing score.

- Correctly identified `at-minimum` as the test that would catch changing `>=` to `>`. Codex ran the altered code in a temporary copy. The changed version had one failure and four passes. The original passed all five tests.

- Explained that the threshold checks can pass while irrelevant evidence still routes to drafting if its retrieval score meets the minimum. Identified factual accuracy as a separate requirement.

- The learner chose to allow zero and display $0.00. The two shop acceptance tests failed before the app existed and passed after the first Flask implementation. Nine tests passed across the workspace checks and Day 1. A local HTTP check verified the form and both subtotals, plus rejection of negative quantities.

## Day 2

- [x] Review the official Day 2 assignment email and map the CLI and MCP objectives.
- [x] Review both assigned codelabs and Google's MCP setup reference. The learner supplied the exact MCP codelab link.
- [ ] Review the Day 2 podcast and whitepaper.
- [ ] Explain the MCP client and server roles.
- [x] Check that Codex CLI is installed and supports read-only non-interactive runs.
- [x] Inspect the Pages calculator with a scoped prompt and verify the cited source. The learner chose the chat exercise and identified lines 9 and 28 for calculation and display.
- [x] Observe the tutor's live MCP discovery and read-only documentation lookup. The result confirmed the Cloud Run default port and pointed to Google's container contract.
- [x] Define the fallback after an empty MCP search and the response when neither search finds reliable evidence.
- [x] Verify both empty-search scenarios with offline tests.
- [x] Distinguish a rate-limited search from a successful search that returned no results. The learner suggested a delayed retry.
- [x] Verify that a blank query calls neither tool and a simulated MCP rate limit uses the fallback or reports why the lookup could not be verified.

The earlier structured-explanations checkpoint was supplementary and remains separate.

## Day 3

- [x] Map the official Day 3 assignment email to the Codex Cloud skill and Agents SDK exercise.
- [x] Review both official Day 3 codelabs and compare the authoring and lifecycle steps with the Codex Cloud exercise.
- [ ] Review the official Day 3 whitepaper and podcast.
- [x] Identify the Cloud Run documentation question as a match for the skill.
- [x] Draft the skill and arrange its references for progressive disclosure. Verified its metadata and local reference.
- [x] Identify the lookup reference as the place to check what to do when the search is rate-limited.
- [x] Verify that the Codex CLI discovers the repo skill and lists it as enabled.
- [x] Apply the skill in chat to a matching Cloud Run question. Verified port 8080 through MCP and the official container contract.
- [x] Compare skill use in chat on an unrelated CSS question. Codex answered from the local file without invoking the Cloud documentation skill.
- [x] Explain why a correct fact with an unexpected citation should fail.
- [x] Run the scoped Agents SDK exercise with simulated model responses. The tests checked a matching citation, an unexpected URL, and a no-evidence response.

## Tutor notes

- Both official Day 1 codelabs were accessible after public internet access took effect. Reviewed their steps and mapped them to the Cloud workspace, web-app verification, and deployment checkpoints. The whitepaper and podcast are pending.

- Reviewed eight uploaded Kaggle emails. All five days are verified at the assignment-email level. The roadmap distinguishes the official work from the Codex Cloud adaptations.
- Learner understanding will be recorded from quiz answers, code review, and test results.
- Environment verified with Python 3.12 and the locked dependencies. Both offline checks passed, covering Responses request and response parsing and local Agents SDK tool invocation.
- The learner gave Codex the routing rule using the example cutoff of 0.75. Codex used the configurable minimum from the exercise contract. All five tests passed, including the case with a higher minimum.
- Live API access remains unverified. A personal key binding and the required domains were proposed in the environment draft.
