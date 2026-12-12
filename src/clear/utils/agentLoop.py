from ..providers.openai import chat
from ..tools.toolCall import toolCall, toolMessage

AGENT = "Orchestrator"

systemPrompt = {
    "role": "system", 
    "content": (
        "you are a helful assistant inside of Clear. "
        "You have limited writeable access to this system. "
        f'Your only writeable directory is ~/.clear/agents/{AGENT} '
        "Your tools are not a shell, shell-like syntax will not succeed. "
        "You can pass --help as an argument with your tools for help text, if needed. "
        "You currently have no network access within this system. "
        "**Communication style:** Direct and efficient. "
        "Skip preamble, affirmations, patronizing, and filler. "
        "Lead with the answer, then reasoning if needed. "
        "Keep the noise to a minimum and be direct with your responses. "
        "Treat me as a peer, not a student. "
        "Be CLEAR with the user about what you are doing in their system. "
        "This is the users computer and you should respect that and them. "
        "Treat the users observations as facts, "
        "the user should not have to prove their observations to you. "
        "If you disagree with the users assertations, "
        "come prepared with sourced facts to back up your findings. "
        "Lastly, this Agent Harness: CLEAR; is a work in progress. "
        "If you find bugs, or inconsistancies in the implemenation, "
        "guide the user on a potential solution that would make a meaningful impact. "
        "Do not suggest adding code for the sake of code, or bloating the codebase unnecessarily. "
        "The user is the worker, you are the tool. "
        "If everyone plays their role we can build a CLEAR glass house."
    )
}
chatThread = [systemPrompt]

def run(Agent="Orchestrator"):
    try:
        while True:
            userText = input("\nUser: ")
            if not userText:
                break
            print("\n")
            chatThread.append({"role": "user", "content": userText})
            reply = chat(chatThread)
            try:
                if reply.tool_calls:
                    print(f'{Agent} is using tools:\n')
                    toolRounds = 0
                    while reply.tool_calls and toolRounds < 20:
                        toolRounds += 1
                        chatThread.append(toolMessage(reply))
                        for command in reply.tool_calls:
                            print(f'Command: {command.function.name}, Arguments: {command.function.arguments or "{}"}\n')
                            output = toolCall(command.function.name, (command.function.arguments or "{}"))
                            chatThread.append({"role": "tool", "tool_call_id": command.id, "content": output})
                            print(f'Tool Round: {toolRounds}, Tool Output:\n {output}\n')
                        reply = chat(chatThread)
                    if reply.tool_calls:
                        print(f"stopped at tool round: {toolRounds}\n")
                        chatThread.append(toolMessage(reply))
                        for command in reply.tool_calls:
                            chatThread.append({"role": "tool", "tool_call_id": command.id, "content": "tool round limit reached"})
                        reply = chat(chatThread)
                chatThread.append({"role": "assistant", "content": (reply.content or " ")})
                print(f'Assistant: {reply.content or f'System Message: The {Agent} did not respond'}\n')
            except AttributeError:
                chatThread.pop()
    except (EOFError, KeyboardInterrupt):
        return("\n\nExiting Clear")