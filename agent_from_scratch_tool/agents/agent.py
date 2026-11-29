from openai import OpenAI
from typing import Dict, List 
from dotenv import load_dotenv 
import asyncio 
import json 

load_dotenv()

class Agent:
    def __init__(self, model : str, system_prompt : str = "", jsonSchema : Dict = None):
        self.system_prompt = system_prompt 
        self.tools = []
        self.model = model 
        self.toolMap = {}
        self.messages = [{
            "role": "system",
            "content": system_prompt
        }]
        self.jsonSchema = jsonSchema
        self.client = OpenAI()
        

        


    def tool(self, description : str, name : str, properties : Dict):
        def decorator(fn):
            self.toolMap[name] = fn 
            self.tools.append({
                "name": name, 
                "description": description,
                "paramters": {
                    "type": "object",
                    "properties": properties,

                },
                "strict": "true"
            })
        return decorator

    def _parseResponse(self, response):
        if "choices" in response:
            if len(response["choices"]) > 0:
                return response["choices"][0]
        return None

    async def _executeTool(self, toolCall):
        if "function" in toolCall:
            toolCallId = toolCall["id"]
            if "name" in toolCall["function"] and toolCall["function"]["name"] in self.toolMap:
                result = self.toolMap[toolCall["function"]["name"]](**json.loads(toolCall["function"]["args"]))
                self.messages.append({
                    "role": "tool",
                    "tool_call_id": toolCallId,
                    "content": json.dumps(result)
                })


    
    def invoke(self, userPrompt : str):
        print("TOOLS_REGISTERED", self.tools)
        self.messages.append({
            "role": "user",
            "content": userPrompt 
        })
        paramsMap = {
            "messages": self.messages
        }
        paramsMap = {
            "model": self.model, 
        }
        if self.jsonSchema is not None:
            paramsMap = {
                "json_schema": self.jsonSchema
            }
        paramsMap = {
            "tool_choice": "auto",
            "parallel_tool_calls": True,
        }
        response = self.client.chat.completions.create(**paramsMap)
        choice = self._parseResponse(response=response)
        
        if choice == None:
            return {
                "status": "Error"
            }
        i = 1
        while not(choice["finish_reason"] == "stop"):
            print(f"Iteration {i}", choice)
            i = i + 1
            if choice["finish_reason"] == "tool_calls":
                toolCalls = choice["message"]["tool_calls"]
                self.messages = self.messages.append(choice["message"])
                toolCallExecution = []
                for toolCall in toolCalls:
                    toolCallExecution.append(self._executeTool(toolCall=toolCall))
                asyncio.run(asyncio.gather(toolCallExecution))
                paramsMap["messages"] = self.messages
                response = self.client.chat.completions.create(**paramsMap)
                choice = self._parseResponse(response=response)
            return choice["message"]["content"]



