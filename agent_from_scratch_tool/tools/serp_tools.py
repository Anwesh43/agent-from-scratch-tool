from services.serp_service import SerpService

serpService = SerpService()

def getSearchResults(query : str, location : str):
    print(f"Calling getSearchResults tool for {query} and location {location}")
    return serpService.getSearchResults(query=query, location=location)

def getImageResults(query : str, location : str):
    print(f"Calling getImageResults tool {query} and {location}")
    return serpService.getImageResults(query=query, location=location)

def writeHTMLStr(htmlStr : str, fileName: str):
    print(f"Calling writeHTML tool for {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"html written to {fileName}"
    }