from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from agent.state import State

# Load Environment variables
load_dotenv()

# Initialize Groq Model
llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# 1. Experinece Analysis Node
def categorize_experience(state:State):
    print("\n Analyzing Candidate Experience...")

    prompt=ChatPromptTemplate.from_template(
        """
        Analyze The Candidate's Resume.
        Identify their total professional software development experience,
        based only on the information provided.

        Categorize them as:
        Entry Level
        Mid Level
        Senior Level
        Unkonwn

        Return ONLY the category name.
        Candidate Resume :
        {resume}
        """
    )

    chain=prompt|llm
    result=chain.invoke({"resume":state["resume"]})

    experience_level=result.content.strip()
    print("Experience Level:",experience_level)

    return {"experience_level":experience_level}

# 2. Skill Matching Node

def assess_skill(state:State):
    print("\n Comparing Candidate Skills with JD.")

    prompt=ChatPromptTemplate.from_template(
        """
        You are an AI recruitment screening assistant.
        Compare the candidate's resume with the JOB DESCRIPTION.

        Identify:
        1. Skills demonstrated by the candidate.
        2. Required Skills not demonstrated in the resume.
        3. Overall Skill Match

        Use these matching categories:
        Strong Match:
        Candidate demonstrated most important required skills.
        Partial Match:
        Candidate demonstrated some important required skills.
        Weak Match:
        Candidate demonstrated very few important required skills.

        IMPORTANT:
        - Do not assume a skill based on unrelated experience.
        - Consider transferable technical skills when relevant.
        - Assess only job-related evidence

        Return The Result in EXACTLY this format:
        MATCH_LEVEL: Strong Match / Partial Match / Weak Match
        MATCHED_SKILLS: List the demonstrated skills.
        MISSING_SKILLS: List the skills not demonstrated.

        JOB DESCRIPTION:
        {job_description}

        CANDIDATE RESUME:
        {resume}
        """
    )

    chain=prompt|llm
    result=chain.invoke({
        "job_description":state["job_description"],
        "resume":state["resume"]
    })

    response=result.content.strip()
    print("\n AI Skill Analysis:")
    print(response)

    # Extract Results
    details={}

    for line in response.splitlines():
        if ":" in line:
            key,value=line.split(":",1)
            details[key.strip().upper()]=value.strip()

    skill_match=details.get("MATCH_LEVEL","Needs Review")
    if skill_match.lower() not in ["strong match","partial match","weak match"]:
        skill_match="Needs Review"

    matched_skills=details.get("MATCHED_SKILLS","Not Identified")
    missing_skills=details.get("MISSING_SKILLS","not Identified")

    return {
        "skill_match":skill_match,
        "matched_skills":matched_skills,
        "missing_skills":missing_skills
    }

# 3. Shortlisting Candidate Node

def shortlist_candidate(state:State):
    print("\n Candidate is Recommended for Shortlisting")
    return {
        "recommendation":"Strong Match - Recommended for HR shortlisting"
    }

# 4. recruiter Review Node

def recruiter_review(state:State):
    print("\n Candidate Requires Recruiter Review")
    return {
        "recommendation":"Partial Match - Requires Recruiter Review"
    }

# 5. Not recommended Node

def not_recommended(state:State):
    print("\n Candidate is Not Recommended for Shortlisting")
    return {
        "recommendation":(
            "Weak Match - Not Recommended for Shortlisting. "
            "Final Decision requires HR Review."
        )
    }
