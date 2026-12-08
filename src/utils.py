
from pypdf import PdfReader


def extract_resume(pdf_path):
    """Extract text from a resume PDF."""

    reader = PdfReader(str(pdf_path))
    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    if not resume_text.strip():
        raise ValueError(
            "Could not extract text from the PDF. "
            "Check whether it is a scanned document."
        )

    return resume_text


def extract_job_description(file_path):
    """Read the job description text file."""

    with open(file_path, "r", encoding="utf-8") as file:
        job_description = file.read()

    if not job_description.strip():
        raise ValueError("Job description is empty.")

    return job_description
