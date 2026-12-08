from database import get_job,save_candidate
from resume_parser import extract_resume_text
from agent.workflow import app 

# Step 1 : Get Job_id
job_id=int(input("Enter Job Id:"))

# Step 2: Retrive Saved Job Description
job=get_job(job_id)

if job is None:
    print("Job Not Found!")
else:
    job_title=job[1]
    job_description=job[2]

    print("\n Job Details Retrieved Successfully")
    print("Job Title:",job_title)

    #Step 3 Candidate Details:
    candidate_name=input("Enter Name:")
    resume_path=input("Enter Resume PDF path:")

    # Step 4 Extract Text From Resume
    resume_text=extract_resume_text(resume_path)

    # Step 5: Prepare Initial Agent
    initial_state={
        "candidate_name":candidate_name,
        "resume":resume_text,
        "job_description":job_description
    }

    # Step 6: Execute Langgraph Workflow
    print("\n========== Starting AI Screening ==============")
    result=app.invoke(initial_state)

    # Step 7: Display AI Results
    print("\n============ SCREENING RESULTS ================")
    print("Candidate:",candidate_name)
    print("Experience:",result["experience_level"])
    print("Skill_Match:",result["skill_match"])
    print("Matched_Skills:",result["matched_skills"])
    print("Missing_Skills:",result["missing_skills"])
    print("Recommendation:",result["recommendation"])


    # Step 8: Determine HR Review Status
    if result["skill_match"]=="Strong Match":
        status="Pending HR Approval"
    elif result["skill_match"]=="Partial Match":
        status="Recruiter Review"
    else:
        status="HR Review Required"

    # Step 9: Save candidate Results in Database
    save_candidate(
        candidate_name,
        resume_text,
        result["experience_level"],
        result["skill_match"],
        result["recommendation"],
        status
    )

    print("\n Candidate Screening results Saved Successfully.")