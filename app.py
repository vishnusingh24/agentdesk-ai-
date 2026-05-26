from agents.memory_agent import (
    add_result,
    update_uploaded_assets,
    clear_memory
)
from tools.pdf_tool import create_pdf_vectorstore
import streamlit as st
import os
from dotenv import load_dotenv
import plotly.express as px

from agents.router_agent import plan_tasks
from agents.orchestrator import execute_plan
from tools.csv_tool import load_csv

load_dotenv()

st.set_page_config(
    page_title="AgentDesk AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AgentDesk AI")
st.caption("True Multi-Agent AI Assistant")

# SESSION STATE
if "pdf_vectorstore" not in st.session_state:
    st.session_state.pdf_vectorstore = None

if "csv_df" not in st.session_state:
    st.session_state.csv_df = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chart_data" not in st.session_state:
    st.session_state.chart_data = None

# SIDEBAR
if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.session_state.chart_data = None
    clear_memory()
    st.rerun()

uploaded_pdf = st.sidebar.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

uploaded_csv = st.sidebar.file_uploader(
    "Upload CSV / Excel",
    type=["csv", "xlsx"]
)

# PDF upload
if uploaded_pdf:
    with st.spinner("Processing PDF..."):
        st.session_state.pdf_vectorstore = create_pdf_vectorstore(uploaded_pdf)

    st.sidebar.success("PDF ready!")

# CSV upload
if uploaded_csv:
    with st.spinner("Loading CSV..."):
        st.session_state.csv_df = load_csv(uploaded_csv)

    if st.session_state.csv_df is not None:
        st.sidebar.success("CSV ready!")
    else:
        st.sidebar.error("CSV loading failed")

# CHAT HISTORY
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask anything...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Agent reasoning..."):

            try:
                plan = plan_tasks(user_input)

                st.info(f"Execution Plan: {plan}")

                # Special handling for CSV charts
                csv_chart_task = False

                for task in plan["tasks"]:
                    if task["agent"] == "csv":
                        from agents.csv_agent import run_csv_agent

                        csv_result = run_csv_agent(
                            task["query"],
                            st.session_state.csv_df
                        )

                        if isinstance(csv_result, dict):
                            if csv_result["type"] == "chart":
                                csv_chart_task = True
                                st.session_state.chart_data = csv_result["data"]

                                fig = px.bar(
                                    x=csv_result["data"].index,
                                    y=csv_result["data"].values,
                                    title=csv_result["title"],
                                    labels={
                                        "x": "Category",
                                        "y": "Value"
                                    }
                                )

                                st.plotly_chart(
                                    fig,
                                    use_container_width=True
                                )

                response = execute_plan(
                    plan=plan,
                    user_query=user_input,
                    csv_df=st.session_state.csv_df,
                    pdf_vectorstore=st.session_state.pdf_vectorstore
                )

                st.markdown(response)

            except Exception as e:
                response = f"Error: {str(e)}"
                st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
    add_result(user_input, response)

# DOWNLOAD CHART
if st.session_state.chart_data is not None:
    csv_data = st.session_state.chart_data.to_csv().encode("utf-8")

    st.download_button(
        label="📥 Download Chart Data CSV",
        data=csv_data,
        file_name="chart_data.csv",
        mime="text/csv"
    )