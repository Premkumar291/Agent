from src import ai_matcher, utils

RESUME_PATH = "./data/Premkumar_P_resume.pdf"
JOB_DESCRIPTION_PATH = "./data/job_discribe.txt"


def main():

    try:
        print("\nExtracting resume PDF")

        resume = utils.extract_resume(RESUME_PATH)

        print("Resume extracted successfully.")

        print("\nReading job description")

        job_description = utils.extract_job_description(
            JOB_DESCRIPTION_PATH
        )

        print("Job description loaded")

        print("\nAnalyzing resume against job description\n")

        result = ai_matcher.analyze_resume(
            resume,
            job_description
        )

        print("                    ANALYSIS REPORT \n\n")

        print(result)

    except FileNotFoundError as error:
        print(f"\nFile not found: {error}")
        print("Check that the input files exist in the data folder.")

    except Exception as error:
        print(f"\nAn unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
