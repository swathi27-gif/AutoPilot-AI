
import streamlit as st

from agents.classification_agent import classify_request
from agents.requirement_agent import get_follow_up_question
from agents.bug_investigation_agent import investigate_collection_bug
from agents.root_cause_agent import analyse_root_cause
from agents.resolution_agent import suggest_resolution
from agents.prd_agent import generate_prd

from agents.database_agent import (
    initialize_db,
    save_request,
    get_all_requests,
    update_request_answers,
    update_investigation,
    update_approval_status
)
from agents.configuration_agent import investigate_configuration
from agents.conflict_agent import check_conflict
from agents.testing_agent import evaluate_test_result

st.set_page_config(
    page_title="AutoPilot AI",
    layout="wide"
)

# Initialize database
initialize_db()


# Initialize session state
default_values = {
    "category": None,
    "answers": [],
    "submitted_name": "",
    "submitted_title": "",
    "submitted_problem": "",
    "approval_status": "Pending",
    "request_id": None,
    "investigation_result": None,
    "configuration_analysis": None,
    "analysis": None,
    "resolution": None
}

for key, value in default_values.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Application heading
st.title("AutoPilot AI")
st.subheader("Autonomous Product & Engineering Agent")

st.write(
    "AutoPilot AI helps teams understand problems, "
    "identify requirements and find possible solutions."
)
st.divider()


# Submit a Request
st.header("Submit a Request")

name = st.text_input("Your Name")

request_title = st.text_input(
    "Request Title",
    placeholder="Enter a short title"
)

problem = st.text_area(
    "Describe your problem or requirement",
    placeholder="Example: The collection dashboard is showing incorrect numbers..."
)


if st.button("Analyse Request"):
    st.session_state.configuration_analysis = None
    if not name.strip():
        st.warning("Please enter your name.")

    elif not request_title.strip():
        st.warning("Please enter a request title.")

    elif not problem.strip():
        st.warning("Please describe your problem.")

    else:

        st.session_state.submitted_name = name
        st.session_state.submitted_title = request_title
        st.session_state.submitted_problem = problem

        st.session_state.category = classify_request(problem)

        # Reset previous workflow information
        st.session_state.answers = []
        st.session_state.approval_status = "Pending"
        st.session_state.investigation_result = None
        st.session_state.analysis = None
        st.session_state.resolution = None

        # Save request in database
        request_id = save_request(
            name,
            request_title,
            problem,
            st.session_state.category,
            []
        )

        st.session_state.request_id = request_id

        st.success("Request submitted successfully!")


# Display Request Analysis
if st.session_state.category:

    st.divider()

    st.subheader("Request Details")

    st.write("Request ID:", st.session_state.request_id)
    st.write("Name:", st.session_state.submitted_name)
    st.write("Title:", st.session_state.submitted_title)
    st.write("Description:", st.session_state.submitted_problem)

    st.subheader("Analysis Result")

    st.write("Request Type:", st.session_state.category)

    st.divider()


    # Requirement Gathering
    st.subheader("Requirement Gathering")

    question = get_follow_up_question(
        st.session_state.category,
        st.session_state.answers
    )

    if question:

        st.info(question)

        with st.form("answer_form", clear_on_submit=True):

            answer = st.text_input("Your Answer")

            submit_answer = st.form_submit_button("Submit Answer")

            if submit_answer:

                if answer.strip():

                    st.session_state.answers.append(answer.strip())

                    # Save answers in database
                    update_request_answers(
                        st.session_state.request_id,
                        st.session_state.answers
                    )

                    st.rerun()

                else:
                    st.warning("Please enter your answer.")

    else:

        st.success("All initial questions have been answered!")

        st.write("Collected Information:")

        for i, answer in enumerate(st.session_state.answers):
            st.write(f"{i + 1}. {answer}")
            # Configuration Investigation

if st.session_state.category == "Configuration Issue":

    st.divider()

    st.subheader("Configuration Investigation")

    if len(st.session_state.answers) == 4:

        if st.button("Investigate Configuration"):

            result = investigate_configuration(
                st.session_state.answers
            )

            st.session_state.configuration_analysis = result

            update_investigation(
                st.session_state.request_id,
                {"configuration_analysis": result}
            )

        if st.session_state.configuration_analysis:

            result = st.session_state.configuration_analysis

            st.success("Investigation completed!")

            st.write("### Investigation Findings")

            for finding in result["findings"]:
                st.write("- ", finding)

            st.write("### Possible Root Cause")

            st.info(result["possible_cause"])

            st.write("### Recommended Actions")

            for action in result["recommendations"]:
                st.write("- ", action)

            st.write("Status:", result["status"])

            st.divider()

            st.subheader("Human Approval")

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Approve Investigation Plan"):

                    update_approval_status(
                        st.session_state.request_id,
                        "Approved"
                    )

                    st.session_state.approval_status = "Approved"

                    st.success("Investigation plan approved!")

            with col2:
                if st.button("Reject Investigation Plan"):

                    update_approval_status(
                        st.session_state.request_id,
                        "Rejected"
                    )

                    st.session_state.approval_status = "Rejected"

                    st.warning("Investigation plan rejected.")

            st.write(
                "Approval Status:",
                st.session_state.approval_status
            )


    else:
        st.info("Complete all four questions before investigation.")

        # Product Requirement Document
        if st.session_state.category == "Enhancement":

            st.divider()

            st.subheader("Product Requirement Document")

            if len(st.session_state.answers) == 6:

                prd = generate_prd(
                    st.session_state.submitted_problem,
                    st.session_state.answers
                )

                for section, content in prd.items():

                    st.write("###", section)

                    if isinstance(content, list):

                        for item in content:
                            st.write("- ", item)

                    else:
                        st.write(content)

                # Save PRD in database
                update_investigation(
                    st.session_state.request_id,
                    {"prd": prd}
                )

            else:

                st.info(
                    "Complete all follow-up questions to generate the PRD."
                )


    # Bug Investigation
    if st.session_state.category == "Bug":

        st.divider()

        st.subheader("Bug Investigation")

        if st.button("Investigate Bug"):

            result = investigate_collection_bug()

            if "error" in result:

                st.error(result["error"])

            else:

                analysis = analyse_root_cause(result)

                resolution = suggest_resolution(
                    st.session_state.category,
                    analysis
                )

                # Store results in session state
                st.session_state.investigation_result = result
                st.session_state.analysis = analysis
                st.session_state.resolution = resolution

                # Save investigation in database
                investigation_data = {
                    "result": result,
                    "analysis": analysis,
                    "resolution": resolution
                }

                update_investigation(
                    st.session_state.request_id,
                    investigation_data
                )

                st.rerun()


        # Display saved investigation results
        if st.session_state.investigation_result:

            result = st.session_state.investigation_result
            analysis = st.session_state.analysis
            resolution = st.session_state.resolution

            st.success("Investigation completed!")

            st.write("### Investigation Findings")

            st.write("Total Records:", result["total_records"])
            st.write("Completed Collections:", result["completed_count"])
            st.write("Pending Collections:", result["pending_count"])

            st.write(
                "Completed Collection Amount: ₹",
                result["completed_amount"]
            )

            st.write(
                "Total Collection Amount: ₹",
                result["total_amount"]
            )

            st.divider()

            # Root Cause Analysis
            st.subheader("Root Cause Analysis")

            st.write("### Possible Causes")

            for finding in analysis["findings"]:
                st.write("- ", finding)

            st.write("### Recommended Actions")

            for action in analysis["recommendations"]:
                st.write("- ", action)

            st.divider()

            # Proposed Resolution
            st.subheader("Proposed Resolution")

            st.info(resolution)

            st.divider()

            # Human Approval
            st.subheader("Human Approval")

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Approve Resolution"):

                    update_approval_status(
                        st.session_state.request_id,
                        "Approved"
                    )

                    st.session_state.approval_status = "Approved"

                    st.rerun()

            with col2:

                if st.button("Reject Resolution"):

                    update_approval_status(
                        st.session_state.request_id,
                        "Rejected"
                    )

                    st.session_state.approval_status = "Rejected"

                    st.rerun()

            st.write(
                "Approval Status:",
                st.session_state.approval_status
            )


# Request History
st.divider()

st.header("Request History")

records = get_all_requests()

if records:

    for record in records:

        with st.expander("Request ID: " + str(record[0])):

            st.write("Name:", record[1])
            st.write("Title:", record[2])
            st.write("Problem:", record[3])
            st.write("Category:", record[4])
            st.write("Follow-up Answers:", record[5])
            st.write("Investigation / PRD:", record[6])
            st.write("Approval Status:", record[7])
            st.write("Created At:", record[8])

else:

    st.info("No previous requests found.")

# Stakeholder Conflict Detection

st.divider()

st.header("Stakeholder Requirement Conflict")

with st.form("conflict_form"):

    requirement_a = st.text_area(
        "Stakeholder A Requirement",
        placeholder="Enter the first stakeholder requirement"
    )

    requirement_b = st.text_area(
        "Stakeholder B Requirement",
        placeholder="Enter the second stakeholder requirement"
    )

    check_button = st.form_submit_button("Check Conflict")

    if check_button:

        if requirement_a.strip() and requirement_b.strip():

            result = check_conflict(
                requirement_a,
                requirement_b
            )

            st.write("### Stakeholder A")
            st.write(result["requirement_a"])

            st.write("### Stakeholder B")
            st.write(result["requirement_b"])

            if result["conflict"]:
                st.error(result["message"])
            else:
                st.success(result["message"])

            st.info(result["action"])

        else:
            st.warning("Please enter both requirements.")

# Test Failure Handling

st.divider()

st.header("Fix Validation and Test Recovery")

test_result = st.selectbox(
    "Select test result",
    ["Tests Passed", "Tests Failed"]
)

if st.button("Evaluate Test Result"):

    result = evaluate_test_result(
        test_result == "Tests Passed"
    )

    if test_result == "Tests Failed":
        st.error(result["status"])
    else:
        st.success(result["status"])

    st.write("Next Action:")
    st.info(result["action"])
