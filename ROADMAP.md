# Five-day learning roadmap

## Official source

The course guide is on Kaggle. The current Cloud network policy blocked it, so its day titles, assignments, and linked materials are pending review. The plan below is a provisional Codex Cloud curriculum. Before treating any exercise as an adaptation of an official assignment, record the source, its learning objective, and the equivalent hands-on evidence. [Google and Kaggle course guide](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding)

## Provisional Codex Cloud curriculum

| Day | Proposed objective | Hands-on work | Evidence of learning |
| --- | --- | --- | --- |
| 1 | Specify and steer a coding agent, then verify its work | Define an evidence-routing contract, use Codex to build one small Python change, review the diff, and run offline tests | Explain the authority boundary and demonstrate that a deliberate regression fails a test |
| 2 | Build and inspect a narrow model integration | Use the Responses API to add structured explanations to the deterministic routing result | Test schema, refusal, and error handling through a fake transport. Inspect one live response when credentials are available |
| 3 | Give an agent a constrained tool and observe its loop | Use the Agents SDK to expose a read-only lookup over synthetic data. Compare SDK orchestration with a direct Responses call | Verify tool arguments, call limits, and behavior when evidence is absent |
| 4 | Evaluate and harden behavior across cases | Build a small regression dataset, categorize failures, and make one targeted change informed by results | Compare baseline and revised results on held-out cases. Keep deterministic checks separate from live evaluations |
| 5 | Integrate and demonstrate the workflow | Package the project with reproducible setup, acceptance tests, and a short demonstration | Run an end-to-end check, explain tradeoffs, and record known limitations |

The evidence-routing theme and OpenAI integration are supplementary until the official syllabus can be checked. Day 2 is active. Day 3 onward describes the plan at a high level.

## Tutoring loop

1. Read the official material when available and discuss the concept.
2. Define the expected observable behavior and predict a failure case.
3. Work on one increment. The tutor offers hints and reviews the work.
4. Run tests, explain the result, and record the evidence in the progress log.
5. Start the next lesson when the learner asks.
