# AI Tech Consultant

A three-service capstone project containing a Knowledge Brain API, an Inbox Agent, and a Meeting-to-Scope service.

## Project Structure

- `task1_knowledge_brain/` – Crawls Brilliant Directories help-centre articles and provides knowledge retrieval.
- `task2_inbox_agent/` – Uses the Knowledge Brain API to prepare customer email drafts and record human feedback.
- `task3_meeting_to_scope/` – Extracts requirements from meeting transcripts, estimates effort, and compares scope changes.
- `tests/` – Project test files.
- `README.md`, `DESIGN.md`, `EVALS.md`, `AI_LOG.md` – Project documentation.

## Requirements

- Python 3.12 or later
- Node.js and npm
- Dependencies listed in `requirements.txt` and `package.json`

## Installation

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
npm install
```

## Run All Services

From the project root, run:

```powershell
python run_all.py
```

The launcher starts all three local services.

| Service | Local URL |
|---|---|
| Knowledge Brain API | http://127.0.0.1:8000/docs |
| Inbox Agent | http://127.0.0.1:3000/health |
| Meeting-to-Scope API | http://127.0.0.1:8001/docs |

Press `Ctrl + C` to stop the services.

## Initial Knowledge Ingestion

After starting the services, send a POST request to:

```text
http://127.0.0.1:8000/crawl?limit=5
```

This fetches up to five help-centre articles from the Brilliant Directories support sitemap.

## Main API Endpoints

### Task 1 – Knowledge Brain

- `POST /crawl` – Ingest help-centre articles.
- `POST /ask` – Retrieve relevant knowledge articles.

### Task 2 – Inbox Agent

- `GET /health` – Check service health.
- `POST /draft` – Generate a customer email draft.
- `POST /feedback` – Record human feedback.

### Task 3 – Meeting to Scope

- `GET /` – Check service status.
- `POST /create-scope` – Extract requirements and estimate effort.
- `POST /compare-scope` – Compare old and updated scope items.

## Deployed Services

- **Task 1 – Knowledge Brain:** https://knowledge-brain-api-8kpi.onrender.com/docs
- **Task 2 – Inbox Agent:** https://inbox-agent-api-cx7y.onrender.com/health
- **Task 3 – Meeting to Scope:** https://meeting-to-scope-api-rzhi.onrender.com/docs

The services are demonstration deployments hosted on Render. Free-tier services may take time to start after periods of inactivity.

## Deployment Verification

- Task 1: Public API deployed and tested.
- Task 2: Public API deployed; successfully calls Task 1.
- Task 3: Public API deployed; both endpoints tested successfully.

## Current Limitations

This is an initial working baseline, not a production-ready system.

- Knowledge retrieval uses keyword matching rather than vector embeddings.
- Article images are recorded using their URLs and alt text; visual image understanding is not implemented.
- Automated daily sitemap change detection is not implemented.
- Inbox feedback is stored in memory and is not persistent across restarts.
- Automatic email sending is disabled; human approval is required.
- Meeting requirements and estimates use basic keyword-based logic.
- Task 3 does not yet integrate with the Knowledge Brain API.
- Claude API integration is not implemented.

Further development and evaluation are required before all assignment requirements can be considered complete.

## Repository

GitHub: https://github.com/meghana07-verse/ai-tech-consultant

Project dashboard: https://meghana07-verse.github.io/ai-tech-consultant/