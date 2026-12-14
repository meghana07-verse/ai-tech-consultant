# Evaluation Report — AI Tech Consultant

## 1. Evaluation Overview

The project was evaluated through API tests, functional scenarios, and basic integration checks.

The evaluation covers:

1. Knowledge Brain – article ingestion and knowledge retrieval.
2. Inbox Agent – email draft generation and human feedback.
3. Meeting to Scope – requirement extraction, effort estimation, and scope comparison.

The current evaluation focuses on whether the implemented services and endpoints work as expected. It does not establish production-level answer quality or business performance.

## 2. Task 1 – Knowledge Brain

### Evaluation focus

The Knowledge Brain was tested for:

- API availability.
- Article crawling and ingestion.
- Article storage.
- Knowledge question handling.
- Retrieval of relevant article references.
- API response behaviour.

### Test results

- Reported Task 1 test cases passed: 25.
- A crawl test successfully retrieved and saved five articles, with zero failures.
- The public `/ask` endpoint returned HTTP 200 during deployment testing.
- The response included relevant article references.

### Observations

The service successfully demonstrates basic article ingestion and keyword-based retrieval.

However, keyword matching can return incomplete or irrelevant results when a question uses different wording from the source article. The current answer generation is basic and does not demonstrate advanced reasoning or semantic understanding.

## 3. Task 2 – Inbox Agent

### Evaluation focus

The Inbox Agent was tested for:

- Service health.
- Customer email draft generation.
- Communication with the Knowledge Brain API.
- Human approval requirements.
- Feedback recording.
- Auto-send safety behaviour.

### Test results

- Reported Inbox Agent scenarios passed: 22.
- The test script checked that drafts were generated and human approval was required.
- The deployed `/draft` endpoint was tested successfully.
- The deployed service successfully called the Knowledge Brain API.
- The `/feedback` endpoint returned a successful feedback response.
- Automatic sending remained disabled.

### Observations

The Inbox Agent demonstrates a basic email drafting workflow supported by retrieved knowledge.

The current tests primarily verify functionality and approval behaviour. They do not independently measure the accuracy, relevance, tone, or quality of every generated draft.

Feedback is stored in memory, so it is not retained after a service restart. The current implementation does not demonstrate the complete long-term learning and safe auto-send workflow described in the assignment.

## 4. Task 3 – Meeting to Scope

### Evaluation focus

The Meeting-to-Scope service was tested for:

- API availability.
- Requirement extraction.
- Rule-based effort estimation.
- Scope comparison.
- Identification of new, removed, and unchanged requirements.

### Test results

- Reported Task 3 test cases passed: 21.
- The public `/create-scope` endpoint was tested successfully.
- A sample transcript containing search and payment requirements produced a combined estimate of 20 hours using the configured rules.
- The public `/compare-scope` endpoint correctly returned new, removed, and unchanged items in the tested example.

### Observations

The service demonstrates basic requirement extraction and scope comparison.

Effort estimates are generated using predefined keyword rules. They are not validated against actual project delivery data and should not be treated as reliable project quotations.

The service currently operates independently and does not retrieve product settings from the Knowledge Brain API.

## 5. Overall Test Summary

| Component | Reported passing tests/scenarios |
|---|---:|
| Task 1 – Knowledge Brain | 25 |
| Task 2 – Inbox Agent | 22 |
| Task 3 – Meeting to Scope | 21 |

Additional project-level verification:

- Python test suite: 51 passed, 1 warning.
- TypeScript type checking: completed successfully.
- Local launcher: all three services started using `python run_all.py`.
- Public deployment checks: endpoints tested for all three services.

The project-level Python test count overlaps with individual task tests and must not be added to the task counts as a separate total.

## 6. Model Comparison and Performance Measurement

A formal comparison between two or more AI models was not completed in this implementation.

The current system uses deterministic approaches:

- Keyword-based retrieval for the Knowledge Brain.
- Rule-based email draft preparation for the Inbox Agent.
- Keyword extraction and predefined effort rules for Meeting to Scope.

No Claude or other hosted language model API was integrated. Therefore, there are no verified model accuracy, token cost, or model latency results to report.

A future evaluation should compare at least two suitable models using the same test inputs and measure:

- **Quality:** Answer relevance, factual correctness, completeness, and draft usefulness.
- **Cost:** API and infrastructure cost per request.
- **Speed:** Response time for comparable requests.

These measurements should be collected from actual runs rather than estimated or invented.

## 7. Evaluation Limitations

The current evaluation has several limitations:

- Passing functional tests does not prove that generated answers are factually correct.
- The Task 1 evaluation does not establish semantic retrieval quality.
- The Task 2 scenarios do not provide a complete human assessment of email draft quality.
- The Task 3 tests do not validate estimates against real project outcomes.
- No formal model comparison was performed.
- No controlled quality, cost, or latency benchmark was completed.
- The tests do not establish production reliability under heavy traffic.

## 8. Future Evaluation Plan

Further evaluation should include:

1. At least 20 realistic knowledge questions with expected relevant source articles.
2. Human evaluation of answer accuracy, relevance, and citation quality.
3. At least 50 realistic synthetic customer emails, evaluated for draft quality and factual correctness.
4. Testing of feedback persistence and consecutive unchanged-draft behaviour.
5. At least 20 meeting transcript scenarios, including follow-up meetings and scope changes.
6. Comparison of at least two language models using identical test cases.
7. Measurement of quality, cost, and response time.
8. Failure testing for unavailable APIs, incomplete data, and invalid requests.

## 9. Conclusion

The current implementation demonstrates working baseline functionality across three separate services. Task 2 integrates with Task 1, while Task 3 currently operates independently.

Functional testing and deployment checks provide evidence that the implemented APIs work for the tested scenarios. However, further evaluation is required to establish AI answer quality, model performance, cost efficiency, and full compliance with the original assignment requirements.