import configparser
from pathlib import Path

from ..tools.schema import tooling
from ..utils.config import writeConfig

config = configparser.ConfigParser()

config_dir = Path("~/.config/clear/config.ini").expanduser()


def createAgent(Agent):
    config.read(config_dir)
    try:
        config[f'Agent.{Agent}'] = {
            "provider": input("Provider = "),
            "model": input("Model: "),
            "baseURL": input("baseURL (ex. http://baseURL:8080/v1): "),
            "apiKey": input("apiKey: "),
            #"tools": input(f"Choose which tools of {[tool["function"]["name"] for tool in tooling()]}. To make avaialble to {Agent} or all:"),
            #"permission": input("Read or Write?: ")
            #"plugins": input(f"Choose which Plugins of {configuredPlugins["name"] to make available to {agentName}"})
            #"mcp": input(f"Choose which MCPs of {configuredMCP["name"] to make available to {agentName}"})
        }
        config.write(open(config_dir, 'w'))
        print(f'Agent.{Agent} Has been added to your {config_dir}')
        agent_dir = Path(f'~/.clear/agents/{Agent}').expanduser()
        Path.mkdir(agent_dir, exist_ok=True)
        return True
    except configparser.DuplicateSectionError as e:
        print(f'Error: {e}\nPlease Try Again.\n')
        config_object = configparser.ConfigParser(strict=False)
        writeConfig(config_object)
        
        createAgent(Agent)