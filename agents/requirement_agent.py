
def get_follow_up_question(category, answers):

    if category == "Bug":

        if len(answers) == 0:
            return "What numbers were expected to be displayed?"
        elif len(answers) == 1:
            return "What numbers are actually displayed?"
        elif len(answers) == 2:
            return "When did you first notice this issue?"
        elif len(answers) == 3:
            return "Which users or teams are affected?"

    elif category == "New Feature":

        if len(answers) == 0:
            return "Who will use this new feature?"
        elif len(answers) == 1:
            return "What problem will this feature solve?"
        elif len(answers) == 2:
            return "What should the new feature do?"
        elif len(answers) == 3:
            return "Are there any existing tools or systems this feature should work with?"
        elif len(answers) == 4:
            return "How will we measure the success of this feature?"

    elif category == "Enhancement":

        if len(answers) == 0:
            return "Which tasks currently take too much time for agents?"
        elif len(answers) == 1:
            return "What problems do agents face while performing these tasks?"
        elif len(answers) == 2:
            return "How do you think AI could help agents?"
        elif len(answers) == 3:
            return "Which agents or teams will use this solution?"
        elif len(answers) == 4:
            return "Are there any existing tools or systems that should be considered?"
        elif len(answers) == 5:
            return "How will you measure whether agent productivity has improved?"

    elif category == "Configuration Issue":

        if len(answers) == 0:
            return "Is this restriction part of an approved company policy?"
        elif len(answers) == 1:
            return "Does this restriction affect all agents or only some agents?"
        elif len(answers) == 2:
            return "When did this restriction start?"
        elif len(answers) == 3:
            return "Have you confirmed whether the restriction is intentional?"

    elif category == "Compliance Issue":

        if len(answers) == 0:
            return "Which company policy or regulation requires this restriction?"
        elif len(answers) == 1:
            return "Who approved this restriction?"
        elif len(answers) == 2:
            return "Does this restriction apply to all agents?"
        elif len(answers) == 3:
            return "Have you confirmed whether the restriction is intentional?"

    return None
