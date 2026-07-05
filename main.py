from crewai import Crew, Process

from agents import jd_parser, resume_tailor
from tasks import parser_task, resume_tailor_task

JD_PATH = "./inputs/sample_job_description.txt"
RESUME_PATH = "./inputs/sample_resume.txt"

JAA_crew = Crew(
    agents=[jd_parser, resume_tailor],
    tasks=[parser_task, resume_tailor_task],
    verbose=True,
    process=Process.sequential
)

if __name__ == "__main__":
    print("=" * 60)
    print("Job Application Assistant")
    print("=" * 60)

    result = JAA_crew.kickoff(
        inputs={
            "job_description_path": JD_PATH,
            "resume_path": RESUME_PATH
        } 
    )
