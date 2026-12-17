from clear.utils.config import createConfig
from clear.utils.agentLoop import run


try:
    createConfig('Agent.Orchestrator')
except FileExistsError:
    print(f'Configuration Successfully Loaded.')
try:
    run(Agent="Orchestrator")
except (EOFError, KeyboardInterrupt) as e: 
    print(f'Warning: {e}, Maybe Keyboard Interruption (ctrl + c)? - Exiting Clear')
    exit(1)