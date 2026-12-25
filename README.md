# <div align=center>Clear</div>
![Clear Hero Banner](clear-repo-card.png)

[![wakatime](https://wakatime.com/badge/github/Drewlius/Clear.svg)](https://wakatime.com/badge/github/Drewlius/Clear)
 
**<div align=center>A minimal agent harness. 3 hots, a cot, and manual labor. No more no less</div>**
<div align=center>CLEAR is not trying to make agents trustworthy. CLEAR is making trust unnecessary</div>

- A work in progress

## System Dependencies

```text
uv
python
```

## Setup

### Automatic

```sh
git clone https://github.com/Drewlius/Clear
cd clear
./install.sh
```

### Manual

```sh
git clone https://github.com/Drewlius/Clear
mkdir -p "$HOME/.config/clear" "$HOME/.local/share/clear/logs" "$HOME/.cache/clear"
cd clear
uv sync
uv run python -m clear   # first run asks for model/provider/baseURL/apiKey, writes config.ini, then starts
```

- Any OpenAI-compatible API endpoint works, for now. more to come. `baseURL` must begin with `http(s)://` and end with `/v1`.

## Layout

```
src/
 install.sh            |automated install script.
 clear/
  __main__.py          |entry point: checks for config.ini writes if missing, start the loop.
 utils/
  getmodels.py
  agentloop.py         |chat loop + tool-call rounds
  config.py            |read/write config.
  providers/
   openai.py           |openai compatible adapter v1/chatcompletions.
 tools/
   schema.py           |available tools for the agent.
   toolCall.py         |runs tool calls, returns the result.
 agents/
   createagent.py      |creates new agents for the orchestrator.
```

## License

AGPL-3.0
