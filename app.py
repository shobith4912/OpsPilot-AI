import streamlit as st
import pandas as pd
import plotly.express as px


from database.db import (
    approve_request,
    reject_request,
    initialize_database,
    save_request,
    fetch_all_requests,
    get_total_requests,
    get_auto_processed_count,
    get_pending_review_count,
    get_human_reviewed_count,
    get_intent_statistics,
    get_urgency_statistics,
    get_department_statistics,
    get_recent_requests,
    get_pending_reviews
)
from agents.analyzer import analyze_request
from utils.business_rules import get_department
from decision_engine.engine import evaluate
from workflows.router import execute_workflow
from utils.file_reader import extract_text

# Page Configuration

st.set_page_config(
    page_title="OpsPilot AI",
    page_icon=" ",
    layout="wide"
)


# Initialize Database

initialize_database()


# Header
st.title("OpsPilot AI")
st.caption("AI-powered Customer Operations Assistant")

st.divider()

# Sidebar

with st.sidebar:

    st.header("Navigation")

    page = st.radio(
        "Go to",
        [
            "Request Processor",
            "Dashboard",
            "Human Review Queue",
            "About"
        ]
    )


# REQUEST PROCESSOR

if page == "Request Processor":

    st.subheader("Incoming Customer Request")

    customer_request = st.text_area(
        "Paste the customer request below",
        height=220,
        placeholder="""Example:

My payment was deducted twice.
Please refund the extra amount."""
    )

    uploaded_file = st.file_uploader(
        "Upload Customer Request",
        type=["txt", "pdf", "docx"]
    )

    # Read uploaded file
    if uploaded_file is not None:

        try:

            customer_request = extract_text(uploaded_file)

            st.text_area(
                "Extracted Request",
                value=customer_request,
                height=220,
                disabled=True
            )

        except Exception as e:

            st.error(f"Unable to read file: {e}")

    analyze = st.button(
        "Analyze Request",
        type="primary",
        use_container_width=True
    )

    if analyze:

        if not customer_request.strip():

            st.warning("Please enter or upload a customer request.")

        else:

            with st.spinner(" AI is analyzing the request..."):

                try:

                    
                    # AI Analysis
                    
                    result = analyze_request(customer_request)

                    
                    # Business Rules
                    
                    department = get_department(result.intent)

                    
                    # Decision Engine
                    
                    decision = evaluate(result)

                    
                    # Workflow Execution
                    
                    workflow_result = None

                    if decision.auto_process:

                        workflow_result = execute_workflow(result)

                        save_request(
                            customer_request=customer_request,
                            analysis=result,
                            workflow=workflow_result,
                            decision_status=decision.status,
                            review_status="COMPLETED",
                            processed_by="AI"
                        )

                    else:

                        save_request(
                            customer_request=customer_request,
                            analysis=result,
                            workflow=None,
                            decision_status=decision.status,
                            review_status="PENDING",
                            processed_by="HUMAN"
                        )

                        st.warning(
                            " Confidence is low. Request has been sent for Human Review."
                        )

                    
                    # Analysis Result
                    

                    st.divider()
                    st.subheader("Analysis Result")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric("Intent", result.intent)
                        st.metric("Urgency", result.urgency)

                    with col2:
                        st.metric(
                            "Confidence",
                            f"{result.confidence}%"
                        )

                        st.metric(
                            "Department",
                            department
                        )

                    st.write("### AI Reasoning")
                    st.info(result.reason)

                     
                    # Decision Engine
                     

                    st.write("### Decision Engine")

                    if decision.auto_process:

                        st.success(
                            f" {decision.message}"
                        )

                    else:

                        st.warning(
                            f" {decision.message}"
                        )

                    
                    # Workflow Execution
                    

                    if workflow_result:

                        st.divider()
                        st.subheader("Workflow Execution")

                        col3, col4 = st.columns(2)

                        with col3:

                            st.metric(
                                "Workflow",
                                workflow_result.workflow
                            )

                            st.metric(
                                "Ticket ID",
                                workflow_result.ticket_id
                            )

                        with col4:

                            st.metric(
                                "Assigned Department",
                                workflow_result.department
                            )

                            st.metric(
                                "Status",
                                workflow_result.status
                            )

                        st.write("### Customer Response")

                        st.success(
                            workflow_result.customer_message
                        )

                except Exception as e:

                    st.error("❌ AI analysis failed.")

                    with st.expander("View Technical Details"):
                        st.exception(e)


# DASHBOARD

elif page == "Dashboard":

    st.subheader("📊 OpsPilot AI Dashboard")

   
   # KPI Cards

    total_requests = get_total_requests()
    auto_processed = get_auto_processed_count()
    pending_review = get_pending_review_count()
    human_reviewed = get_human_reviewed_count()

    intent_stats = get_intent_statistics()
    urgency_stats = get_urgency_statistics()
    department_stats = get_department_statistics()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Requests", total_requests)

    with col2:
        st.metric("Auto Processed", auto_processed)

    with col3:
        st.metric("Pending Review", pending_review)

    with col4:
        st.metric("Human Reviewed", human_reviewed)

    st.divider()

    
    # Charts
    

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.subheader("Requests by Intent")

        if intent_stats:

            df = pd.DataFrame(
                intent_stats,
                columns=["Intent", "Count"]
            )

            fig = px.bar(
                df,
                x="Intent",
                y="Count",
                text="Count",
                title="Requests by Intent"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with chart_col2:

        st.subheader("Requests by Urgency")

        if urgency_stats:

            df = pd.DataFrame(
                urgency_stats,
                columns=["Urgency", "Count"]
            )

            fig = px.pie(
                df,
                names="Urgency",
                values="Count",
                title="Urgency Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.divider()

    st.subheader("Requests by Department")

    if department_stats:

        df = pd.DataFrame(
            department_stats,
            columns=["Department", "Count"]
        )

        fig = px.bar(
            df,
            x="Department",
            y="Count",
            text="Count",
            title="Department Workload"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("Recent Requests")

    recent_requests = get_recent_requests()

    if recent_requests:

        df = pd.DataFrame(
            recent_requests,
            columns=[
                "Ticket ID",
                "Intent",
                "Department",
                "Status",
                "Created At"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No requests available.")


# ====================================================
# HUMAN REVIEW QUEUE
# ====================================================

elif page == "Human Review Queue":

    st.subheader("👨‍💼 Human Review Queue")

    pending_reviews = get_pending_reviews()

    if not pending_reviews:

        st.success("🎉 No requests are waiting for human review.")

    else:

        for request in pending_reviews:

            request_id = request[0]
            customer_request = request[1]
            intent = request[2]
            urgency = request[3]
            confidence = request[4]
            department = request[5]
            created_at = request[6]

            with st.container():

                st.markdown("---")

                st.write(f"**Customer Request**")
                st.info(customer_request)

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"**Intent:** {intent}")
                    st.write(f"**Urgency:** {urgency}")
                    st.write(f"**Confidence:** {confidence}%")

                with col2:
                    st.write(f"**Department:** {department}")
                    st.write(f"**Created At:** {created_at}")

                btn1, btn2 = st.columns(2)

                with btn1:

                    if st.button(
                        "✅ Approve",
                        key=f"approve_{request_id}",
                        width="stretch"
                    ):

                        approve_request(request_id)

                        st.success("Request approved successfully.")

                        st.rerun()

                with btn2:

                    if st.button(
                        "❌ Reject",
                        key=f"reject_{request_id}",
                        width="stretch"
                    ):

                        reject_request(request_id)

                        st.warning("Request rejected.")

                        st.rerun()

# ABOUT

else:

    st.subheader("About OpsPilot AI")

    st.markdown("""
#  OpsPilot AI

OpsPilot AI is an AI-powered customer operations assistant that automates the handling of incoming customer requests.

---

## Current Features

-  AI-powered request classification (Gemini)
-  Urgency prediction
-  Department routing
-  Decision Engine
-  Automated Workflow Execution
-  Ticket Generation
-  SQLite Database Integration
-  TXT / PDF / DOCX Upload
-  Human Review Queue
-  Customer Response Generation

---

## Supported Workflows

- Billing
- Complaint
- Technical Support

---

This application is being developed as a Proof of Concept (POC) for intelligent customer operations automation.
""")