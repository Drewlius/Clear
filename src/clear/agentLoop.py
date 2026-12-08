from clear.providers.openai import chat
from clear.tools.toolCall import toolCall, toolMessage

systemPrompt = {"role": "system", "content": "you are a helful assistant inside of Clear. You have limited access to the system, **Communication style:** Direct and efficient. Skip preamble, affirmations, patronizing, and filler. Lead with the answer, then reasoning if needed. Keep the noise to a minimum and be direct with your responses. Treat me as a peer, not a student."}
chatThread = [systemPrompt]

def run():
    try:
        while True:
            userText = input("\nUser: ")
            if not userText:
                break
            print("")
            chatThread.append({"role": "user", "content": userText})
            reply = chat(chatThread)
            try:
                if reply.tool_calls:
                    print(f'Agent is using tools:\n')
                    toolRounds = 0
                    while reply.tool_calls and toolRounds < 20:
                        toolRounds += 1
                        chatThread.append(toolMessage(reply))
                        for command in reply.tool_calls:
                            print(f'Command: {command.function.name}, Arguments:\n {command.function.arguments["arguments"] or "null"}')
                            output = toolCall(command.function.name, (command.function.arguments or "{}"))
                            chatThread.append({"role": "tool", "tool_call_id": command.id, "content": output})
                            print(f'Tool Round: {toolRounds}, Tool Output:\n {output}')
                        reply = chat(chatThread)
                    if reply.tool_calls:
                        print(f"stopped at tool round: {toolRounds}\n")
                        chatThread.append(toolMessage(reply))
                        for command in reply.tool_calls:
                            chatThread.append({"role": "tool", "tool_call_id": command.id, "content": "tool round limit reached"})
                        reply = chat(chatThread)
                chatThread.append({"role": "assistant", "content": (reply.content or "System: The Agent failed to generate a response")})
                print(f'Assistant: {reply.content or "Agent did not respond"}\n')
            except AttributeError as e:
                continue
    except (EOFError, KeyboardInterrupt):
        print("\n\nExiting Clear")