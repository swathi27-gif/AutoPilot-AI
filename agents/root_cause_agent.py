
def analyse_root_cause(result):

    findings = []

    total_records = result["total_records"]
    completed_count = result["completed_count"]
    pending_count = result["pending_count"]
    completed_amount = result["completed_amount"]
    total_amount = result["total_amount"]

    if pending_count > 0:

        findings.append(
            "The dashboard query may be including pending collections "
            "when calculating completed collections."
        )

    if total_amount != completed_amount:

        findings.append(
            "The total collection amount is different from the "
            "completed collection amount."
        )

    findings.append(
        f"The sample database contains {total_records} records, "
        f"including {completed_count} completed and {pending_count} pending."
    )

    recommendations = [
        "Check the dashboard SQL query.",
        "Verify whether collection status is filtered correctly.",
        "Compare dashboard values with the database records.",
        "Test the dashboard after correcting the query."
    ]

    return {
        "findings": findings,
        "recommendations": recommendations
    }
