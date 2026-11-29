from tools.serp_tools import getImageResults, getSearchResults
from typing import Dict 
import json 

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"writing data on {fileName}")

if __name__ == "__main__":
    writeFile("image_results.json", getImageResults("coffee", location="Bengaluru, Karnataka, India"))
    writeFile("search_results.json", getSearchResults("coffee", location="Bengaluru, Karnataka, India"))