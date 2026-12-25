# Five-day vibe coding course in Codex Cloud

Continue with [Day 2](lessons/day02/README.md) or revisit [Day 1](lessons/day01/README.md). The [roadmap](ROADMAP.md) covers all five days. Record evidence and tutor feedback in [LEARNING_PROGRESS.md](LEARNING_PROGRESS.md).

## Workspace

Use the existing course checkout in the Cloud task. Each task already runs in an isolated environment, so a separate Git worktree is unnecessary. Use Python 3.12 and uv from the repository root.

```bash
export UV_CACHE_DIR=/workspace/scratch/agents-course-uv-cache
uv sync --locked --no-managed-python
uv run --locked --no-managed-python pytest -q
```

The default tests exercise the installed SDKs offline and work without credentials. The Day 1 exercise has its own acceptance tests, which expect learner implementation.

For a later live exercise, add your personal `OPENAI_API_KEY` in Cloud environment settings, scoped to `api.openai.com`. Use a Responses-compatible model available to your API project and set `OPENAI_MODEL` when we reach that exercise. Share error codes or redacted diagnostics with the tutor. Keep keys in environment settings.
