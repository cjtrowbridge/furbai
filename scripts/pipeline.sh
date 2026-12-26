#!/usr/bin/env bash
# Enter the host workspace and locate Python for Linux operators.
# Forward setup or the full preparation run with its original exit status.
set -eu
cd "$(dirname "$0")/.."
command -v python3 >/dev/null || {
    echo "Python 3 is required" >&2
    exit 1
}
action=${1:-build-deploy}
if [[ "$action" == setup ]]; then
    exec python3 -B scripts/bootstrap.py
elif [[ "$action" == check ]]; then
    exec python3 -B scripts/bootstrap.py --check
elif [[ "$action" == build-deploy ]]; then
    exec python3 -B scripts/pipeline.py
fi
echo "Unknown pipeline action" >&2
exit 2
