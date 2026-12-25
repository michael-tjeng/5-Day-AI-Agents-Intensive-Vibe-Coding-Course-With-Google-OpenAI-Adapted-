# Learning progress

| Day | Status | Evidence |
| --- | --- | --- |
| 1 | Supplementary exercise completed | Five acceptance tests passed. The learner predicted the regression and explained the limits of the tests. Official material review is pending. |
| 2 | In progress | Started on learner instruction. Contract checkpoint pending. |
| 3 | Awaiting learner instruction | |
| 4 | Awaiting learner instruction | |
| 5 | Awaiting learner instruction | |

## Day 1

- [ ] Review official Day 1 materials and confirm the exercise mapping.
- [ ] Explain how the spec, coding agent, and runtime application responsibilities differ.
- [x] Predict the boundary behavior and identify a failure mode outside the routing tests.
- [x] Implement the first routing increment and pass the acceptance tests with Codex.
- [x] Predict which test catches a deliberate regression and verify the prediction with Codex.
- [x] Reflect on what the test suite establishes and where judgment is still needed.

- Correctly predicted the routing decisions at the threshold, just below it, and with a missing score.

- Correctly identified `at-minimum` as the test that would catch changing `>=` to `>`. Codex ran the altered code in a temporary copy. The changed version had one failure and four passes. The original passed all five tests.

- Explained that the threshold checks can pass while irrelevant evidence still routes to drafting if its retrieval score meets the minimum. Identified factual accuracy as a separate requirement.

## Day 2

- [ ] Explain which component owns the routing decision and which writes the explanation.
- [ ] Specify the model response and fallback behavior.
- [ ] Implement the Responses API adapter incrementally.
- [ ] Run offline checks for the model response and failure handling.
- [ ] Inspect a live response when credentials and network access are available.

## Tutor notes

- Official material review is pending network access or learner-provided copies.
- Learner understanding will be recorded from quiz answers, code review, and test results.
- Environment verified with Python 3.12 and the locked dependencies. Both offline checks passed, covering Responses request and response parsing and local Agents SDK tool invocation.
- The learner gave Codex the routing rule using the example cutoff of 0.75. Codex used the configurable minimum from the exercise contract. All five tests passed, including the case with a higher minimum.
- Live API access remains unverified. A personal key binding and the required domains were proposed in the environment draft.
