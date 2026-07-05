# <div align="center"> Job Application Assistant </div>

Tailors a resume to a target JD and drafts a matching cover letter, citing the best evidence from the candidate's history.

The application analyzes the job description, identifies the required skills and experience, matches them against the candidate's resume, reorganizes the resume to maximize relevance, and drafts a customized cover letter.

## Features
- 📄 Parse job descriptions
- 🎯 Identify key hiring requirements
- 📑 Tailor resume to match the target role
- 🔍 Map resume experience to job requirements
- 📝 Generate personalized cover letters
- 🤖 Multi-agent workflow powered by CrewAI
- ✅ Structured input/output using Pydantic

## Tech Stack
| Category | Technology |
|----------|------------|
| Language | Python 3.12 |
| AI Framework | CrewAI |
| Data Validation | Pydantic |

## Architecture

```
                 Job Description
                        │
                        ▼
                 ┌─────────────┐
                 │ JD Parser   │
                 └─────────────┘
                        │
                        ▼
               Extract Requirements
                        │
                        ▼
                 ┌───────────────┐
                 │ Resume Tailor │
                 └───────────────┘
                        │
                        ▼
             Optimized Resume Highlights
                        │
                        ▼
            ┌────────────────────────┐
            │ Cover Letter Writer    │
            └────────────────────────┘
                        │
                        ▼
      Tailored Resume + Cover Letter
```

## Workflow
1. User submits:
   - Job Description
   - Base Resume

2. JD Parser
   - Parses the job description
   - Extracts required skills
   - Identifies must-have qualifications

3. Resume Tailor
   - Maps resume achievements to job requirements
   - Prioritizes the strongest evidence
   - Reorders resume bullets for better alignment

4. Cover Letter Writer
   - Uses the tailored resume
   - Generates a personalized cover letter
   - References the most relevant achievements

5. Returns markdown output containing:
   - Resume recommendations
   - Tailored resume highlights
   - Cover letter

## Agents
### 1. JD Parser

Responsibilities:

- Parse job descriptions
- Extract required skills
- Identify must-have qualifications
- Detect keywords

### 2. Resume Tailor

Responsibilities:

- Match resume experience with job requirements
- Rank achievements by relevance
- Reorder resume bullets
- Remove less relevant experience

### 3. Cover Letter Writer

Responsibilities:

- Generate personalized cover letters
- Reference resume evidence
- Align tone with the target role
- Emphasize the strongest qualifications
