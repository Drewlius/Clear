# <div align=center>Clear</div>
![Clear Hero Banner](clear-repo-card.png)

[![wakatime](https://wakatime.com/badge/github/Drewlius/Clear.svg)](https://wakatime.com/badge/github/Drewlius/Clear)
 
**<div align=center>A minimal agent harness. 3 hots and a cot. No more no less</div>**

- A work in progress

## System Dependencies

```text
uv
python
bubblewrap AKA bwrap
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
src/clear/
  install.sh           automated install script, checks for dependencies, then starts clear.
  __main__.py          entry point: checks for config.ini writes if missing, start the loop
  agentloop.py         chat loop + tool-call rounds
  config.py            read/write config.ini
  providers/openai.py  the one provider adapter for now more to come
  tools/schema.py      available tools for the agent
  tools/toolCall.py    runs tool calls, returns the result
```

## License

AGPL-3.0
