from report import generate_report
import streamlit as st
from questions import questions
from assessment import evaluate_assessment
import pandas as pd


st.set_page_config(
    page_title="SecureBiz",
    page_icon="🔒",
    layout="wide"
)
if "results" not in st.session_state:
    st.session_state.results = None

if "business_info" not in st.session_state:
    st.session_state.business_info = None
with st.sidebar:
    st.title("🔒 SecureBiz")
    st.caption("Cybersecurity for Small Businesses")

    st.divider()

    st.header("About SecureBiz")

    st.write(
        "SecureBiz helps small businesses identify cybersecurity "
        "gaps and develop personalized security action plans."
    )
    

    st.header("Framework")

    st.write("Based on NIST CSF 2.0")

    st.markdown("""
    - Govern
    - Identify
    - Protect
    - Detect
    - Respond
    - Recover
    """)

    st.header("Official Resources")

    st.link_button(
        "NIST Cybersecurity Framework",
        "https://www.nist.gov/cyberframework"
    )

    st.link_button(
        "Small Business Quick Start Guide",
        "https://csrc.nist.gov/pubs/sp/1300/final"
    )

    st.divider()
    st.caption("Developed by Oumare Barry")
    st.caption("Version 1.0")

st.title("SecureBiz")
st.subheader("Business Cybersecurity Assessment")

st.write("Evaluate your business's cybersecurity practices using the NIST Cybersecurity Framework 2.0.")
st.info(
    "SecureBiz is an educational self-assessment tool "
    "informed by the NIST Cybersecurity Framework 2.0. "
    "Scores and priorities are based on a custom assessment "
    "model and do not represent official NIST ratings, "
    "certification, or a comprehensive security audit."
)

st.header("Business Information")

col1, col2, col3 = st.columns(3)

with col1:
    business_name = st.text_input("Business name")

with col2:
    employee_count = st.number_input(
        "Number of employees",
        min_value=0,
        step=1
    )

with col3:
    industry = st.text_input("Industry")

st.divider()
st.header("Cybersecurity Questionnaire")

answers = []

progress_container = st.empty()

for q in questions:
    answer = st.radio(
        q["question"].replace(" (yes/no): ", ""),
        ["Yes", "No"],
        index=None,
        key=q["name"],
        horizontal=True
    )

    answers.append(answer.lower() if answer else None)
answered_count = sum(
    1 for answer in answers if answer is not None
)

with progress_container.container():
    st.write(f"Questions completed: {answered_count}/{len(questions)}")
    st.progress(answered_count / len(questions))
if st.button("Submit Assessment"):
    if not business_name.strip() or not industry.strip():
        st.error("Please complete your business information.")

    elif None in answers:
        st.error("Please answer all cybersecurity questions.")

    else:
        st.session_state.results = evaluate_assessment(
            questions, answers
        )

        st.session_state.business_info = {
            "name": business_name,
            "employees": employee_count,
            "industry": industry
        }
if st.session_state.results is not None:
    results = st.session_state.results

    saved_business = st.session_state.business_info

    st.divider()
    st.header("Cybersecurity Assessment Results")
    st.success(f"Assessment completed for {saved_business['name']}!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Security Score", f"{results['percentage']:.2f}%")
    col2.metric("Points Earned", f"{results['score']}/{results['max_score']}")
    col3.metric("Security Gaps", len(results["failed_practices"]))

    percentage = results["percentage"]

    if percentage >= 80:
        st.success(results["classification"])
    elif percentage >= 60:
        st.warning(results["classification"])
    else:
        st.error(results["classification"])

    st.progress(percentage / 100)
    st.divider()
    st.header("NIST CSF 2.0 Function Breakdown")

    for function in results["function_scores"]:
        earned = results["function_scores"][function]
        maximum = results["function_max"][function]

        function_percentage = earned / maximum if maximum > 0 else 0

        st.write(f"**{function} — {function_percentage * 100:.0f}%**")
        st.progress(function_percentage)
    chart_data = {}

    for function in results["function_scores"]:
        earned = results["function_scores"][function]
        maximum = results["function_max"][function]

        chart_data[function] = (earned / maximum) * 100 if maximum > 0 else 0

    df = pd.DataFrame(
        list(chart_data.items()),
        columns=["Function", "Score"]
    )

    st.bar_chart(df, x="Function", y="Score")
    st.divider()
    st.header("Recommended Security Action Plan")

    failed_practices = results["failed_practices"]
    high_count = sum(
        1 for p in failed_practices if p["priority"] == "High"
    )

    medium_count = sum(
        1 for p in failed_practices if p["priority"] == "Medium"
    )

    low_count = sum(
        1 for p in failed_practices if p["priority"] == "Low"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("High Priority", high_count)
    col2.metric("Medium Priority", medium_count)
    col3.metric("Low Priority", low_count)

    if failed_practices:
        st.write("Address the following security gaps in priority order.")

        for practice in failed_practices:

            with st.expander(practice["name"]):

                if practice["priority"] == "High":
                    st.error("High Priority")
                elif practice["priority"] == "Medium":
                    st.warning("Medium Priority")
                else:
                    st.info("Low Priority")

                st.write(f"**NIST Function:** {practice['function']}")
                st.write(f"**Related NIST Subcategory:** {practice['nist_id']}")

                st.write("**Recommendation:**")
                st.write(practice["recommendation"])

                st.link_button(
                    "Learn More",
                    practice["resource"]
                )

    else:
        st.success("All assessed security practices are implemented!")
    st.divider()
    st.header("Download Your Report")

    pdf = generate_report(
        saved_business["name"],
        saved_business["employees"],
        saved_business["industry"],
        results
    )
    st.download_button(
        label="Download Cybersecurity Report",
        data=pdf,
        file_name="SecureBiz_Report.pdf",
        mime="application/pdf"
    )            
