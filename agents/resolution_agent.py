
def suggest_resolution(category, analysis):

    if category == "Bug":

        resolution = (
            "Review the dashboard SQL query and verify whether "
            "only completed collections are included in the calculation."
        )

    elif category == "New Feature":

        resolution = (
            "Prepare a feature requirement document and discuss "
            "the implementation with the product team."
        )

    elif category == "Enhancement":

        resolution = (
            "Review the existing workflow and identify areas "
            "where improvements can be made."
        )

    else:

        resolution = (
            "Collect more information before deciding on a resolution."
        )

    return resolution
