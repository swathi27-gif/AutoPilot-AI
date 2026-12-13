# AutoPilot AI – System Architecture

## 1. Architecture Overview

AutoPilot AI follows a modular architecture. The Streamlit application acts as the user interface and communicates with separate Python agents to perform different tasks.

The application receives a problem description, classifies the request, gathers additional information, and executes the relevant workflow.

## 2. Architecture Diagram

```text
             USER
               |
               v
       Streamlit Interface
               |
               v
       Request Classification
               |
               v
       Requirement Gathering
               |
               v
        Workflow Selection
               |
       +-------+--------+
       |       |        |
       v       v        v
      Bug   Enhancement Configuration
       |       |        |
       v       v        v
 Investigation PRD   Configuration
       |     Generation Investigation
       v       |        |
       v       v        v
   Root Cause  Draft   Recommendations
    Analysis    PRD
       |
       v
   Resolution
       |
       v
 Human Approval
       |
       v
   SQLite Database
       |
       v
   Request History
```

Additional modules support stakeholder conflict detection and test failure recovery.

## 3. Main Components

### A. User Interface – app.py

- Developed using Streamlit.
- Accepts user problem descriptions.
- Displays request categories and follow-up questions.
- Shows investigation results and recommendations.
- Provides human approval controls.
- Displays request history.

### B. Classification Agent

File: `agents/classification_agent.py`

Identifies the type of request using predefined keywords.

Categories include:
- Bug
- New Feature
- Enhancement
- Configuration Issue
- Duplicate
- Needs More Information

### C. Requirement Gathering Agent

File: `agents/requirement_agent.py`

Generates follow-up questions based on the request category.

It collects missing information before the application proceeds with the workflow.

### D. Bug Investigation Agent

File: `agents/bug_investigation_agent.py`

Uses Pandas to read the sample collection dataset.

It calculates:
- Total records
- Completed collections
- Pending collections
- Completed collection amount
- Total collection amount

### E. Root Cause Agent

File: `agents/root_cause_agent.py`

Analyses the sample investigation results and generates possible causes and recommended technical checks.

The suggested causes are hypotheses and require further verification.

### F. Resolution Agent

File: `agents/resolution_agent.py`

Suggests possible next steps based on the request category.

### G. PRD Agent

File: `agents/prd_agent.py`

Creates a draft Product Requirements Document from the information collected for enhancement requests.

### H. Configuration Agent

File: `agents/configuration_agent.py`

Analyses answers about customer calling-hour restrictions and suggests configuration checks.

### I. Conflict Detection Agent

File: `agents/conflict_agent.py`

Checks two stakeholder requirements and identifies direct conflicts using keyword-based rules.

### J. Testing Agent

File: `agents/testing_agent.py`

Demonstrates test recovery behaviour for passed and failed test outcomes.

### K. Database Agent

File: `agents/database_agent.py`

Uses SQLite to:
- Create the requests table.
- Save submitted requests.
- Update collected answers.
- Store investigation results.
- Update approval status.
- Retrieve request history.

## 4. Data Flow

1. The user submits a request through the Streamlit interface.
2. The classification agent identifies its category.
3. The requirement agent asks relevant follow-up questions.
4. The application selects the corresponding workflow.
5. The relevant agent processes the collected information.
6. Results and recommendations are displayed.
7. Human approval is collected where applicable.
8. Request information is stored in SQLite.
9. The user can review previous requests.

## 5. Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Data Processing | Pandas |
| Database | SQLite |
| Sample Dataset | CSV |
| Development Environment | Visual Studio Code |

## 6. Human-in-the-Loop Approach

The application demonstrates human involvement in important decisions.

- Investigation plans and proposed resolutions can be reviewed.
- Stakeholder conflicts are escalated for clarification.
- Failed test outcomes prevent the proposed fix from being considered ready for review.
- Production changes are not automatically performed.

## 7. Design Decisions

- **Modular design:** Separate agents make the application easier to understand and maintain.
- **Rule-based processing:** Used to build a working prototype without requiring external API keys.
- **SQLite storage:** Provides simple persistent storage for requests.
- **Sample dataset:** Allows bug investigation to be demonstrated in a controlled environment.
- **Human review:** Avoids automatically applying unverified changes.

## 8. Current Architecture Limitations

The current implementation is a rule-based prototype. It does not yet include an LLM, live production integrations, automated test execution, or a complete role-based access control system.