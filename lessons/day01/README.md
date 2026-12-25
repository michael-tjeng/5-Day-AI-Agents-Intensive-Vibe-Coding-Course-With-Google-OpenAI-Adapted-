# Day 1 · Specify, implement, verify

## Source status

The official Day 1 assignment and linked material are pending review. This starter exercise is supplementary and uses a synthetic RAG example. [Official course guide](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding)

## Concepts

A coding agent can inspect a checkout, propose or make edits, and run commands under the permissions it has. In this lab, Codex is the coding agent. The Python code you build has a separate runtime contract. Keep those roles explicit when you decide which actions and judgments to delegate.

A good specification defines observable behavior, constraints, and how to verify them. A score threshold is a routing rule. Its success on a boundary test tells you that the rule was implemented as agreed. Retrieval scores may be poorly calibrated, so passing that test alone provides no evidence that an answer is factually grounded.

## First exercise

Imagine a RAG application that may draft an answer only when a supplied evidence score meets a configured minimum. A missing score routes the request to human review. Scores and the threshold supplied in this exercise are finite numbers in the interval [0, 1]. The threshold is inclusive. Return either `"draft"` or `"review"`.

### Before you edit

1. Write a short instruction to Codex that names the target file, observable behavior, allowed scope, and verification command.
2. Predict the result at a score equal to the threshold, immediately below it, and with a missing score. Identify one realistic failure the acceptance tests would miss.
3. Share your instruction and predictions for review. Keep implementation paused until we discuss them.

### After the review

Run the acceptance tests to establish a failing baseline. Implement only the local routing function, inspect the diff, and rerun the tests.

```bash
uv run --locked --no-managed-python pytest -q lessons/day01/test_routing.py
```

A deliberate regression is the practical challenge. Change one boundary condition locally, predict which test will catch it, run the tests, and restore the correct behavior. No live API call is needed for this exercise.

## Quiz for discussion

1. What can the acceptance tests prove about a score of 0.75 against a threshold of 0.75? What can they prove about the answer's factual grounding?
2. What decision or state change would you require explicit approval for if this router later controlled publication?
