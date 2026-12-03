tool_schema = [
    {
        "type": "function",
        "function": {
            "name": "echo",
            "description": "print some text",
            "parameters": {
                "type": "object",
                "properties": {
                    "arguments": {"type": "array", "description": "the text to echo"}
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
                    "arguments": 
                    {
                        "type": "array",
                        "description": "the /path/to/file to read"
                    }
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
                    "arguments": {
                        "type": "array",
                        "items": {
                            "type": "string",
                            "enum": ["-P", "-L"]
                        },
                        "description": "-P physical or -L logical"
                    }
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
                    "arguments": {
                        "type": "array",
                        "items": {
                            "type": "string",
                        },
                        "description": "-1=display one entry per-line, -a=show hidden files, -l=display extended metadata as a table, -r=recursive, path=required to query outside of your $PWD"
                    }
                }                
            }
        }
    },
]

def tooling():
    return tool_schema