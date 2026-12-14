# System Design — AI Tech Consultant

## 1. Problem Statement

Small software and service businesses spend considerable time searching product documentation, responding to customer emails, and converting client meetings into project scopes.

The AI Tech Consultant project provides three services to support these workflows:

1. **Knowledge Brain:** Collects help-centre articles and provides knowledge retrieval through an API.
2. **Inbox Agent:** Uses retrieved knowledge to prepare customer email drafts and record human feedback.
3. **Meeting to Scope:** Extracts requirements from meeting transcripts, estimates effort, and identifies changes between project scopes.

The three services demonstrate separate parts of a potential business workflow. Task 2 integrates with Task 1, while Task 3 currently operates independently.

## 2. System Architecture

### Task 1 and Task 2 integration

```text
Brilliant Directories Support Sitemap
                 |
                 v
       Task 1: Knowledge Brain
                 |
          Sitemap Crawler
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
          HTTP API Request
                 |
                 v
         Task 2: Inbox Agent
                 |
          Email Classification
                 |
                 v
          Knowledge Retrieval
                 |
                 v
           Draft Generation
                 |
                 v
          Human Review
                 |
                 v
          Feedback Recording
```

### Task 3: Independent service

```text
       Meeting Transcript
                 |
                 v
       Task 3: Meeting to Scope
                 |
                 v
       Requirement Extraction
                 |
                 v
         Effort Estimation
                 |
                 v
          Scope Comparison
                 |
                 v
         Structured Output
```

Task 2 communicates with Task 1 through HTTP requests. Task 3 currently does not call Task 1. All three services are started locally through the root launcher.

## 3. Technology Stack

- **Python:** Knowledge Brain and Meeting-to-Scope services.
- **FastAPI:** REST API endpoints for Python services.
- **TypeScript and Node.js:** Inbox Agent implementation.
- **JSON:** Article storage and structured data where implemented.
- **HTTP requests:** Communication between the Inbox Agent and Knowledge Brain.
- **Uvicorn:** Running Python API services.
- **Pytest:** Python testing.
- **Node.js test scripts:** Inbox Agent scenario testing.
- **Render:** Hosting the demonstration APIs.
- **Git and GitHub:** Version control and project repository.

## 4. Design Decisions

### Task 1: Knowledge Brain

- Reads the Brilliant Directories support sitemap.
- Retrieves article pages in controlled batches.
- Extracts article text and available image references.
- Stores article information as JSON.
- Uses keyword overlap for basic knowledge retrieval.
- Returns relevant article references through the API.

Keyword matching was chosen for the initial implementation because it is straightforward and inexpensive to operate. It provides a baseline for retrieving relevant documentation but does not provide full semantic understanding.

### Task 2: Inbox Agent

- Accepts customer email information.
- Classifies emails into broad categories.
- Calls the Knowledge Brain API to retrieve relevant information.
- Generates an initial email draft.
- Records whether the human-edited reply differs from the original draft.
- Keeps human approval mandatory; automatic sending is disabled.

The Inbox Agent uses the Knowledge Brain API rather than maintaining a separate copy of the help-centre knowledge.

### Task 3: Meeting to Scope

- Accepts meeting transcript text.
- Extracts requirement-like statements using keywords.
- Assigns estimated effort using predefined rules.
- Compares previous and updated scope items.
- Returns new, removed, and unchanged requirements.

The current implementation uses deterministic rules rather than an autonomous multi-agent system.

## 5. Model and Approach Selection

This implementation uses a lightweight, deterministic baseline rather than a hosted large language model.

- **Knowledge Brain:** Keyword-based retrieval was selected because it is simple to implement, inexpensive to run, and provides traceable article references. Semantic embeddings were not implemented.
- **Inbox Agent:** A rule-based approach creates email drafts using information retrieved from the Knowledge Brain API. Human approval is required before sending.
- **Meeting to Scope:** Keyword extraction and predefined estimation rules were selected to produce structured requirements and effort estimates without external model dependencies.

A Claude API integration was not implemented in this version. Therefore, the current system does not demonstrate Claude-powered reasoning or generation.

The main trade-off is simplicity and low operating cost versus the contextual understanding and flexibility that language models could provide.

## 6. Features Selected and Deferred

The project prioritises a working baseline for the three main business workflows.

**Features selected:**

- Sitemap crawling and article storage for the Knowledge Brain.
- API-based knowledge retrieval with source references.
- Customer email drafting using retrieved knowledge.
- Human review and feedback recording.
- Meeting requirement extraction, effort estimation, and scope comparison.
- Separate APIs for each task to keep the services modular.

**Features deferred:**

- Vector databases and semantic embeddings: deferred to keep the initial implementation simple and avoid additional infrastructure.
- Image understanding: deferred because visual model integration was not implemented.
- Daily sitemap change detection: deferred; the current crawler performs manual ingestion.
- Automatic email sending: disabled to avoid sending unreviewed responses.
- Task 3 integration with Task 1: deferred and remains a future improvement.
- Claude API integration: not implemented in this version.

These decisions allowed the project to demonstrate the basic workflows while keeping the limitations visible.

## 7. Current Limitations

- Retrieval is based on keyword matching rather than semantic embeddings.
- Article images are stored as references; visual interpretation is not implemented.
- Automatic daily sitemap change detection is not implemented.
- Inbox feedback is stored in memory and is not persistent across restarts.
- Task 3 does not yet integrate with the Knowledge Brain.
- Task 3 estimates use simple keyword-based rules.
- Claude API integration is not implemented.
- Automatic email sending is disabled.
- The deployed services are demonstration deployments, not production-ready infrastructure.

## 8. Failure Scenarios and Mitigation

- **Crawling failure:** The support website may be unavailable or change its page structure. This can cause article retrieval to fail. Mitigation: use controlled batches and report failed URLs.
- **Poor knowledge retrieval:** Keyword matching may return irrelevant or incomplete articles when users phrase questions differently. Mitigation: improve retrieval using semantic embeddings and evaluate answer relevance.
- **Knowledge API unavailable:** The Inbox Agent may fail to retrieve supporting information if Task 1 is unavailable. Mitigation: return a clear error and require human review.
- **Feedback loss:** Inbox feedback is currently stored in memory and may disappear when the service restarts. Mitigation: introduce persistent storage.
- **Incorrect scope estimation:** Keyword-based rules may miss context or assign unsuitable effort estimates. Mitigation: validate extracted requirements and estimates through human review.
- **Incomplete meeting transcripts:** Missing information may result in incomplete requirements or scope comparisons. Mitigation: flag unclear requirements for clarification.

## 9. Risks and Future Improvements

- Improve retrieval with embeddings and semantic search.
- Implement daily sitemap change detection.
- Add persistent feedback storage.
- Integrate Task 3 with the Knowledge Brain API.
- Add screenshot interpretation using a vision model.
- Evaluate answer quality, accuracy, cost, and latency.
- Introduce stronger human approval and safety checks before any automated action.
- Expand testing and improve error handling.
- Explore Claude integration for contextual reasoning and generation.
- Improve deployment reliability, monitoring, and service recovery.

The current implementation establishes a working baseline for the three workflows. Further development and evaluation are needed before it can be considered a complete production-ready AI Tech Consultant.