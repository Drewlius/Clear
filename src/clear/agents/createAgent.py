import configparser

from clear.tools.schema import tooling

def createAgent():
    config = configparser.ConfigParser()
    config.read('config.ini')
    agentName = input("Agent's Name: ")
    config[f'Agent.{agentName}'] = {
        "model": input("Model: "),
        "baseURL": input("baseURL (ex. http://baseUrl/v1): "),
        "apiKey": input("apiKey: "),
        "tools": input(f"Choose which tools of {tooling()["function"]["name"]}. To make avaialble to {agentName}:"),
        "permission": input("Read or Write?: ")}
        #"plugins": input(f"Choose which Plugins of {configuredPlugins["name"] to make available to {agentName}"})
        #"mcp": input(f"Choose which MCPs of {configuredMCP["name"] to make available to {agentName}"})

    with open('config.ini', 'w') as configfile:
        config.write(configfile)

    return(print(f'Agent-{agentName} Written Successfully'))