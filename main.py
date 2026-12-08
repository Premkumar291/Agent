
from src.utils import (
    extract_resume,
    extract_job_description
)

from src.graph import resume_matcher_graph

# FILE PATHS
RESUME_PATH = "./data/Premkumar_P_resume.pdf"
JOB_DESCRIPTION_PATH = ("./data/job_discribe.txt")


def main():
    try:

        # STEP 1: Extract Resume
        print("\nExtracting resume PDF")
        resume = extract_resume(RESUME_PATH)
        print("Resume extracted successfully.")

        # STEP 2: Read Job Description
        print("\nReading job description")
        job_description = extract_job_description(
            JOB_DESCRIPTION_PATH
        )
        print("Job description loaded successfully.")

        # STEP 3: Prepare Initial Graph State
        print("\nInitializing multi-agent workflow")
        initial_state = {
            "resume": resume,
            "job_description": job_description
        }
        print("Workflow initialized successfully.")

        # STEP 4: Execute LangGraph
        print("\nRunning AI agents")
        print("Please wait while agents analyse the documents.\n")
        result = resume_matcher_graph.invoke(initial_state)

        # Display Final Report
        print("                 FINAL ANALYSIS REPORT")
        print(result["final_report"])


    except FileNotFoundError as error:
        print(f"\nFile not found: {error}")
        print("Please check the files inside the data folder.")

    except Exception as error:
        print(f"\nAn unexpected error occurred: {error}")


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
