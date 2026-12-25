#!/usr/bin/env bash
set -euo pipefail

HOMEDIR=$(getent passwd "$(id -u)" | cut -d: -f 6)
printf 'Using HOMEDIR=getent passwd "$(id -u) | cut -d: f 6" to acquire users home directory.\n\n This may look suspicious to an unknowing user, this does not reveal any passwords to this process, the hashes of which are stored in /etc/shadow and are owned by the root user \n\n'
mkdir -p "$HOMEDIR/.config/clear" "$HOMEDIR/.local/share/clear/logs" "$HOMEDIR/.cache/clear" "$HOMEDIR/.clear/agents/Orchestrator"

print_system_help() {
	cat <<'EOF'

Install the required system packages first.

Debian / Ubuntu:
  sudo apt install python uv coreutils

Arch Linux:
  sudo pacman -S python uv coreutils

EOF
}

for command in python uv hf; do
  command -v "$command" >/dev/null || { printf 'Missing package: %s\n' "$command" >&2; print_system_help; exit 1; }
  done

printf 'Creating virtual environment with `uv sync` in '$PWD/.venv' \n'
uv sync

printf '\nStarting Clear\n\n'

uv run python3 -m clear