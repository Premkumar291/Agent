import os
from groq import Groq
from dotenv import load_dotenv

from .prompt import system_prompt

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = os.getenv("GROQ_MODEL")

# print(f"Model: {MODEL}")
SYSTEM_PROMPT = system_prompt()


def analyze_resume(resume, job_description):

    response = client.chat.completions.create(

        model=MODEL,

        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"""
                RESUME:
                {resume}

                JOB DESCRIPTION:
                {job_description}

                Compare both documents and
                provide the complete analysis.
                """
            }
        ],

        temperature=0.2

    )

    # print(response)
    return response.choices[0].message.content