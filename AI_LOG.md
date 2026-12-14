# AI Usage Log — AI Tech Consultant

## 1. AI Coding Assistant

**Coding assistant used:** OpenAI Codex in Visual Studio Code.

Codex was used as a development assistant to help understand requirements, plan implementation, generate and review code, troubleshoot errors, and improve project documentation.

A Claude API integration was not implemented in the submitted application. The project therefore does not claim to use Claude as its runtime reasoning or generation model.

## 2. Five Useful Prompt Themes

The following are summaries of the main types of development prompts used during the project. They are reconstructed summaries, not guaranteed verbatim copies of the original chat messages.

1. **Project structure and requirements**

   Help organise the AI Tech Consultant project into three independent services: Knowledge Brain, Inbox Agent, and Meeting to Scope. Explain the responsibilities and folder structure for each task.

2. **Knowledge Brain implementation**

   Help implement a Python FastAPI service that crawls a support sitemap, extracts article content, stores the results, and provides a knowledge retrieval endpoint.

3. **Inbox Agent implementation**

   Help implement a TypeScript and Node.js service that calls the Knowledge Brain API, prepares customer email drafts, and records human feedback.

4. **Meeting-to-Scope implementation**

   Help implement a Python FastAPI service that extracts requirements from meeting transcripts, estimates effort, and compares original and updated scope items.

5. **Debugging, testing, and project documentation**

   Help identify implementation errors, resolve test failures, verify API endpoints, and prepare the README, system design, and evaluation documentation.

The original coding-assistant conversation history should be used as the source for any exact prompt quotations.

## 3. Rejected Approach and Reason

A more complex implementation using a vector database, semantic embeddings, and an external hosted language model was considered but not included in the initial baseline.

The simpler deterministic approach was retained because:

- It reduced infrastructure and configuration requirements.
- It avoided additional hosted-model costs.
- It allowed the core API workflows to be implemented and tested.
- It made the current behaviour easier to inspect and debug.

This decision also introduced limitations. Keyword-based retrieval has weaker contextual understanding, and rule-based generation cannot provide the reasoning capabilities of a language model.

The simpler implementation was therefore treated as a working baseline rather than an equivalent replacement for a full AI-powered system.

## 4. Human Review and Verification

AI-generated code and suggestions were not treated as automatically correct.

The project was checked through:

- Running the Python test suite.
- Running the Inbox Agent test scenarios.
- Checking TypeScript compilation.
- Starting all three services through the root launcher.
- Testing deployed API endpoints.
- Reviewing the implementation's limitations against the assignment requirements.

Human review was retained for email approval, and automatic email sending remained disabled.

## 5. Reflection

Using a coding assistant helped accelerate implementation and debugging. However, generated code still required testing and manual verification.

The main lesson was that a working application is not necessarily a complete AI solution. The current project demonstrates basic service functionality, but it still requires stronger AI integration, model comparisons, quality evaluation, and additional workflow automation.

Future development should investigate Claude integration, semantic retrieval, persistent feedback, and more comprehensive evaluation.