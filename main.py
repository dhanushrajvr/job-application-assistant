from crewai import Crew, Process
import os

from agents import jd_parser, resume_tailor, cover_letter_writer
from tasks import parser_task, resume_tailor_task, cover_letter_task

JD_PATH = "./inputs/sample_job_description.txt"
RESUME_PATH = "./inputs/sample_resume.txt"

JAA_crew = Crew(
    agents=[jd_parser, resume_tailor, cover_letter_writer],
    tasks=[parser_task, resume_tailor_task, cover_letter_task],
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

    print("Job Application Assistant completed successfully.\n")

    print(f"Cover Letter: {os.path.abspath('output/cover_letter.md')}\n")
    print(result)
    print("\n", "=" * 60, "\n")
    print(f"Tailored Resume: {os.path.abspath('output/tailored_resume.md')}\n")
    f = open("output/tailored_resume.md", "r")
    print(f.read())
    f.close()