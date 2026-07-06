from agents import jd_parser, resume_tailor, cover_letter_writer

from crewai import Task, TaskOutput
from pydantic import BaseModel, Field

# Pydantic Models
class JobDescriptionAnalysis(BaseModel):
    job_title: str = Field(description="Target job title")
    company_type: str = Field(description="Company or organization type if mentioned")
    required_skills: list[str] = Field(description="Technical and professional skills")
    responsibilities: list[str] = Field(description="Main responsibilities")
    required_experience: list[str] = Field(description="Required experience")
    keywords: list[str] = Field(description="ATS keywords")
    summary: str = Field(description="Overall summary of the hiring requirements")

# Guardrails
def validate_jd(result: TaskOutput):
    report = result.pydantic

    if report is None:
        return (False, "No structured output generated.")
    if len(report.required_skills) < 3:
        return (False, "At least three skills must be identified.")
    if len(report.keywords) < 5:
        return (False, "At least five ATS keywords must be extracted.")

    return (True, report)

# JD parser task
parser_task = Task(
    description="""
        Read the job description located at: {job_description_path}
        Your objectives are:
            1. Read the complete job description.
            2. Identify:
                • Job title
                • Company type
                • Required technical skills
                • Soft skills
                • Responsibilities
                • Experience requirements
                • ATS keywords
            3. Rank the skills by importance.
            4. Produce a structured hiring report.

        Do not make assumptions.
        Only use information present in the job description.
    """,
    expected_output="""
        A structured markdown report containing:
            - Job title
            - Company type
            - Technical skills
            - Soft skills
            - Responsibilities
            - Experience required
            - ATS keywords
            - Ranked skills
    """,
    output_pydantic=JobDescriptionAnalysis,
    guardrail=validate_jd,
    agent=jd_parser,
    output_file="output/jd_analysis.json"
)

# Resume tailor task
resume_tailor_task = Task(
    description="""
        Read the candidate resume located at: {resume_path}

        Using the Job Description Analysis:
            1. Match every resume achievement to a job requirement.
            2. Prioritize the strongest evidence.
            3. Reorder resume sections.
            4. Rewrite bullet points for clarity.
            5. Remove unnecessary emphasis from unrelated work.
            6. Preserve factual accuracy.

        Never invent experience, companies, projects, skills, numbers, or achievements.
        Return a fully tailored resume in Markdown.
    """,
    expected_output="""
        A professionally rewritten resume that:
            - Matches the target job
            - Uses ATS-friendly wording
            - Highlights relevant achievements
            - Maintains factual accuracy
    """,
    context=[parser_task],
    agent=resume_tailor,
    output_file="output/tailored_resume.md",
)

cover_letter_task = Task(
    description="""
        Write a personalized cover letter.
        
        Use:
            • Job Description Analysis
            • Tailored Resume

        Requirements:
            1. Address the employer naturally.
            2. Explain why the candidate fits the role.
            3. Reference achievements from the resume.
            4. Demonstrate understanding of the job description.
            5. Maintain a professional tone.
            6. Keep the letter approximately 300–450 words.

        Avoid generic phrases.
        Avoid repeating the resume verbatim.
        The letter should feel personally written for this employer.
    """,
    expected_output="""
        A polished cover letter suitable for direct submission.
    """,
    context=[parser_task, resume_tailor_task],
    agent=cover_letter_writer,
    output_file="output/cover_letter.md",
)