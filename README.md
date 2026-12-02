# Drug Safety Signal Detection

Detects emerging drug safety signals from FDA adverse event reports (FAERS),
investigates them with AI agents, and backtests against FDA label changes.

## Quickstart
    uv sync
    cp .env.example .env
    docker compose up -d --wait
    uv run pytest

## Status
Phase 0: project skeleton ✅