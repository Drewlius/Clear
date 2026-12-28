import configparser

from pathlib import Path


config = configparser.ConfigParser()
config_dir = Path("~/.config/clear/config.ini").expanduser()


def createConfig(section):
    open(config_dir, "x")
    print(f'Did you want to: (C)ancel and do nothing?, (L)earn about the config options? (E)rase your config and start over? (A)dd a new agent?, or (R)eset the CLEAR app?')
    answer = input('Type your answer C/L/E/A/R: ').upper()
    if answer.startswith('C'):
        pass
    if answer.startswith('L'):
        print('Work in progress')
        pass
    if answer.startswith('E'):
        config[section] = {
            "provider": input("Provider: "),
            "model" : input("Model: "),
            "baseURL": input("baseURL (example: http://baseURL/v1): "),
            "apiKey": input("apiKey: ")
        }
        writeConfig(config)
        try: 
            if getValue(section, "model"):
                print(f'Config written successfully\n')
                return(True)
            else:
                print(f'Config Not Written properly')
                return(False)
        except Exception as e:
            print(e)
            print('something went wrong please try again\n')
            createConfig(section)
    if answer.startswith('A'):
        Agent = input("Agents Name?:  ")
        from clear.agents.createagent import createAgent
        try:
            createAgent(Agent)
            if getValue(Agent, "model"):
                print(f'{Agent} Successfully Configured and Verified')
                return(True)
            else:
                print(f'{Agent} was not confiugred successfully.')
                return(False)
        except Exception as e:
            print(e)
            print('Something Went Wrong please try again')
            createAgent(Agent)
    if answer.startswith('R'):
        print('Work in progress')
        pass
    else:
        print('No file was written to.')
        pass

def readConfig():
    try:
        config.read(config_dir)
        return config
    except configparser.DuplicateSectionError as e:
        print(f'Error: {e}.\n Config had duplicated sections, the oldest entry was preserved.')
        folded_config = configparser.ConfigParser(strict=False)
        folded_config.read(config_dir)
        writeConfig(folded_config)
        return folded_config
        
def setConfig(section, option, value):
    config = readConfig()
    try:
        if not getSection(section):
            addSection(section)
        config.set(section, option, value)
        writeConfig(config)
        if getValue(section, option):
            print(f'{section} updated {option} with {value}')
            return(True)
    except Exception as e:
        print(f'Error: {e}.\nConfig Not Updated')
        return(False)
        
def getValue(section, option):
    config = readConfig()
    try:
        return(config.get(section, option))
    except Exception as e:
        print(f'Error: {e}.\nFailed to get {option}'"'s"' Value from Config section: {section}')
        return(False)

def getSection(section):
    config = readConfig()
    return(config.has_section(section))

def addSection(section):
    config = readConfig()
    try:
        config.add_section(section)
        writeConfig(config)
        print(f'Section {section} added to config')
        return(True)
    except configparser.DuplicateSectionError() as e:
        print(f'Error: {e}\nSection {section} already exists')
        return(False)

def writeConfig(config_object):
    return(config_object.write(open(config_dir, 'w')))

def removeSection(section):
    config = readConfig()
    try:
        config.remove_section(section)
        writeConfig(config)
        print(f'{section} Was Removed Successfully')
        return(True)
    except Exception as e:
        print(f'Eroor: {e}.\nConfig Section {section} was not removed.')
        return(False)

if __name__ == '__main__':
    createConfig()