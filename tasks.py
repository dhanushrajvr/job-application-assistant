from agents import jd_parser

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
