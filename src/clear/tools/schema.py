tool_schema = [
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

def tooling():
    try:
        return tool_schema
    except SyntaxError as e:
        print(f'Tool Error: {e}, check configured tools.')
        return([{"type": "function", "function": {"name": "None", "description": "No tools available", "parameters": {"type": "object", "properties": {"arguments": {"type": "array", "items": {"type": "string"}, "description": "No tools available."}}}}}])