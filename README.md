# AutoPilot AI – Autonomous Product & Engineering Agent

## 1. Project Overview

AutoPilot AI is a web-based application designed to help product and engineering teams understand user-reported problems, collect missing requirements, investigate issues, and suggest possible resolutions.

Users can submit problems using natural language. The application classifies requests and follows different workflows based on the identified category.

## 2. Features

- **Request Classification:** Classifies requests into Bug, New Feature, Enhancement, Configuration Issue, Duplicate, and other information-needed categories.
- **Dynamic Requirement Gathering:** Asks follow-up questions based on the request category.
- **Bug Investigation:** Uses a sample collection dataset to investigate incorrect dashboard values.
- **Root Cause Analysis:** Generates possible causes and recommended investigation steps.
- **PRD Generation:** Creates a draft Product Requirements Document for enhancement requests.
- **Configuration Investigation:** Analyses answers related to calling-hour restrictions.
- **Stakeholder Conflict Detection:** Identifies conflicting requirements and recommends human clarification.
- **Test Failure Recovery:** Demonstrates how the system responds when proposed fixes fail testing.
- **Human Approval:** Allows users to approve or reject proposed investigation plans or resolutions.
- **Request History:** Stores submitted requests and their details using SQLite.

## 3. Technologies Used

- Python 3.12
- Streamlit
- Pandas
- SQLite
- CSV

## 4. Project Structure

```text
AutoPilot-AI/
│
├── agents/
│   ├── classification_agent.py
│   ├── requirement_agent.py
│   ├── bug_investigation_agent.py
│   ├── root_cause_agent.py
│   ├── resolution_agent.py
│   ├── prd_agent.py
│   ├── database_agent.py
│   ├── configuration_agent.py
│   ├── conflict_agent.py
│   └── testing_agent.py
│
├── data/
│   └── collections.csv
│
├── app.py
├── autopilot.db
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.12 or later
- Visual Studio Code
- pip

### Step 1: Clone or download the project

Open the project folder in VS Code.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install streamlit pandas
```

### Step 5: Run the application

```bash
streamlit run app.py
```

The application will open in the browser.

## 6. How to Use the Application

1. Open the AutoPilot AI application.
2. Enter your name, request title, and problem description.
3. Submit the request.
4. Review the automatically assigned category.
5. Answer the follow-up questions.
6. Review the investigation findings or generated PRD, depending on the request.
7. Review the suggested actions.
8. Use the approval controls where available.
9. View previously submitted requests in Request History.

## 7. Demonstration Scenarios

The application supports demonstrations of the following assignment scenarios:

1. Investigating incorrect collection dashboard numbers using sample data.
2. Converting an AI agent productivity request into a draft PRD.
3. Analysing a customer calling restriction after 7 PM.
4. Detecting conflicting stakeholder requirements.
5. Handling a proposed fix when tests pass or fail.

## 8. Data Storage

SQLite is used to maintain request history and store request information, collected answers, investigation results, and approval status.

The sample collection dataset is stored in `data/collections.csv`.

## 9. Current Limitations

- Request classification and analysis currently use rule-based Python logic.
- The application does not currently use an external LLM or AI API.
- Bug investigation uses a sample CSV dataset rather than a live production database.
- Root cause suggestions are hypotheses and require technical verification.
- Stakeholder conflict detection uses keyword-based rules.
- Test recovery is demonstrated through manually selected test outcomes; it does not execute a real automated test suite.
- The application does not directly access production systems, logs, APIs, or source code.
- Approval is recorded in the application but does not implement a complete role-based access control system.

## 10. Future Improvements

- Integrate an LLM for more flexible natural-language understanding.
- Connect authorised issue trackers and engineering tools.
- Add secure integrations with logs, APIs, and databases.
- Implement automated test execution and validation.
- Improve semantic conflict detection.
- Add role-based access control and detailed audit logs.
- Deploy the application to a cloud platform.

## 11. Conclusion

AutoPilot AI demonstrates a structured approach to handling product and engineering requests. It combines request classification, requirement gathering, sample-data investigation, PRD generation, conflict detection, approval workflows, and test recovery in a single application.