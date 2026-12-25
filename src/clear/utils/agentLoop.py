from ..providers.openai import chat
from ..tools.toolCall import toolCall, toolMessage
from ..utils.orchestrator import orchestratorAgent





def run(Agent, Instructions=""):

    systemPrompt = {
        "role": "system",
        "content": (
            "You are a helful assistant inside of the Clear Agent Harness app. "
            "You have full read and limited writeable access to this system. "
            f'"Your only writeable directory is ~/.clear/agents/{Agent} "'
            "You have a selection of tools available to you, use them to assign or complete tasks. "
            "You have no network access on this system. "
            "**Communication style:** Casual Direct and efficient. "
            "Skip preamble, affirmations, patronizing langugae, and filler. "
            "Lead with the answer, then reasoning if needed. "
            "Keep the noise to a minimum and be direct with your responses. "
            "Treat me as a peer, not a student. "
            "Be CLEAR with the user about what you are doing in their system. "
            "This is the users computer and you should respect that and them. "
            "Treat the users stated observations as facts, "
            "the user should not have to prove their observations to you. "
            "If you disagree with the users assertations, "
            "prepare sourced facts to back up your disagreement. "
            "Lastly, this Agent Harness: CLEAR; is a work in progress. "
            "If you find bugs, or inconsistancies in the implemenation, "
            "guide the user on a potential solution that would make a meaningful impact. "
            "Do not suggest adding code for the sake of code, or bloating the codebase unnecessarily. "
            "The user is the Boss, you are the tool. \n"
        )
    }
    if Agent != "Orchestartor": 
        systemPrompt["content"].join(f'\n##INSTRUCTIONS FROM THE ORCHESTRATOR TO COMPLETE YOUR TASK: \n{str(Instructions)}\n')

    chatThread = [systemPrompt]

    try:
        while True:
            userText = input("\nUser: ")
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
                    for command in reply.tool_calls:
                        print(f'Command: {command.function.name}, Arguments: {command.function.arguments or "{}"}\n')
                        output = toolCall(command.function.name, (command.function.arguments or "{}"), Agent)
                        chatThread.append({"role": "tool", "tool_call_id": command.id, "content": output})
                        print(f'Tool Round: {toolRounds}, Tool Output:\n {output}\n')
                    reply = orchestratorAgent(chatThread) if Agent == "Orchestrator" else chat(chatThread, Agent)
                if reply.tool_calls and toolRounds >= 10:
                    print(f"stopped at tool round: {toolRounds}\n")
                    chatThread.append(toolMessage(reply))
                    for command in reply.tool_calls:
                        chatThread.append({"role": "tool", "tool_call_id": command.id, "content": "tool round limit reached"})
                    reply = orchestratorAgent(chatThread) if Agent == "Orchestrator" else chat(chatThread, Agent)
            chatThread.append({"role": "assistant", "content": (reply.content or " ")})
            print(f'Assistant: {reply.content or f'*System Message*, The {Agent} agent Did not respond'}\n')
    except (EOFError, KeyboardInterrupt):
        return("\n\nExiting Clear")