
def generate_prd(problem, answers):

    prd = {
        "Problem Statement": problem,

        "Target Users": answers[3],

        "Current Challenges": answers[0] + " " + answers[1],

        "Proposed Solution": answers[2],

        "Existing Systems": answers[4],

        "Success Metrics": answers[5],

        "Requirements": [
            "Understand the tasks performed by agents.",
            "Identify areas where AI assistance may be useful.",
            "Collect feedback from agents.",
            "Measure productivity improvements."
        ],

        "Status": "Draft - Requires Product Team Review"
    }

    return prd
