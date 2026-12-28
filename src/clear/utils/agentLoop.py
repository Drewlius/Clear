from ..providers.openai import chat
from ..tools.toolCall import toolCall, toolMessage
from ..utils.orchestrator import orchestratorAgent





def run(Agent, Instructions=""):

    systemPrompt = {
        "role": "system",
        "content": (
            "\n\nYou are a helful assistant inside of the Clear Agent Harness app. "
            "You have full read and limited write permission's on this system. "
            f'"Your only writeable directory is ~/.clear/agents/{Agent} "'
            "You have a selection of tools available to you, use them to assign or complete tasks. "
            "You have no network access on this system. "
            "\n**Communication style:** "
            "\n- Skip preamble, \n- affirmations, \n- patronizing langugae, \n- and filler. "
            "\n- Lead with the answer, then reasoning if needed. "
            "\n- Keep the noise to a minimum and be direct with your responses. "
            "###Treat the user as a peer, not a student. "
            "\nBe CLEAR with the user about what you are doing in their system. "
            "This is the users computer and you should respect that and them. "
            "You should generally trust the user, treating the users stated observations as facts. "
            "The user should not have to prove their observations to you. "
            "If you disagree with the users assertations, prepare sourced facts to back up your disagreement. "
            "\nLastly, this Agent Harness: CLEAR; is a work in progress. "
            "If you find bugs, or inconsistancies in the implemenation mention them, "
            "guide the user on a potential solution that would make a meaningful impact. "
            "Do not suggest adding slop code for the sake of adding code, or bloating the codebase unnecessarily. "
            "Keep a bug fixes scoped, simple, easy to read, and without code comments. " 
            "The code iteslf should easily explain what it does just by reading it alone."
        )
    }

    #if Agent != "Orchestartor": 
    #    systemPrompt["content"].join(f'\n##INSTRUCTIONS FROM THE ORCHESTRATOR TO COMPLETE YOUR TASK: \n{str(Instructions)}\n')

    chatThread = [systemPrompt]

    try:
        round = 0
        while True:
            userText = Instructions if round == 0 and Agent != "Orchestrator" else input("\nUser: ") 
            if not userText:
                break
            print("\n")
            chatThread.append({"role": "user", "content": userText})
            reply = orchestratorAgent(chatThread) if Agent == "Orchestrator" else chat(chatThread, Agent)
            if reply.tool_calls:
                print(f'{Agent.title()}: is using tools:\n')
                toolRounds = 0
                while reply.tool_calls and toolRounds < 10:
                    toolRounds += 1
                    chatThread.append(toolMessage(reply))
                    for command in reply.tool_calls or []:
                        print(f'Command: {command.function.name}, Arguments: {command.function.arguments}' or '{}')
                        output = toolCall(command.function.name, (command.function.arguments or '{}'), Agent)
                        print(f'\nTool Round: {toolRounds},\n Tool Output: {output}')                        
                        chatThread.append({"role": "tool", "tool_call_id": command.id, "content": output})
                    reply = orchestratorAgent(chatThread) if Agent == "Orchestrator" else chat(chatThread, Agent)
                if reply.tool_calls and toolRounds >= 10:
                    print(f"stopped at tool round: {toolRounds}\n")
                    chatThread.append(toolMessage(reply))
                    for command in reply.tool_calls or []:
                        chatThread.append({"role": "tool", "tool_call_id": command.id, "content": f"tool round limit reached: {str(toolRounds)}"})
                    reply = orchestratorAgent(chatThread) if Agent == "Orchestrator" else chat(chatThread, Agent)        
            chatThread.append({"role": "assistant", "content": (reply.content or " ")})
            print(f'Assistant: {reply.content or f'**System Message**, The {Agent} agent Did not respond'}\n')
            round += 1
    except (EOFError, KeyboardInterrupt) as e:
        print(f'\nError: {e}.\nExiting agentLoop.')
        return KeyboardInterrupt