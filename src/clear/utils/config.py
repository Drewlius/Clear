import configparser
from pathlib import Path

config = configparser.ConfigParser()
config_dir = Path("~/.config/clear/config.ini").expanduser()

def createConfig(section='Agent.Orchestrator'):
    try:
        f = open(config_dir, "x")
    except FileExistsError:
        print(f'Configuration file exists at {config_dir}')
        return
    config[section] = {
        "provider": input("Provider: "),
        "model" : input("Model: "),
        "baseURL": input("baseURL (with http://baseURL/v1): "),
        "apiKey": input("apiKey: ")
    }
    config.write(open(config_dir, 'w'))
    return(print('Config Written Successfully'))

def setConfig(section="Agent.Orchestrator", option='apiKey', value='null'):
    config.read(config_dir)
    config.set(section, option, value)
    config.write(open(config_dir, 'w'))
    return(print(f'{section} updated {option} with {value}'))
        
def readConfig(section, option):
    config.read(config_dir)
    return config.get(section, option)


if __name__ == "__main__":
    createConfig()
    