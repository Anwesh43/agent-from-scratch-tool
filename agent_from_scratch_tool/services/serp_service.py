from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv 
import os 
from typing import Dict 
import json 

load_dotenv()

class SerpService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]

    def _handleError(self, e):
        print("Error", e)
        return {
            "status": "Error",
            "message": str(e)
        }

    def _buildBody(self, engine : str, query : str, location : str):
        return {
            "q": query,
            "location": location,
            "engine": engine,
            "google_domain": "google.com",
            "hl": "en",
            "gl": "us",
            "api_key": self.apiKey
        }

    def getSearchResults(self, query : str, location : str = "Bengaluru, Karnataka, India"):
        try:
            qpParams = self._buildBody(engine="google", query=query, location=location)
            result = self.client.getCall(endpoint = "search", qpParams=qpParams)
            with open("tool_response.json", "w") as f:
                f.write(json.dumps(result))
            if "local_results" in result:
                return result["local_results"]
            if "organic_results" in result:
                return result["organic_results"]
        except Exception as e:
            return self._handleError(e)


    def getImageResults(self, query : str, location : str = "Bengaluru, Karnataka, India"):
        try:
            qpParams = self._buildBody(engine = "google_images", query=query, location=location)
            result = self.client.getCall(endpoint = "search", qpParams=qpParams)
            finalResults = []
            if "images_results" in result:
                for imageResult in result["images_results"]:
                    finalResults.append({
                        "thumbnail": imageResult["thumbnail"],
                        "original": imageResult["original"],
                        "title": imageResult["title"],
                        "original_height": imageResult["original_height"],
                        "original_width": imageResult["original_width"]
                    })
            return finalResults
        except Exception as e:
            return self._handleError(e)


        
