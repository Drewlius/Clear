import configparser

config = configparser.ConfigParser()

def createConfig():
    config['Agent.Orchestrator'] = {
        "provider": input("Provider: "),
        "model" : input("Model: "),
        "baseURL": input("baseURL (with http://baseUrl/v1): "),
        "apiKey": input("apiKey: ")
    }

    with open('config.ini', 'w') as configfile:
        config.write(configfile)

def readConfig():
    config.read('config.ini')
    model = config.get('Agent.Orchestrator', 'model')
    provider = config.get('Agent.Orchestrator', 'provider')
    baseURL = config.get('Agent.Orchestrator', 'baseURL')
    apiKey = config.get('Agent.Orchestrator', 'apiKey')

    configValues = {
        'model': model,
        'provider': provider, 
        'baseURL': baseURL,
        'apiKey': apiKey
    }

    return configValues

if __name__ == "__main__":
    createConfig()
    