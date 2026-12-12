from clear.utils.config import createConfig
from clear.utils.agentLoop import run



try:
    createConfig('Agent.Orchestrator')
except FileExistsError:
    pass
try:
    run()
except (EOFError, KeyboardInterrupt) as e: 
    print(f'Warning: {e}, Maybe Keyboard Interruption (ctrl + c)? - Exiting Clear')
    exit(1)
except Exception as er:
    print(er)
    exit(1)
finally:
    exit(0)