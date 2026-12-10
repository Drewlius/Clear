from pathlib import Path

from clear.utils.config import createConfig
from clear.utils.agentLoop import run



try:
    createConfig('Agent.Orchestrator')
    run()
except (EOFError, KeyboardInterrupt):
    print('Keyboard Interruption-(ctrl + c): Exiting Clear')
    exit(1)
except Exception as e:
    print(e)
    exit(1)