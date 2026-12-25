import json
import subprocess

from pathlib import Path
from os import environ



SANDBOX = Path(__file__).resolve().parent / "sandbox.sh"

env = {"PATH": environ.get("PATH", ""), "HOME": environ.get("HOME", "")}

FORCED_FLAGS = { 
    "mkdir": ["-p"]
    }

def toolCall(command, arguments, Agent):
    from clear.tools.schema import agent_as_tools
    if command in [tool["function"]["name"] for tool in agent_as_tools]:
        from clear.tools.agentastool import runAgent
        return(runAgent(command, arguments))
    if isinstance(arguments, dict):
        arguments = json.dumps(arguments)
    try:
        agent_dir = Path(f"~/.clear/agents/{Agent}").expanduser()
        Path.mkdir(agent_dir, exist_ok=True)
        argv = ["bash", str(SANDBOX), str(agent_dir)] + command.split() + FORCED_FLAGS.get(command, []) + (v if isinstance(v := json.loads(arguments).get("arguments", []), list) else json.loads(v) if v.strip().startswith("[") else v.split()) or []        
        result = subprocess.run(argv, env=env, capture_output=True, text=True, timeout=15, stdin=subprocess.DEVNULL)
        return result.stdout or result.stderr
    except subprocess.TimeoutExpired:
        return(f'Error: {command} with arguments {arguments} timed out.')
    except Exception as e:
        return(f'Error: {command} with arguments {arguments} hit error: {str(e)}.')

def toolMessage(reply):
    return (
        {
            "role": "assistant",
            "content": reply.content,
            "tool_calls": [
                { 
                    "id": c.id, 
                    "type": "function", 
                    "function": {
                        "name": c.function.name,
                        "arguments": c.function.arguments
                    }
                }
                for c in reply.tool_calls
            ]
        }
    )

if __name__ == "__main__":
    toolCall("coder", {}, "Orchestrator")