
def check_conflict(requirement_a, requirement_b):

    a = requirement_a.lower()
    b = requirement_b.lower()

    allow_words = ["allow", "allowed", "permit", "permitted"]
    deny_words = ["not allow", "not allowed", "must not", "prohibited"]

    a_denies = any(word in a for word in deny_words)
    b_denies = any(word in b for word in deny_words)

    a_allows = any(word in a for word in allow_words) and not a_denies
    b_allows = any(word in b for word in allow_words) and not b_denies

    if (a_allows and b_denies) or (b_allows and a_denies):

        return {
            "conflict": True,
            "requirement_a": requirement_a,
            "requirement_b": requirement_b,
            "message": "Conflicting stakeholder requirements detected.",
            "action": "Ask the stakeholders or authorised product owner to clarify the final requirement. Do not overwrite either requirement."
        }

    return {
        "conflict": False,
        "requirement_a": requirement_a,
        "requirement_b": requirement_b,
        "message": "No direct conflict detected.",
        "action": "Continue requirement review."
    }
