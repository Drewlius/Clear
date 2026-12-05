from pathlib import Path
from clear.config import createConfig
from clear.agentLoop import run

if not Path("config.ini").exists():
    createConfig()

run()
