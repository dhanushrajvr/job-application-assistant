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

