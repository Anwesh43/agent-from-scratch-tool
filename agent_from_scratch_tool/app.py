from agents.agent import Agent 
from tools.serp_tools import getSearchResults, getImageResults, writeHTMLStr
from prompts.system_prompt import SYSTEM_PROMPT
import sys 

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

htmlToolDefn = {
    "htmlStr": {
        "type": "string",
        "description": "beautiful html string for the report"
    },
    "fileName": {
        "type": "string",
        "description": "appropriate fileName for the html file"
    }
}

@agent.tool(name= "searchResults", description="search for results for a query in a location", properties=toolDefns)
def searchResults(query : str, location : str):
    return getSearchResults(query=query, location=location)


@agent.tool(name = "imageResults", description="search for images for a query in a location", properties=toolDefns)
def imageResults(query : str, location : str):
    return getImageResults(query=query, location=location)

@agent.tool(name = "writeHTML", description="writting beautiful html report in appropriate filename", properties=htmlToolDefn)
def writeHTML(htmlStr : str, fileName : str):
    return writeHTMLStr(htmlStr = htmlStr, fileName = fileName)


if len(sys.argv) > 1:
    prompt = " ".join(sys.argv[1:])
    print(agent.invoke(prompt))


