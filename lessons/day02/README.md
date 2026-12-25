# Day 2 · Add a model call without giving it control

This is a supplementary Codex Cloud lesson. The uploaded Kaggle emails include Days 1, 3, 4, and 5. The Day 2 assignment is still pending, so this exercise has not been mapped to an official codelab. [Official course guide](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding)

## Concept

Day 1's Python function returns a routing decision based on a retrieval score. In Day 2, the application will pass the computed decision and its inputs to the OpenAI Responses API and ask for a short explanation. Python owns the decision. The model owns the wording.

Structured Outputs can constrain a successful model response to a schema such as an object with a single string field, `explanation`. A well-formed explanation can still be wrong. For example, it could claim that a score below the threshold passed it. Schema checks verify shape. Checking whether the explanation matches the input facts is a separate task.

## Checkpoint 1 · Choose the contract

Suppose the score is `0.74` and the threshold is `0.75`. Python returns `"review"`. Imagine the model returns an explanation and adds a field asking the application to change the decision to `"draft"`.

Explain in one sentence which decision the application should keep and why. No edits or API credentials are needed for this checkpoint.

## After the contract review

1. Write down what the app should return on a successful model call and on a refusal or API failure.
2. Implement one small Python adapter using the installed Responses SDK. Supply the client explicitly so tests can use a fake HTTP transport.
3. Run offline tests for a valid explanation, an unexpected decision field, a refusal, and an API error. Verify that the router's decision stays the same in every case.
4. Try one live request when a personal API key and outbound access are available. Use synthetic inputs and compare the explanation with the known facts.
