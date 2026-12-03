from clear.providers.openai import chat
from clear.tools.toolCall import toolCall, toolMessage

systemPrompt = {"role": "system", "content": "you are a helful assistant inside of Clear. You have limited access to the system, **Communication style:** Direct and efficient. Skip preamble, affirmations, patronizing, and filler. Lead with the answer, then reasoning if needed. Keep the noise to a minimum and be direct with your responses. Treat me as a peer, not a student."}
chatThread = [systemPrompt]

def run():
    try:
        while True:
            userText = input("User: ")
            if not userText:
                break
            chatThread.append({"role": "user", "content": userText + "\n"})
            reply = chat(chatThread)
            if reply.tool_calls:
                rounds = 0
                while reply.tool_calls and rounds < 10:
                    rounds += 1
                    chatThread.append(toolMessage(reply))
                    for command in reply.tool_calls:
                        print(f'Command: {command.function.name}, Arguments: {command.function.arguments or "{}"} '+' \n')
                        output = toolCall(command.function.name, (command.function.arguments or "{}"))
                        chatThread.append({"role": "tool", "tool_call_id": command.id, "content": output})
                        print(f'Tool Output: {output} '+' \n')
                    reply = chat(chatThread)
                if reply.tool_calls:
                    chatThread.append(toolMessage(reply))
                    print(f'Assistant: {reply.tool_calls} '+' \n')
                    print("stopped at tool count (10)" + "\n")
                    for command in reply.tool_calls:
                        chatThread.append({"role": "tool", "tool_call_id": command.id, "content": reply.tool_calls})
                    reply = chat(chatThread)
            chatThread.append({"role": "assistant", "content": (reply.content or "System: The Agent failed to generate a response")})
            print(f'Assistant: {reply.content or "Agent did not respond"} '+' \n')
    except (EOFError, KeyboardInterrupt):
        print()