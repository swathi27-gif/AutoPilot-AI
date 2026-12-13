
def evaluate_test_result(test_passed):

    if test_passed:

        return {
            "status": "Tests Passed",
            "action": "The proposed fix can be submitted for human review."
        }

    else:

        return {
            "status": "Tests Failed",
            "action": "Do not deploy the proposed fix. Review the failure, revisit the root cause, modify the solution and run the tests again. Escalate to the engineering team if the issue remains unresolved."
        }
