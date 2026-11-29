from agents.agent import Agent 
from tools.serp_tools import getSearchResults, getImageResults
from prompts.system_prompt import SYSTEM_PROMPT

agent = Agent(
    model="gpt-5.2",
    system_prompt=SYSTEM_PROMPT
)

toolDefns = {
    "query": {
        "type": "string",
        "description": "query to search for"
    },
    "location": {
        "type": "string",
        "description": "location where to search from"
    }
}

@agent.tool(name= "searchResults", description="search for results for a query in a location", properties=toolDefns)
def searchResults(query : str, location : str):
    return getSearchResults(query=query, location=location)


@agent.tool(name = "imageResults", description="search for images for a query in a location", properties=toolDefns)
def imageResults(query : str, location : str):
    return getImageResults(query=query, location=location)


print(agent.invoke("tell me more about coffee in Bengaluru, Karnataka, India"))


