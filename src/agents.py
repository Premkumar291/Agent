
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from .prompt import (
    RESUME_ANALYST_PROMPT,
    JOB_ANALYST_PROMPT,
    MATCHING_ANALYST_PROMPT,
    CAREER_ADVISOR_PROMPT
)

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

# Initialize Groq LLM
llm = ChatGroq(
    model=os.getenv("GROQ_MODEL"),
    temperature=0.2,
    api_key=api_key
)


# Agent 1: Resume Analyst
def resume_analyst(resume):

    response = llm.invoke([
        SystemMessage(content=RESUME_ANALYST_PROMPT),
        HumanMessage(content=f"RESUME:\n{resume}")
    ])

    return response.content


# Agent 2: Job Description Analyst
def job_analyst(job_description):

    response = llm.invoke([
        SystemMessage(content=JOB_ANALYST_PROMPT),
        HumanMessage(
            content=f"JOB DESCRIPTION:\n{job_description}"
        )
    ])

    return response.content


# Agent 3: Matching Analyst
def matching_analyst(resume_analysis, job_analysis):

    response = llm.invoke([
        SystemMessage(content=MATCHING_ANALYST_PROMPT),
        HumanMessage(content=f"""
        RESUME ANALYSIS:
        {resume_analysis}

        JOB DESCRIPTION ANALYSIS:
        {job_analysis}
        """)
    ])

    return response.content


# Agent 4: Career Advisor
def career_advisor(matching_analysis):

    response = llm.invoke([
        SystemMessage(content=CAREER_ADVISOR_PROMPT),
        HumanMessage(
            content=f"MATCHING ANALYSIS:\n{matching_analysis}"
        )
    ])

    return response.content
