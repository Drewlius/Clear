import openai
from ..config import read_config
from ..tools.schema import tooling

def chat(messages):
    config_data = read_config()
    client = openai.OpenAI(
        api_key = config_data['apiKey'],
        base_url = config_data['baseURL']
        )
    completion = client.chat.completions.create(
        messages = messages,
        model = config_data['model'],
        tools = tooling() 
    )

    return completion.choices[0].message