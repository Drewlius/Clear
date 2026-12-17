import uuid
import warnings, logging, os

from clear.tools.schema import tooling

from transformers import AutoModelForCausalLM, AutoTokenizer

logging.getLogger("transformers").setLevel(logging.ERROR)   
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["TRITON_DEFAULT_FP_FUSION"] = "1"
warnings.filterwarnings("ignore", module="transformers")
warnings.filterwarnings("ignore", module="triton")

model_id = "/home/slippy/Projects/Clear/orchestrator-sft-v2/final"

tokenizer = AutoTokenizer.from_pretrained(
    model_id,
    trust_remote_code=True
)

model = AutoModelForCausalLM.from_pretrained(
    model_id,
    torch_dtype="auto",
    device_map="auto",
    trust_remote_code=True
)

def orchestratorAgent(chatThread):

    text = str(tokenizer.apply_chat_template(
        chatThread,
        add_generation_prompt=True,
        enable_thinking=True,
        preserve_thinking=True,
        tools=tooling(),
        tool_call_format="xml",
    ))

    if isinstance(text, list):
        text = "".join(text)
    
    inputs = tokenizer(
        text, 
        return_tensors="pt"
    ).to(model.device)

    output_ids = model.generate(
        inputs["input_ids"],
        attention_mask=inputs["attention_mask"],
        max_new_tokens=65536,
        temperature=1.0,
        top_p=0.95,
        top_k=20
    )

    response = tokenizer.decode(
        output_ids[0][inputs["input_ids"].shape[-1]:],
        skip_special_tokens=True
    )

    thinking_index = response.rfind("</think>")
    find_message = response[thinking_index:].removeprefix("</think>")
    function_index = response.find("<function=")
    parameter_index = response.find("<parameter=arguments>")
    parameter_end_index = response.rfind("</parameter>")
    find_function_name = response[function_index:].partition(">")
    find_function_arguments = response[parameter_index:parameter_end_index:]
    function_arguments = find_function_arguments.removeprefix("<parameter=arguments>\n")
    function_name = find_function_name[0].removeprefix("<function=")

    if "<tool_call>" in response:
        role = "assistant"
        msgs = None
        tool_calls = [ToolCall(uuid.uuid4().hex[:24], function_name, {"arguments": function_arguments})]
    else:
        role = "assistant"
        msgs = find_message
        tool_calls = None

    return Message(role=role, content=msgs, tool_calls=tool_calls)


class Message:
    def __init__(self, role, content, tool_calls):
        self.role = role
        self.content = content
        self.tool_calls = tool_calls

class Function:
    def __init__(self, name, arguments):
        self.name = name
        self.arguments = arguments

class ToolCall:
    def __init__(self, id, name, arguments):
        self.id = id
        self.type = "function"
        self.function = Function(name, arguments)
        id = uuid.uuid4().hex[:24]


if __name__ == "__main__":
    response = orchestratorAgent([{"role": "user", "content": "use one of your conifgured tools, any of them i do not care,"}])
    print(str(response))