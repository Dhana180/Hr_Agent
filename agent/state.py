from typing import TypedDict

class State(TypedDict):
    candidate_name:str
    resume:str
    job_description:str
    experience_level:str
    skill_match:str
    matched_skills:str
    missing_skills:str
    recommendation:str