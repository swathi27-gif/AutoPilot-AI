# AutoPilot AI – Known Limitations

## 1. Rule-Based Classification

The current classification agent uses predefined keywords to identify request categories. It does not understand language using an LLM.

## 2. Limited Investigation

Bug investigation uses a sample CSV dataset. The application does not connect to real production databases, application logs, APIs, or source code.

## 3. Root Cause Analysis

The root cause agent generates possible explanations based on sample data. These are suggestions and are not confirmed technical root causes.

## 4. Limited Conflict Detection

Stakeholder conflict detection uses keyword-based rules. It may not identify complex contradictions expressed using different sentences.

## 5. Manual Test Evaluation

The testing agent demonstrates passed and failed test workflows using manually selected outcomes. It does not execute actual automated tests.

## 6. Limited Security

The current prototype does not implement complete role-based access control or authentication.

## 7. No Production Deployment

The application does not automatically modify production configurations, deploy fixes, or create pull requests.

## 8. Future Scope

- Integrate an LLM for improved natural-language understanding.
- Add authorised integrations with engineering tools.
- Support real database and log investigation.
- Implement automated testing.
- Improve semantic conflict detection.
- Add authentication, permissions, and audit logging.
- Deploy the application to a cloud platform.

## Conclusion

AutoPilot AI is currently a functional prototype demonstrating the main product and engineering workflows in a controlled environment. The limitations above identify areas for future development.