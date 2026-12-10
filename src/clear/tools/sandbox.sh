#!/usr/bin/env bash
set -e 
if [ -z "${CLEAR_SANDBOXED:-}" ]; then
    export CLEAR_SANDBOXED=1
    exec unshare --user --map-root-user --mount --net bash "$0" "$@"
fi

agent_dir="$1"
shift
  
mount --make-rprivate /
awk '{print $5}' /proc/self/mountinfo | sort -r | while read -r mp; do 
    mount -o remount,bind,ro "$mp" 2>/dev/null || true
done
mount --bind "$agent_dir" "$agent_dir";
mount -o remount,bind,rw "$agent_dir";

root_flags=$(awk '$5=="/"{print $6; exit}' /proc/self/mountinfo)
agent_flags=$(awk -v d="$agent_dir" '$5==d{print $6; exit}' /proc/self/mountinfo)
case ",$root_flags," in *,ro,*) ;; *) echo "sandbox: / not read-only" >&2; exit 1 ;; esac
case ",$agent_flags," in *,rw,*) ;; *) echo "sandbox: agent dir not writable" >&2; exit 1 ;; esac

exec "$@"