import os 
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from app_datetime_manager import get_datetime_context
from tools import web_search
from app_tools import run_mock_login_test

env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path)


try:
    if "OPENAI_API_KEY" in st.secrets:
        os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]
except Exception:
    pass

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.2
)

# ======================================
# TEST CASE AGENT
# ======================================

def test_case_agent(context, question):

    prompt = f"""
You are a Senior QA Test Design Agent.

Generate:

1. Positive test cases
2. Negative test cases
3. Edge cases
4. Regression scenarios

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    
    return response.content
#     return f"""
# {response.content}

# --------------------------

# Exported To:

# {file_path}
# """


# ======================================
# DEFECT AGENT
# ======================================

def defect_analysis_agent(
    context,
    question
):

    prompt = f"""
You are a Senior Defect Analysis Agent.

Analyze:

- Root Cause
- Impact
- Severity
- Priority
- Recommendations

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    
    return response.content
#     return f"""
# {response.content}

# --------------------------

# Exported To:

# {file_path}
# """


# ======================================
# TRACEABILITY AGENT
# ======================================

def requirement_traceability_agent(
    context,
    question
):

    prompt = f"""
You are a Requirement Traceability Agent.

Create:

- Requirement Mapping
- Coverage Matrix
- Missing Coverage
- Recommendations

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content
#     return f"""
# {response.content}

# --------------------------

# Exported To:

# {file_path}
# """


# ======================================
# REGRESSION AGENT
# ======================================

def regression_risk_agent(
    context,
    question
):

    prompt = f"""
You are a Regression Risk Agent.

Analyze:

- High Risk Areas
- Impacted Modules
- Regression Scope
- Priorities

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content
#     return f"""
# {response.content}

# --------------------------

# Exported To:

# {file_path}
# """


# ======================================
# QA REPORT AGENT
# ======================================

def qa_report_agent(context):

    prompt = f"""
You are a QA Reporting Agent.

Create:

- Executive Summary
- Risks
- Findings
- Recommendations

Context:
{context}
"""

    response = llm.invoke(prompt)

    return response.content


# ======================================
# COVERAGE PIPELINE
# ======================================

def coverage_analysis_pipeline(
    context,
    question
):

    traceability_output = (
        requirement_traceability_agent(
            context,
            question
        )
    )

    test_output = (
        test_case_agent(
            traceability_output,
            question
        )
    )

    risk_output = (
        regression_risk_agent(
            test_output,
            question
        )
    )

    combined = f"""

TRACEABILITY

{traceability_output}

TEST CASES

{test_output}

REGRESSION

{risk_output}
"""

    final_report = qa_report_agent(
        combined
    )

    return final_report


# ======================================
# AUTOMATION AGENT
# ======================================

def automation_agent(question):

    query = question.lower()

    simulation_keywords = [
        "mock",
        "simulate",
        "simulation",
        "demo",
        "demonstration"
    ]

    if (
        "login" in query
        and any(
            keyword in query
            for keyword in simulation_keywords
        )
    ):

        return run_mock_login_test()

    prompt = f"""
You are a Senior QA Automation Engineer.

Help the user with their automation testing request.

You can provide:

- Automation test scenarios
- Selenium automation scripts
- Java and Python examples
- Cucumber feature files
- Step definitions
- TestNG examples
- Automation framework recommendations
- Execution instructions
- Troubleshooting guidance

IMPORTANT:

You cannot execute actual browser automation tests
in the current application.

Never claim that a test was executed.

Never report actual PASS or FAIL results unless
verified execution results are provided by the user.

Clearly distinguish generated automation code,
simulated results and actual execution results.

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content


# ======================================
# COORDINATOR AGENT
# ======================================

def coordinator_agent(
    query_type,
    context,
    question
):

    if query_type == "test_case":

        return test_case_agent(
        context,
        question
    )

    elif query_type == "defect_analysis":

        return defect_analysis_agent(
            context,
            question
        )

    elif query_type == "traceability":

        return requirement_traceability_agent(
            context,
            question
        )

    elif query_type == "regression_risk":

        return regression_risk_agent(
            context,
            question
        )

    elif query_type == "coverage_pipeline":

        return coverage_analysis_pipeline(
            context,
            question
        )
    elif query_type == "website_testing":

        return website_testing_agent(
        context,
        question
    )
    
    elif query_type == "planning":

        return planning_agent(
        question
    )
    elif query_type == "automation":

        return automation_agent(
            question
        )

    elif query_type == "web_search":

        return web_search_agent(
        context,
        question
    )

    else:

    # Fallback for any unrecognized query
        prompt = f"""
You are a helpful AI QA assistant.

The router could not identify a specialized workflow,
so answer the user's question as best as possible.

Use context if available.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content

def website_testing_agent(
    context,
    question
):
    prompt = f"""
You are a Senior Website Testing Agent.

Generate:

1. Functional Tests

2. UI Tests

3. Negative Tests

4. Security Tests

5. Performance Risks

Question:

{question}
"""
    response = llm.invoke(prompt)

    return response.content

def planning_agent(question):
    prompt = f"""
You are an AI Planning Agent.

Your job is to break the user's request
into logical QA tasks.

Question:

{question}

Return:

1. Step-by-step plan
2. Recommended QA activities
"""
    response = llm.invoke(prompt)

    return response.content

# Web Search Agent

def web_search_agent(context, question):

    print("Web Search Agent Activated")
    

    search_results = web_search(question)

    prompt = f"""
You are a live web research assistant.

Runtime Date and Time:
{get_datetime_context()}

Use the live web search results below to answer
the user's question.

For questions involving today, latest, current
or recent information, use the runtime date
as the reference date.

Do not use historical conversation dates
as the current date.

Do not present outdated information as current.

Include relevant source URLs when available.

If the search results do not contain sufficient
current information, clearly state that the
information could not be verified.

Web Search Results:
{search_results}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content