import openai

from configparser import NoSectionError

from ..tools.schema import tooling, tools
from ..utils.config import setConfig, getValue
from ..utils.getmodels import getModels

def chat(messages, Agent):

    while True:
        try:
            client = openai.OpenAI(
                api_key = getValue(f'Agent.{Agent}', 'apiKey'),
                base_url = getValue(f'Agent.{Agent}', 'baseURL')
            )
            
            completion = client.chat.completions.create(
                messages = messages,
                model = getValue(f'Agent.{Agent}', 'model'),
                tools = tooling(tools),
                timeout = 60
            )
            return completion.choices[0].message
            
        except (openai.BadRequestError, openai.OpenAIError) as e:
            print(f'Bad Request Error: {e}\n')
            print(f'Do you need to update the {Agent} baseURL, apiKey, model, or all?')
            print("for every option enter: bam\n")
            answer = input(f'(b)aseURL, (a)piKey, (m)odel; /b/a/m/: ')
            if "b" in answer:
                setConfig(f"Agent.{Agent}", "baseURL", (input("\nbaseURL: ")))
            if "a" in answer:
                setConfig(f"Agent.{Agent}", "apiKey", (input("\napiKey: ")))
            if "m" in answer:
                print(f'Choose a different model from the available models:\n {str([{modelID['model'] for modelID in getModels(getValue('Agent.Orchestrator', 'baseURL'))}])}')
                setConfig(f"Agent.{Agent}", "model", (input("\nModel: ")))

        except NoSectionError as e:
            print(f'Error:{e}.\nNo Config for {Agent}.')
            from ..agents.createagent import createAgent
            createAgent(Agent)
            