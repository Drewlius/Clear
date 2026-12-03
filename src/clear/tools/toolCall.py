import json
import subprocess


def toolCall(command, arguments):
    try:
        arg = json.loads(arguments)
        result = subprocess.run(args=[command] + list(filter(None, arg.get("arguments") or [])), capture_output=True, text=True, timeout=15)
        return result.stdout
    except subprocess.TimeoutExpired:
        return f'Error: {command} with arguments {arguments} timed out.'
    except Exception as e:
        return f'Error: {str(e)}.'

def toolMessage(reply):
    return {
        "role": "assistant",
        "content": reply.content,
        "tool_calls": [
            {
                "id": c.id, 
                "type": "function",
                "function": {
                 "name": c.function.name,
                 "arguments": c.function.arguments}
            }
            for c in reply.tool_calls
        ],
    }