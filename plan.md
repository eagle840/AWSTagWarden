# AWSTagWarden Plan

> **Note:** This project is managed with **GitHub Copilot CLI** for interactive development and code assistance.

## Vision
Local-first AWS tag compliance auditing tool with a modern, interactive web interface.

## Core Features
1. [x] AWS account connectivity (leveraging local CLI profile).
2. [x] Scan/Discover resources and their tags (started with EC2).
3. [ ] Policy definitions (YAML) for required tags.
4. [ ] Compliance engine (evaluate resources against policy).
5. [ ] Local persistence (SQLite) for historical data and scan results.
6. [ ] Interactive Web Dashboard served from the local backend.

## Architecture
- **Backend:** Python (FastAPI)
- **Database:** SQLite
- **Frontend:** React (with plain JS, no build-step complexity or lightweight build-step if needed)
- **CLI:** Python (Typer or Click)

## Implementation Phases
1. **Phase 1: Foundation & Discovery**
   - Setup project structure, CLI entry point.
   - Implement AWS connectivity (boto3).
   - Define database schema (SQLite).
   - Implement resource discovery.

2. **Phase 2: Policy & Compliance Engine**
   - Implement policy configuration (YAML format).
   - Develop evaluation logic to compare resource tags against policies.

3. **Phase 3: Web Dashboard**
   - Develop FastAPI server to serve API and static frontend.
   - Build frontend dashboard.
   - Integrate frontend with backend APIs.

4. **Phase 4: Polish & Delivery**
   - Final UI tweaks, error handling, and ease-of-use improvements.
