
def investigate_configuration(answers):

    findings = []

    policy_answer = answers[0].lower()
    affected_answer = answers[1].lower()
    start_answer = answers[2].lower()
    intentional_answer = answers[3].lower()

    if "no" in policy_answer:
        findings.append(
            "No approved company policy was reported for restricting calls after 7 PM."
        )

    if "all" in affected_answer:
        findings.append(
            "The restriction affects all customer support agents."
        )

    if "yesterday" in start_answer:
        findings.append(
            "The restriction started recently, although calls were previously allowed."
        )

    if "not intentionally" in intentional_answer:
        findings.append(
            "The restriction was reported as an unexpected change."
        )

    possible_cause = (
        "A recent calling-hours configuration change or permission setting "
        "may be preventing agents from calling customers after 7 PM."
    )

    recommendations = [
        "Check the configured calling hours.",
        "Review recent configuration changes and audit logs.",
        "Verify agent roles and calling permissions.",
        "Test the calling functionality in a safe test environment.",
        "Obtain approval before making any production configuration changes."
    ]

    return {
        "findings": findings,
        "possible_cause": possible_cause,
        "recommendations": recommendations,
        "status": "Requires Technical Investigation"
    }
