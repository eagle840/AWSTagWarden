# AWSTagWarden

> **Note:** This project is managed with **GitHub Copilot CLI** for interactive development and code assistance.

AWSTagWarden is a local-first AWS tag compliance auditing tool designed to help engineering teams maintain tag hygiene across their AWS infrastructure.

## Vision
To provide an easy-to-use, interactive, and self-contained tool to audit AWS resources against defined tagging policies, visualize compliance, and maintain historical records.

## Architecture

AWSTagWarden follows a "local-first" dashboard pattern:

- **CLI (`src/cli/`):** Python-based entry point to interact with AWS, run scans, and launch the web server.
- **Backend (`src/api/`):** FastAPI server that manages API requests and orchestrates logic.
- **Core (`src/core/`):** Contains AWS scanning logic (`boto3`) and the compliance engine.
- **Persistence (`src/db/`):** SQLite database to store resource metadata and scan history.
- **Frontend:** React (Plain JS) served by the backend for an interactive dashboard.

## Phase 1: Getting Started

### Prerequisites
- Python 3.10+
- AWS Credentials configured locally (e.g., `~/.aws/credentials` or `AWS_*` environment variables).
- For local Ministack testing, set the AWS endpoint and credentials to point at Ministack.

Example:
```bash
export AWS_ACCESS_KEY_ID=ministack
export AWS_SECRET_ACCESS_KEY=ministack
export AWS_REGION=us-east-1
export AWS_ENDPOINT_URL=http://localhost:4566
```




### Setup
1. Clone the repository.
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run a scan to verify connectivity and initialize the database:
   ```bash
   export PYTHONPATH=$PYTHONPATH:.
   python3 src/cli/main.py scan
   ```
