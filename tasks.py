from agents import jd_parser, resume_tailor

from crewai import Task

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
    agent=jd_parser,
    output_file="output/jd_analysis.md"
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
