
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from .agents import (
    resume_analyst,
    job_analyst,
    matching_analyst,
    career_advisor
)

class ResumeMatcherState(TypedDict):

    resume: str
    job_description: str

    resume_analysis: str
    job_analysis: str

    matching_analysis: str
    final_report: str


# AGENT 1: RESUME ANALYST

def run_resume_analyst(state: ResumeMatcherState):

    result = resume_analyst(state["resume"])

    return {
        "resume_analysis": result
    }


# AGENT 2: JOB DESCRIPTION ANALYST

def run_job_analyst(state: ResumeMatcherState):

    result = job_analyst(state["job_description"])

    return {
        "job_analysis": result
    }


# AGENT 3: MATCHING ANALYST

def run_matching_analyst(state: ResumeMatcherState):

    result = matching_analyst(
        state["resume_analysis"],
        state["job_analysis"]
    )

    return {
        "matching_analysis": result
    }


# AGENT 4: CAREER ADVISOR

def run_career_advisor(state: ResumeMatcherState):

    result = career_advisor(
        state["matching_analysis"]
    )

    return {
        "final_report": result
    }


# BUILD LANGGRAPH WORKFLOW

workflow = StateGraph(ResumeMatcherState)


# Register agent nodes
workflow.add_node("resume_analyst", run_resume_analyst)

workflow.add_node("job_analyst", run_job_analyst)

workflow.add_node("matching_analyst", run_matching_analyst)

workflow.add_node("career_advisor", run_career_advisor)


# Starting point: Run first two agents in parallel
workflow.add_edge(START, "resume_analyst")

workflow.add_edge(START, "job_analyst")


# Wait for both agents before matching
workflow.add_edge(
    ["resume_analyst", "job_analyst"],
    "matching_analyst"
)


# Continue sequentially
workflow.add_edge(
    "matching_analyst",
    "career_advisor"
)

workflow.add_edge(
    "career_advisor",
    END
)


# Compile graph
resume_matcher_graph = workflow.compile()
