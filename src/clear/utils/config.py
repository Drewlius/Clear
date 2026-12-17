import configparser
from pathlib import Path

from clear.agents.createAgent import createAgent

config = configparser.ConfigParser()
config_dir = Path("~/.config/clear/config.ini").expanduser()


def createConfig(section='Agent.Orchestrator'):
    open(config_dir, "x")
    print(f'Warning, Config file already exists at {config_dir}')
    print(f'Did you want to: (C)ancel and do nothing?, (L)earn about the config options? (E)rase your config and start over? (A)dd a new agent, or (R)eset the CLEAR app??')
    answer = input('Type your answer C/L/E/A/R = ')
    if answer.startswith('C'):
        return True
    if answer.startswith('L'):
        print('Work in progress')
        return True
    if answer.startswith('E'):
        config[section] = {
            "provider": input("Provider: "),
            "model" : input("Model: "),
            "baseURL": input("baseURL (example: http://baseURL/v1): "),
            "apiKey": input("apiKey: ")
        }
        config.write(open(config_dir, 'wt'))
        try: 
            readConfig(section, "model")
            print(f'Config written successfully')
            return(True)
        except Exception as e:
            print(e)
            print('something went wrong please try again')
            createConfig(section)
    if answer.startswith('A'):
        Agent = input("Agents Name? =")
        try:
            createAgent(Agent)
            return(True)
        except Exception as e:
            print(e)
            print('Something Went Wrong please try again')
            createConfig(section)
    if answer.startswith('R'):
        print('Work in progress')
        return(False)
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