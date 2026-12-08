from langgraph.graph import StateGraph,START,END
from agent.state import State
from agent.nodes import (
    categorize_experience,
    assess_skill,
    shortlist_candidate,recruiter_review,
    not_recommended
)

# Conditional Routing Function

def route_candidate(state:State):
    skill_match=state["skill_match"].strip().lower()

    if skill_match=="strong_match":
        return "shortlist"
    elif skill_match=="partial_match":
        return "review"
    elif skill_match=="weak_match":
        return "not_recommended"
    else:
        return "review"  

# Create Graph
graph=StateGraph(State)

# Register Nodes
graph.add_node("categorize_experience",categorize_experience)
graph.add_node("assess_skill",assess_skill)
graph.add_node("shortlist_candidate",shortlist_candidate)
graph.add_node("recruiter_review",recruiter_review)
graph.add_node("not_recommended",not_recommended)

# Connect The Nodes
graph.add_edge(START,"categorize_experience")
graph.add_edge("categorize_experience","assess_skill")

graph.add_conditional_edges(
    "assess_skill",
    route_candidate,{
        "shortlist":"shortlist_candidate",
        "review":"recruiter_review",
        "not_recommended":"not_recommended"
    }

)

# Final Nodes To END
graph.add_edge("shortlist_candidate",END)
graph.add_edge("recruiter_review",END)
graph.add_edge("not_recommended",END)

# Compile Graph
app=graph.compile()