import openai

from configparser import NoSectionError

from ..tools.schema import tooling, tools
from ..utils.config import setConfig, getValue
from ..utils.getmodels import getModels

def chat(messages, Agent):

    while True:
        try:
            client = openai.OpenAI(
                api_key = getValue(f'Agent.{Agent}', 'apikey'),
                base_url = getValue(f'Agent.{Agent}', 'baseurl')
            )
            
            completion = client.chat.completions.create(
                model = getValue(f'Agent.{Agent}', 'model'),
                messages = messages,
                tools = tooling(tools),
                timeout = 60
            )
            return(completion.choices[0].message)
        except openai.BadRequestError as e:
            print(f'Bad Request Error: {e}\n')
            print(f'Do you need to update the {Agent} baseurl, apikey, model, or all?')
            print("for all enter: bam\n")
            answer = input(f'(b)aseurl, (a)pikey, (m)odel; /b/a/m/: ')
            if "b" in answer:
                setConfig(f"Agent.{Agent}", "baseurl", (input("\nbaseurl: ")))
            if "a" in answer:
                setConfig(f"Agent.{Agent}", "apikey", (input("\napikey: ")))
            if "m" in answer:
                print(f'Choose a different model from the available models:\n {str([{modelID['model'] for modelID in getModels(getValue(f'Agent.{Agent}', 'baseurl'))}])}')
                setConfig(f"Agent.{Agent}", "model", (input("\nmodel: ")))
        except NoSectionError as e2:
            print(f'Error:{e2}.\nNo Config for {Agent}.')
            from ..agents.createagent import createAgent
            createAgent(Agent)
        except openai.AuthenticationError as e3:
            print(f'Error: {e3}, Check api key is exactly as ecpected by the serving platform. Unsloth mus either be explicitly not sent at all or set to `not-needed` exactly')
            setConfig(f"Agent.{Agent}", "apikey", input("\napikey: "))