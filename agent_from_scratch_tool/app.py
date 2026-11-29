from agents.agent import Agent 
from tools.serp_tools import getSearchResults, getImageResults


agent = Agent(
    model="gpt-5.2",
    system_prompt="You ar"
)

def searchResults(query : str, location : str):
    print()