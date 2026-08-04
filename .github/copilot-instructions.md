# Copilot instructions for AWSTagWarden

Purpose: Provide repository-specific guidance so Copilot CLI sessions behave predictably when working on AWSTagWarden.

## Build, run, test, and lint (detected)
- Environment setup:
  - python3 -m venv venv && source venv/bin/activate
  - pip install -r requirements.txt
- Run a scan (initializes DB if needed):
  - export PYTHONPATH=$PYTHONPATH:.
  - python3 src/cli/main.py scan
- Start (placeholder web dashboard):
  - python3 src/cli/main.py serve  # TODO: FastAPI launch not implemented
- Tests/lint: No test runner or lint configuration detected in the repo. If tests are added, use pytest; a single test run example: `pytest tests/path/to_test.py::test_name`.

## High-level architecture (what Copilot should assume)
- CLI (src/cli/): click-based entrypoint. The CLI calls init_db() on startup.
- Core (src/core/): AWS discovery (boto3) and compliance logic. Scanner currently discovers EC2 instances only.
- Backend (src/api/): FastAPI-based server (requirements include fastapi and uvicorn); server launch is TODO in current code.
- Persistence (src/db/): SQLite DB at `./awstagwarden.db` (DATABASE_URL in src/db/models.py). init_db() creates the schema.
- Frontend: Plain React served by the backend (static files served by FastAPI when implemented).

## Key repository conventions and assumptions (important for code generation)
- Policy file: load_policy() defaults to `policy.yaml` in repository root. Copilot suggestions that change policy filename should update load_policy() accordingly.
- Policy schema: policy YAML is expected to contain a top-level `policies` list and per-policy `required_tags` (evaluate_compliance uses `required_tags`).
- Scanner behavior: get_all_resources() uses boto3 with region_name='us-east-1' hard-coded. When suggesting changes, prefer making region and endpoint configurable via environment vars (README documents AWS_ENDPOINT_URL for Ministack).
- DB lifecycle: CLI auto-calls init_db(); migrations are not present — schema is created on startup.
- AWS testing: README suggests using Ministack credentials (AWS_ACCESS_KEY_ID/ministack). Avoid embedding real credentials; treat those README examples as placeholders.

## Files and directories Copilot should prefer for edits
- CLI commands and orchestration: src/cli/main.py
- Resource discovery: src/core/scanner.py
- Compliance logic: src/core/compliance.py
- DB models and DB URL: src/db/models.py
- API server: src/api/ (FastAPI endpoints belong here)

## Existing AI assistant config discovered
- No CLAUDE.md, GEMINI.md, AGENTS.md, .cursorrules, .windsurfrules, or .cursor rules were found. If you add other assistant configs, consider copying high-level constraints into this file.

---
Summary: Keep changes minimal and consistent with the above conventions. When proposing code that touches configuration (policy filename, DB path, AWS region/endpoint), include a clear migration path (backwards-compatible defaults) and tests where possible.
