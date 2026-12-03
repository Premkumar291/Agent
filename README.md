# Resume Matcher

A command-line Python application that compares a resume with a job description using the Groq API. It extracts text from a PDF resume, reads a plain-text job description, and prints an analysis of qualifications, matching skills, gaps, strengths, recommendations, and an explainable match score.

## Requirements

- Python
- A Groq API key

## Setup

From the project directory, create and activate a virtual environment, then install the dependencies:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a local environment file from the example:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set your Groq API key and a model available to your account:

```dotenv
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

## Inputs

The application currently expects these files:

- Resume PDF: `data/Premkumar_P_resume.pdf`
- Job description text: `data/job_discribe.txt`

Run the application from the project directory because these paths are relative to the current working directory. To use different files, update the path constants in `main.py`.

The resume PDF must contain extractable text; scanned or image-only PDFs are not supported by the current text extraction.

## Run

```powershell
python main.py
```

## Privacy

The application sends the extracted resume text and job description to Groq for analysis. Avoid using documents unless you are comfortable processing their contents through the Groq API.
