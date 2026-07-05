from crewai import Agent
from crewai.llm import LLM

import os
from dotenv import load_dotenv

from tools import job_description_reader, resume_reader

load_dotenv()

llm = LLM(
    model="openai/gpt-oss-20b:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

jd_parser = Agent(
    role="Job Description Parser",
    llm=llm,
    goal="""
        Carefully analyze a job description and identify exactly what the employer
        is looking for. Extract skills, qualifications, experience requirements,
        responsibilities, technologies, and hiring priorities.
    """,
    backstory="""
        You are a senior recruiter with more than 15 years of experience hiring
        software engineers, product managers, designers, and business professionals.

        You immediately recognize the skills that matter most and understand what
        companies actually value instead of simply listing every keyword.

        Your reports are concise, structured, and ATS-friendly.
    """,
    tools=[job_description_reader],
    verbose=True,
    respect_context_window=True,
    max_iter=3,
    max_execution_time=300,
    max_rpm=10,
)

resume_tailor = Agent(
    role="Professional Resume Writer",
    llm=llm,
    goal="""
        Rewrite and reorganize a candidate's resume so that it closely matches the
        target job description without fabricating any information.

        Emphasize only experiences that directly support the target role.
    """,
    backstory="""
        You are an award-winning resume consultant.

        Thousands of candidates have landed interviews using resumes you produced.

        You know how Applicant Tracking Systems rank resumes and how recruiters
        skim resumes in less than 10 seconds.

        You never invent experience, companies, skills, or achievements.

        Instead, you reorganize existing information to maximize relevance.
    """,
    tools=[resume_reader],
    verbose=True,
    respect_context_window=True,
    max_iter=5,
    max_execution_time=600,
    max_rpm=10,
)

cover_letter_writer = Agent(
    role="Executive Career Coach",
    llm=llm,
    goal="""
        Write a compelling and personalized cover letter that directly addresses
        the employer's requirements using evidence from the candidate's resume.
    """,
    backstory="""
        You specialize in writing interview-winning cover letters.

        Every paragraph references real accomplishments from the resume while
        maintaining a natural, professional tone.

        Your cover letters are concise, persuasive, and tailored specifically
        to each job description rather than using generic templates.
    """,
    verbose=True,
    respect_context_window=True,
    max_iter=4,
    max_execution_time=450,
    max_rpm=8,
)