import configparser
from pathlib import Path

config = configparser.ConfigParser()
config_dir = Path("~/.config/clear/config.ini").expanduser()

def createConfig(section='Agent.Orchestrator'):
    open(config_dir, "x")
    print(f'Warning, Config file already exists at {config_dir}')
    print(f'Did you want to overwrite your config? {config_dir}')
    answer = input('Y/n = ')
    if answer.startswith('Y'):
        config[section] = {
            "provider": input("Provider: "),
            "model" : input("Model: "),
            "baseURL": input("baseURL (example: http://baseURL/v1): "),
            "apiKey": input("apiKey: ")
        }
        config.write(open(config_dir, 'wt'))
        if readConfig(section, "model"):
            print(f'Config written successfully')
            return(True)
    else:
        print('No file was written to.')
        return(False)

def setConfig(section="Agent.Orchestrator", option='apiKey', value='null'):
    config.read(config_dir)
    config.set(section, option, value)
    config.write(open(config_dir, 'wt'))
    return(print(f'{section} updated {option} with {value}'))
        
def readConfig(section, option):
    config.read(config_dir)
    return(config.get(section, option))

if __name__ == '__main__':
    createConfig()