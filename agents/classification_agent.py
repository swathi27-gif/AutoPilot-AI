
def classify_request(problem):

    problem = problem.lower()

    if "already reported" in problem or "same issue" in problem:
        category = "Duplicate"

    elif any(word in problem for word in [
        "compliance policy",
        "company policy",
        "organisation policy",
        "organizational policy",
        "regulatory requirement",
        "legal restriction"
    ]):
        category = "Compliance Issue"

    elif any(word in problem for word in [
        "after 7 pm",
        "after 7pm",
        "calling hours",
        "call restriction"
    ]):
        category = "Configuration Issue"

    elif any(word in problem for word in [
        "not working",
        "incorrect",
        "error",
        "crash",
        "unexpected"
    ]):
        category = "Bug"

    elif any(word in problem for word in [
        "new feature",
        "download option",
        "add feature"
    ]):
        category = "New Feature"

    elif any(word in problem for word in [
        "improve",
        "enhance",
        "productivity"
    ]):
        category = "Enhancement"

    else:
        category = "Needs More Information"

    return category
