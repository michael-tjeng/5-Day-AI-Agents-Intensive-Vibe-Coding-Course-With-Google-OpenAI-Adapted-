# Five-day vibe coding course in Codex Cloud

The [roadmap](ROADMAP.md) covers all five days. Follow completed exercises and pending work in [LEARNING_PROGRESS.md](LEARNING_PROGRESS.md).

- [Day 1 · Introduction to Agents & Vibe Coding](lessons/day01/README.md)
- [Day 2 · Agent Tools & Interoperability](lessons/day02/README.md)
- [Day 3 · Agent Skills](lessons/day03/README.md)

Try the [published Day 1 Noodles calculator](https://michael-tjeng.github.io/5-Day-AI-Agents-Intensive-Vibe-Coding-Course-With-Google-OpenAI-Adapted-/).

## Workspace

Use the existing course checkout in the Cloud task. Each task already runs in an isolated environment, so a separate Git worktree is unnecessary. Use Python 3.12 and uv from the repository root.

```bash
export UV_CACHE_DIR=/workspace/scratch/agents-course-uv-cache
uv sync --locked --no-managed-python
uv run --locked --no-managed-python pytest -q checks lessons
node checks/shop_pages.test.mjs
```

The Python tests exercise the installed SDKs, Flask calculator, documentation search fallback, and agent citation checks offline. The Node tests cover the static GitHub Pages calculator. Neither test suite requires an API key.

For a later live exercise, add your personal `OPENAI_API_KEY` in Cloud environment settings, scoped to `api.openai.com`. Use a Responses-compatible model available to your API project and set `OPENAI_MODEL` when we reach that exercise. Share error codes or redacted diagnostics with the tutor. Keep keys in environment settings.
