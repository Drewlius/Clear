tools = [
    {
        "type": "function",
        "function": {
            "name": "echo",
            "description": "print some text",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "the text to echo."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "cat",
            "description": "Read the contents of a file with it's absolute path",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "the file path to read"}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "pwd",
            "description": "check your current working directory",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": { "type": "string", "enum": ["-P", "-L"]}, "description": "`-P` physical, `-L` logical"}
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ls",
            "description": "list directory contents",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string",}, "description": "optional flags as argv elements and an optional path."}
                }                
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "mkdir",
            "description": "create a new directory, safely",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string",}, "description": "the new directory path to create"}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "touch",
            "description": "create a new file of 0 bytes.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "the path to the new file to create"}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "env",
            "description": "print the environment variables",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "takes no arguments"}
                },
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "grep",
            "description": "find patterns in files ONLY, using regex'es",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "flags as argv, search pattern (regex), and /path/to/file1, /path/to/file2, ..."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "strings",
            "description": (
                "find printable strings in an object file or binary. "
                "arguments: optionally --bytes=<NUMBER> (e.g. --bytes=8), "
                "Substitute a real number for <NUMBER>, "
                "optionally --radix=d or --radix=x, and the target file path."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "flags as complete argv elements plus the file path"}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "tldr",
            "description": "Detailed help text for a function.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "the tool to get help text on and if it's documented a flag."}
                },
                "required": ["arguments"]
            }
        }
    }
]

agent_as_tools = [
    {
        "type": "function",
        "function": {
            "name": "coder",
            "description": "Write, edit, or review code. Use when the user asks to create, modify, debug, or explain code.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "The coding task description and any file paths or language context."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "image_maker",
            "description": "Generate or edit an image. Use when the user asks to create, modify, or describe a visual.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "Image description or edit instructions."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "audio_maker",
            "description": "Generate audio, music, or speech. Use when the user asks to create sound, a voiceover, or a song.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "Audio description, lyrics, or instructions."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "researcher",
            "description": "Look up information, summarize sources, or answer factual questions. Use when the user needs research or a fact-checked answer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "The question or research topic."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "writer",
            "description": "Write or edit prose: articles, emails, stories, documentation. Use when the user asks for written content.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "What to write, tone, and any constraints."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "planner",
            "description": "Break a complex task into steps, create a project plan, or prioritize work. Use when the user asks for a plan or roadmap.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "The goal or project to plan."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "reviewer",
            "description": "Critique, fact-check, or give feedback on existing work. Use when the user asks to review, grade, or improve something.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "The content to review and what to focus on."}
                },
                "required": ["arguments"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "translator",
            "description": "Translate text between languages. Use when the user asks to translate or localize content.",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "items": {"type": "string"}, "description": "Source language, target language, and the text."}
                },
                "required": ["arguments"]
            }
        }
    }
]

def tooling(schema):
    try:
        set_tools = schema
        return(set_tools)
    except SyntaxError as e:
        print(f'Tool Error: {e}, check configured tools.')
        return([{"type": "function", "function": {"name": "null", "description": "No tools available", "parameters": {"type": "object", "properties": {"arguments": {"type": "array", "items": {"type": "string"}, "description": "No tools available."}}}}}])