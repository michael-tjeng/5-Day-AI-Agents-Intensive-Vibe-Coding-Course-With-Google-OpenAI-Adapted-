# Learning progress

| Day | Status | Evidence |
| --- | --- | --- |
| 1 | Web-app lab completed | Five acceptance tests passed. The learner predicted the regression and explained the limits of the tests. The official Day 1 email is reviewed. The routing warm-up is complete. The learner specified the first web-app user flow. The first shop version passes the quantity 10 and 0 acceptance scenarios. The learner confirmed the private preview works. Production startup was tested locally. The learner chose GitHub Pages. The static calculator is live on GitHub Pages. Both subtotals were verified in Chromium. |
| 2 | Supplementary checkpoint paused | Official Day 2 assignment pending. |
| 3 | Awaiting learner instruction | |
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

- [ ] Explain which component owns the routing decision and which writes the explanation.
- [ ] Specify the model response and fallback behavior.
- [ ] Implement the Responses API adapter incrementally.
- [ ] Run offline checks for the model response and failure handling.
- [ ] Inspect a live response when credentials and network access are available.

## Tutor notes

- Both official Day 1 codelabs were accessible after public internet access took effect. Reviewed their steps and mapped them to the Cloud workspace, web-app verification, and deployment checkpoints. The whitepaper and podcast are pending.

- Reviewed the seven uploaded Kaggle emails and updated the roadmap. Days 1, 3, 4, and 5 are verified at the assignment-email level. The Day 2 assignment and the full linked materials are still pending.
- Learner understanding will be recorded from quiz answers, code review, and test results.
- Environment verified with Python 3.12 and the locked dependencies. Both offline checks passed, covering Responses request and response parsing and local Agents SDK tool invocation.
- The learner gave Codex the routing rule using the example cutoff of 0.75. Codex used the configurable minimum from the exercise contract. All five tests passed, including the case with a higher minimum.
- Live API access remains unverified. A personal key binding and the required domains were proposed in the environment draft.
