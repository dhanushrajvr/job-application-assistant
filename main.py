from crewai import Crew

from agents import jd_parser
from tasks import parser_task

JD_PATH = "./inputs/sample_job_description.txt"
RESUME_PATH = "./inputs/sample_resume.txt"

JAA_crew = Crew(
    agents=[jd_parser],
    tasks=[parser_task],
    verbose=True,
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
