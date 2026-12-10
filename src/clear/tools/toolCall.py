import json
import subprocess
from pathlib import Path


def toolCall(command, arguments, AGENT="Orchestrator"):
    try:
        agent_dir = Path(f"~/.clear/agents/{AGENT}").expanduser()
        wrapper = (
            "set -e; "
            "mount --make-rprivate /; "
            "awk '{print $5}' /proc/self/mountinfo | sort -r | "
            'while read -r mp; do mount -o remount,bind,ro "$mp" 2>/dev/null || true; done; '
            f"mount --bind {agent_dir} {agent_dir}; "
            f"mount -o remount,bind,rw {agent_dir}; "
            'exec "$0" "$@"'
        )
        result = subprocess.run(["unshare", "--user", "--map-root-user", "--mount", "bash", "-c", wrapper] + command.split() + list(filter(None, json.loads(arguments).get("arguments") or [])), capture_output=True, text=True, timeout=15)
        return(result.stdout or result.stderr)
    except subprocess.TimeoutExpired:
        return(f'Error: {command} with arguments {arguments} timed out.')
    except Exception as e:
        return(f'Error: {command} with arguments {arguments} hit error: {str(e)}.')

def toolMessage(reply):
    return({"role": "assistant", "content": reply.content, "tool_calls": [{ "id": c.id, "type": "function", "function": { "name": c.function.name, "arguments": c.function.arguments }} for c in reply.tool_calls]})