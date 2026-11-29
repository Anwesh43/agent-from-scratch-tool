## OpenAI request 

```
payload = {
    "messages: [],
    "model":"openai:gpt-5.2",
    "tools": tools,
    "tool_choice": "auto",
    "parallel_tool_calls": true,
    "stream": false  
}
```

```
tools = [
    {
        "type": "function",
        "function": {
            "name": "name1",
            "description": "description1",
            "parameters": {
                "type":"object",
                "properties": {
                    "p1": {
                        "type": "string",
                        "description": "p1 is used for"
                    }
                },
                "required": ["p1"],
                "additionalProperties": false
            },
            "strict": true
        }
    }
]
```

#Response
```
    {
        "choices": [
            {
                "message": {
                    "role": "assistant",
                    "content": "",
                    "tool_calls": [
                        {
                            "id": "tool_call_id",
                            "type": "function",
                            "function": {
                                "name": "f1",
                                "arguments": "{}"
                            }
                        }
                    ]
                }
                "finish_reason": "tool_calls"
            }
        ]
    }
```

## Appending messages 
```
messages.append(
    {
        "role": "assistant",
        "content": "",
        "tool_calls": [
            {
                "id": "tool_call_id",
                "type": "function",
                "function": {
                    "name": "f1",
                    "arguments": "{}"
                }
            }
        ]
    }
)

messages.append({
    "role": "tool",
    "tool_call_id": "tool_call_id",
    "content": json.dumps(result)
})
```

```
Finish reason
stop	Generation completed	Return content
tool_calls	Model requested tools	Return tool calls
length	Token budget exhausted	Handle partial output
content_filter	Output was filtered	Handle incomplete output
```

## Response format 

```
    response_format: {"type": "json_object"}
```

## json schema
```
{
    "type": "json_schema",
    "json_schema": {
        "name": "user_profile",
        "strict": true,
        "schema": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string"
                },
                "age": {
                    "type": "integer"
                }
            },
            "required": ["name", "age"],
            "additionalProperties": false
        }
    }
}
```