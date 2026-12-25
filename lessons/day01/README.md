# Day 1 · Introduction to Agents & Vibe Coding

## Official assignment

The uploaded Kaggle Day 1 email assigns the Unit 1 summary podcast, the whitepaper *The New SDLC with Vibe Coding*, and two codelabs. The first introduces Antigravity and its IDE. The second builds a web app in Google AI Studio and deploys it to Cloud Run. The assignment email and both codelabs have been reviewed. The whitepaper and podcast are still pending. [Official course guide](https://www.kaggle.com/learn-guide/5-day-agents-vibecoding)

- [Getting Started with Google Antigravity](https://codelabs.developers.google.com/getting-started-google-antigravity#0)
- [Deploy from AI Studio to Cloud Run](https://codelabs.developers.google.com/deploy-from-aistudio-to-run?hl=en#0)

## How the codelabs map to Codex Cloud

| Official codelab | Codex Cloud exercise |
| --- | --- |
| Antigravity workspace, conversations, permissions, and plan review | Use this repository as the workspace. Give Codex a scoped task and review its proposed plan before edits. Inspect the diff and the verification output afterwards. |
| Antigravity browser, artifacts, plugins, MCP, skills, and automation tour | Verify the app through its browser or HTTP entry point. Review how Codex exposes tools and reusable instructions when relevant. The Antigravity menus and scheduling commands are specific to that product. |
| AI Studio prototype, refine, and test | Use the shop price calculator as our own example. Describe the initial behavior in plain English, run a testable first version, and revise one behavior based on what you observe. |
| Cloud Run deploy, open the deployed URL, and clean up | Verify startup locally first. Use a Codex Cloud preview to inspect the running app if requested. A shareable deployment is a separate checkpoint that includes verifying the hosted URL and knowing how to remove the deployment. |

## Codex Cloud lab

The Day 1 email describes a shift from writing each implementation step to guiding an agent with intent, context, constraints, and evaluation. In this lab, you will translate a user's goal into observable behavior and use Codex to build and verify a small Python web app.

The learner chose a **shop price calculator**. A shopper enters how many units of an item they want to buy. The page shows the total item cost for that quantity. The first version uses one item with a fixed price. Tax, shipping, discounts, and payment can be considered separately.

### Checkpoint 1 · Describe the first user flow

A shopper enters the quantity for a single item and sees the total item cost.

### Checkpoint 2 · Pick the first acceptance example

The first acceptance scenario checks the behavior through the page.

- **Given** noodles cost $2.00 each
- **When** the shopper enters a quantity of 10
- **Then** the page displays a subtotal of $20.00

The learner chose to allow zero. A shopper who enters a quantity of 0 sees a subtotal of $0.00. A quantity must be a whole number of 0 or more. The server shows an error for invalid input.

### Run the first version

From the repository root:

```bash
uv run --locked --no-managed-python flask --app lessons.day01.shop_app run --port 3000
```

Run the Day 1 tests from the same directory:

```bash
uv run --locked --no-managed-python pytest -q lessons/day01
```

The shop acceptance tests submit the form through Flask's test client and check the rendered subtotal.

### Later checkpoints

1. Agree on a short spec and acceptance examples.
2. Use Codex for one implementation increment and review the change.
3. Test both the routing rule and the behavior through the web app, including bad input.
4. Run the app in Codex Cloud and verify it with a browser or an HTTP request. Discuss an authenticated preview or a shareable deployment once we have a working local app.

## GitHub Pages deployment

The learner chose GitHub Pages. The page in `docs/` runs the subtotal calculation in the browser with JavaScript. It carries over the same noodle price, acceptance examples, and invalid-quantity behavior. The Flask version remains available for the server-side exercise.

Run `node --test checks/shop_pages.test.mjs` from the repository root to check the static version. GitHub Pages should serve the `/docs` folder on `main`. After GitHub provides the hosted link, repeat the ten-unit and zero-unit examples in a browser.

## Cloud Run alternative

The private preview runs inside the Codex workspace. A Cloud Run deployment builds the app from source and runs it as a separate service. The `Procfile` starts Gunicorn on the port assigned by the host. The Python version and dependencies are pinned through `.python-version` and `uv.lock`. The source upload includes the calculator and its template plus the files needed to build it.

We verified the `Procfile` locally against both subtotal examples. For a live deployment, use an authorized Google Cloud project and choose a region. Start with authenticated access. Before granting access to anyone else, decide who should be able to open the app.

From the repository root, a configured Google Cloud CLI can deploy the service with:

```bash
gcloud run deploy day1-noodles \
  --source . \
  --project PROJECT_ID \
  --region REGION \
  --no-allow-unauthenticated
```

The hosted check repeats the browser flow for 10 and 0. Then review the service settings and, when the exercise is finished, remove the service from the selected project if you no longer need it.

## Supplementary routing warm-up

This exercise is already completed. Its tests and learner observations are available as evidence for the web-app checkpoint.

### Concepts

A coding agent can inspect a checkout, propose or make edits, and run commands under the permissions it has. In this lab, Codex is the coding agent. The Python code you build has a separate runtime contract. Keep those roles explicit when you decide which actions and judgments to delegate.

A good specification defines observable behavior, constraints, and how to verify them. A score threshold is a routing rule. Its success on a boundary test tells you that the rule was implemented as agreed. Retrieval scores may be poorly calibrated, so passing that test alone provides no evidence that an answer is factually grounded.

### Warm-up exercise

Imagine a RAG application that may draft an answer only when a supplied evidence score meets a configured minimum. A missing score routes the request to human review. Scores and the threshold supplied in this exercise are finite numbers in the interval [0, 1]. The threshold is inclusive. Return either `"draft"` or `"review"`.

#### Before editing the warm-up

1. Write a short instruction to Codex that names the target file, observable behavior, allowed scope, and verification command.
2. Predict the result at a score equal to the threshold, immediately below it, and with a missing score. Identify one realistic failure the acceptance tests would miss.
3. Share your instruction and predictions for review. Keep implementation paused until we discuss them.

#### After the review

Run the acceptance tests to establish a failing baseline. Implement only the local routing function, inspect the diff, and rerun the tests.

```bash
uv run --locked --no-managed-python pytest -q lessons/day01/test_routing.py
```

A deliberate regression is the practical challenge. Change one boundary condition locally, predict which test will catch it, run the tests, and restore the correct behavior. No live API call is needed for this exercise.

### Warm-up quiz

1. What can the acceptance tests prove about a score of 0.75 against a threshold of 0.75? What can they prove about the answer's factual grounding?
2. What decision or state change would you require explicit approval for if this router later controlled publication?
