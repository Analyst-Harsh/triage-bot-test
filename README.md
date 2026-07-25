# Triage Bot Test

A small Python calculator project, intentionally shipped with a handful of subtle bugs.

This repo exists as a live GitHub test fixture for an automated triage bot: it has real
passing and failing `pytest` tests so the bot has genuine signal to detect, diagnose,
and triage.

## Setup

```bash
uv sync
```

## Running tests

```bash
uv run pytest -v
```
