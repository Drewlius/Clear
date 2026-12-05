import openai

from ..config import readConfig
from ..tools.schema import tooling

def chat(messages):
    config_data = readConfig()
    client = openai.OpenAI(
        api_key = config_data['apiKey'],
        base_url = config_data['baseURL']
        )
    try:
        completion = client.chat.completions.create(
            messages = messages,
            model = config_data['model'],
            tools = tooling()
        )
    except openai.BadRequestError as e:
        print(f'Bad Request Error: {e}')

    return completion.choices[0].message