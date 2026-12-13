# AutoPilot AI – Evaluation Test Cases

## 1. Objective

The purpose of this evaluation is to verify whether AutoPilot AI correctly classifies requests, gathers requirements, processes different workflows, and handles failures and conflicting requirements.

## 2. Test Cases

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Collection dashboard shows incorrect numbers | Classify as Bug and analyse sample collection data | Bug classified and sample data analysed | Passed |
| TC02 | Request to improve agent productivity using AI | Classify as Enhancement and generate a draft PRD | Enhancement classified and PRD generated | Passed |
| TC03 | Agents cannot call customers after 7 PM | Classify as Configuration Issue and gather relevant details | Configuration investigation and recommendations displayed | Passed |
| TC04 | Two stakeholders provide conflicting calling-hour requirements | Detect conflict and request authorised clarification | Conflict detected; both requirements preserved | Passed |
| TC05 | Proposed fix fails testing | Prevent approval for deployment and recommend investigation again | Failure recovery recommendation displayed | Passed |
| TC06 | Proposed fix passes testing | Allow proposed fix to proceed for human review | Human review recommendation displayed | Passed |

## 3. Evaluation Observations

### TC01 – Bug Investigation
The application analysed a sample collection dataset and displayed completed and pending collection counts and amounts.

### TC02 – PRD Generation
The application collected six answers and generated a draft PRD containing the problem statement, target users, challenges, proposed solution, existing systems, and success metrics.

### TC03 – Configuration Investigation
The application collected information about company policy, affected agents, start time, and whether the restriction was intentional. It displayed possible causes and recommended checks.

### TC04 – Stakeholder Conflict
The application identified contradictory requirements and recommended clarification from the stakeholders or authorised product owner.

### TC05 – Test Failure Recovery
The application displayed a failure status and recommended revisiting the root cause, modifying the solution, and running tests again.

### TC06 – Test Success
The application displayed a success status and recommended submitting the proposed fix for human review.

## 4. Evaluation Summary

- Total test cases: 6
- Passed demonstration cases: 6
- Failed demonstration cases: 0

## 5. Evaluation Limitations

- These results represent manual functional demonstrations.
- The test recovery workflow uses manually selected outcomes rather than executing an automated test suite.
- Classification and conflict detection are based on predefined rules.
- Bug investigation uses a sample CSV dataset rather than a production database.
- Further testing is required before production deployment.

## 6. Conclusion

The evaluation demonstrates that the current AutoPilot AI prototype supports the five mandatory assignment scenarios and a separate successful-test demonstration. Further improvements are required for semantic understanding, real integrations, security, and automated testing.