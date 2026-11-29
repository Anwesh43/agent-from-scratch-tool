from services.serp_service import SerpService

serpService = SerpService()

def getSearchResults(query : str, location : str):
    print(f"Calling getSearchResults tool for {query} and location {location}")
    return serpService.getSearchResults(query=query, location=location)

def getImageResults(query : str, location : str):
    print(f"Calling getImageResults tool {query} and {location}")
    return serpService.getImageResults(query=query, location=location)
