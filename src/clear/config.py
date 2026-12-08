import configparser

config = configparser.ConfigParser()

def createConfig():
    config['Agent.Orchestrator'] = {
        "provider": input("Provider: "),
        "model" : input("Model: "),
        "baseURL": input("baseURL (with http://baseUrl/v1): "),
        "apiKey": input("apiKey: ")
    }

    with open('config.ini', 'x') as configfile:
        config.write(configfile)

def setConfig(agent, key, value):
    config.read('config.ini')
    config.set(f'Agent.{agent}', str(key), str(value))
    config.write(open('config.ini', 'w'))
        
def readConfig(section, option):
    config.read('config.ini')
    return config.get(section, option)


if __name__ == "__main__":
    createConfig()
    