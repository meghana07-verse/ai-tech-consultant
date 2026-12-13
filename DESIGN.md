
# System Design — AI Tech Consultant

## 1. Problem Statement

Small software businesses repeatedly spend time searching product documentation, responding to customer emails, and converting client meetings into project scopes. This project provides three separate services to support these workflows.

## 2. System Architecture

```text
Brilliant Directories Support Sitemap
                 |
                 v
       Task 1: Knowledge Brain
       Sitemap crawler
                 |
                 v
         JSON Article Store
                 |
                 v
        Keyword-based Retrieval
                 |
                 v
          FastAPI /ask
                 |
                 |
          HTTP API Request
                 |
                 v
        Task 2: Inbox Agent
        TypeScript Email Service
                 |
          Email Classification
                 |
          Draft Generation
                 |
          Human Feedback
```

Task 3 operates as a separate Python FastAPI service:

```text
       Meeting Transcript
                 |
                 v
       Task 3: Meeting to Scope
                 |
          Requirement Extraction
                 |
          Effort Estimation
                 |
          Scope Comparison
                 |
                 v
          Structured Output
```

Task 2 currently integrates with Task 1 through HTTP requests. Task 3 does not yet call Task 1.

## 3. Technology Stack

- Python — Knowledge Brain and Meeting-to-Scope services.
- FastAPI — REST API endpoints.
- TypeScript and Node.js — Inbox Agent.
- SQLite/JSON-based local storage where implemented.
- HTTP requests — Communication between the Inbox Agent and Knowledge Brain.
- Uvicorn — Running Python API services.

## 4. Design Decisions

### Task 1: Knowledge Brain
- Reads the Brilliant Directories support sitemap.
- Retrieves article pages in controlled batches.
- Extracts article text and available image references.
- Stores article information as JSON.
- Uses keyword overlap for basic knowledge retrieval.
- Returns relevant article references through the API.

### Task 2: Inbox Agent
- Accepts customer email information.
- Classifies emails into broad categories.
- Calls the Knowledge Brain API to retrieve relevant information.
- Generates an initial email draft.
- Records whether the human-edited reply differs from the original draft.
- Keeps human approval mandatory; automatic sending is disabled.

### Task 3: Meeting to Scope
- Accepts meeting transcript text.
- Extracts requirement-like statements using keywords.
- Assigns estimated effort using basic rules.
- Compares previous and updated scope items.
- Returns new, removed and unchanged requirements.

## 5. Current Limitations

- Retrieval is based on keyword matching rather than semantic embeddings.
- Article images are stored as references; visual interpretation is not implemented.
- Automatic sitemap freshness detection is not implemented.
- Inbox feedback is stored in memory and is not persistent across restarts.
- Task 3 does not yet integrate with the Knowledge Brain.
- Task 3 estimates use simple keyword-based rules.
- Claude API integration is not implemented.
- Automated email sending and production deployment are not implemented.

## 6. Risks and Future Improvements

- Improve retrieval with embeddings and semantic search.
- Implement daily sitemap change detection.
- Add persistent feedback storage.
- Integrate Task 3 with the Knowledge Brain API.
- Add screenshot interpretation using a vision model.
- Evaluate answer quality, accuracy, cost and latency.
- Introduce human approval and safety checks before any automated action.
- Expand testing and improve error handling.
