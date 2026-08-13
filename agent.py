import ollama

from tools import get_current_time, add_task, get_tasks


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "현재 날짜와 시간을 반환합니다.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "add_task",
            "description": "새로운 일정을 추가합니다.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "일정 제목"
                    },
                    "duration": {
                        "type": "integer",
                        "description": "일정 시간(분)"
                    },
                    "date": {
                        "type": "string",
                        "description": "일정 날짜. YYYY-MM-DD 형식"
                    }
                },
                "required": ["title", "duration", "date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_tasks",
            "description": "특정 날짜의 일정을 조회합니다.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "조회할 날짜. YYYY-MM-DD 형식"
                    }
                },
                "required": ["date"]
            }
        }
    }
]


def execute_tool(tool_name, arguments):

    if tool_name == "get_current_time":
        return get_current_time()

    elif tool_name == "add_task":
        return add_task(**arguments)

    elif tool_name == "get_tasks":
        return get_tasks(**arguments)

    else:
        return f"알 수 없는 Tool입니다: {tool_name}"


def run_agent(user_input):

    messages = [
        {
            "role": "user",
            "content": user_input
        }
    ]

    while True:

        response = ollama.chat(
            model="qwen3",
            messages=messages,
            tools=TOOLS
        )
        print("QWEN RESPONSE:")
        print(response)
        message = response["message"]

        messages.append(message)

        if not message.get("tool_calls"):
            return message["content"]

        for tool_call in message["tool_calls"]:

            tool_name = tool_call["function"]["name"]
            arguments = tool_call["function"]["arguments"]

            print(f"\n[Tool 실행] {tool_name}")
            print(f"[Arguments] {arguments}")

            result = execute_tool(
                tool_name,
                arguments
            )

            print(f"[Result] {result}")

            messages.append(
                {
                    "role": "tool",
                    "content": str(result)
                }
            )