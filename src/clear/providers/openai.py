import openai

from clear.tools.schema import tooling, tools

from ..utils.config import readConfig, setConfig
from ..utils.getmodels import getModels

def chat(messages):
    client = openai.OpenAI(
        api_key = readConfig('Agent.Orchestrator', 'apiKey'),
        base_url = readConfig('Agent.Orchestrator', 'baseURL')
        )
    while True:
        try:
            completion = client.chat.completions.create(
                messages = messages,
                model = readConfig('Agent.Orchestrator', 'model'),
                tools = tooling(tools),
                timeout = 60
            )
            return completion.choices[0].message
        
        except openai.BadRequestError as e:
            print(f'Bad Request Error: {e}\n')
            print(f'Choose a different model from the available models:\n {[{modelID['model'] for modelID in getModels(readConfig('Agent.Orchestrator', 'baseURL'))}]}')
            setConfig("Agent.Orchestrator", "model", (input("\nModel: ")))
        