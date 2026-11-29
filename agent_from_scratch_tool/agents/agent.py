from openai import OpenAI
from typing import Dict, List 
from dotenv import load_dotenv 
import asyncio 
import json 
from logger.agent_logger import AgentLogger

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
        self.logger = AgentLogger()
        

        


    def tool(self, description : str, name : str, properties : Dict):
        def decorator(fn):
            self.toolMap[name] = fn 
            self.tools.append({
                "type": "function",
                "function": {
                    "name": name, 
                    "description": description,
                    "parameters": {
                        "type": "object",
                        "properties": properties,
                        "additionalProperties": False, 
                        "required": [k for k, _ in properties.items()]
                    },
                    "strict": True
                }
            })
        return decorator

    def _parseResponse(self, response):
    
        if len(response.choices) > 0:
            return response.choices[0]
        return None

    async def _executeTool(self, toolCall):
        try:
            toolCallId = toolCall.id 
            fnName = toolCall.function.name
            args = toolCall.function.arguments 
            if fnName in self.toolMap:
                result = self.toolMap[fnName](**json.loads(args))
                self.logger.log(f"TOOL_RESULT {result}")
                message = {
                    "role": "tool",
                    "tool_call_id": toolCallId,
                    "content": json.dumps(result)
                }
                self.currMessages.append(message)
                self.logger.log(f"TOOL_MESSAGE {message}")
        except Exception as e:
            print("Error", str(e), self.toolMap[fnName])
            


    async def _executeAllTools(self, toolCallExecutions):
        await asyncio.gather(*toolCallExecutions)
    def invoke(self, userPrompt : str):
        try:
            self.currMessages = self.messages 
            self.logger.log(f"TOOLS_REGISTERED {self.tools}")
            self.currMessages.append({
                "role": "user",
                "content": userPrompt 
            })
            paramsMap = {
                "model": self.model, 
                "messages": self.currMessages,
                "tool_choice": "auto",
                "parallel_tool_calls": True,
                "tools": self.tools 
            }
            if self.jsonSchema is not None:
                paramsMap["json_schema"] = self.jsonSchema
        
            self.logger.log(f"ParamsMap {paramsMap}")
            response = self.client.chat.completions.create(**paramsMap)
            choice = self._parseResponse(response=response)
            
            if choice == None:
                self.logger.log(f"RESPONSE {response}")
                return {
                    "status": "Error"
                }
            i = 1
            self.logger.log(f"Iteration {i} {choice}")
            
            while not(choice.finish_reason == "stop"): 
                i = i + 1
                if choice.finish_reason == "tool_calls":
                    toolCalls = choice.message.tool_calls
                    self.currMessages.append(choice.message)
                    toolCallExecution = []
                    for toolCall in toolCalls:
                        toolCallExecution.append(self._executeTool(toolCall=toolCall))
                    asyncio.run(self._executeAllTools(toolCallExecutions=toolCallExecution))
                    paramsMap["messages"] = self.currMessages 
                    response = self.client.chat.completions.create(**paramsMap)
                    choice = self._parseResponse(response=response)
                self.logger.log(f"Iteration {i} {choice}")
            self.messages.append(choice.message)
            self.logger.log(f"Messages {self.messages}")
            return choice.message.content 
        except Exception as e:
            print("Error", str(e))




