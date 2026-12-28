import requests

def getModels(baseURL):
    results = requests.get(f'{baseURL}/models')
    if results.status_code != 200:
        print(results.status_code)
        return(f'\nAPI endpoint returned status code: {results.status_code} check auth or malformed baseURL')
    model_data = []
    for item in results.json()["data"]:
       models = {"model": item["id"], "capabilities": item["architecture"]["input_modalities"], "context": item.get("context_length", 65,536)}
       model_data.append(models)
    return model_data






if __name__ == "__main__":
    from .config import readConfig
    print(getModels(readConfig("Agent.Orchstrator", "baseURL")))