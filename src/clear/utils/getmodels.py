import requests

def getModels(baseURL):
    results = requests.get(f'{baseURL}/models')
    if results.status_code != 200:
        return(f'API endpoint returned status code: {results.status_code} check auth or malformed baseURL')
    model_cards = []
    for item in results.json()["data"]:
       models = {"model": item["id"], "capabilities": item["architecture"]["input_modalities"], "context": item.get("context_length", 0)}
       model_cards.append(models)
    return model_cards




        
    
if __name__ == "__main__":
    from .config import readConfig
    print(getModels(readConfig("Agent.Orchstrator", "baseURL")))