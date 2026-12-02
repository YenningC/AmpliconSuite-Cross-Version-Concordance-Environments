#!/bin/sh
set -eu
command_name=${1:-help}
if [ "$#" -gt 0 ]; then shift; fi
scripts=/opt/environment-scripts
python=/opt/concordance-venvs/concordance/bin/python
case "$command_name" in
  help|-h|--help)
    echo 'Commands: bootstrap, prepare-ac, configure-ac, asconcordance, environment-smoke, inventory'
    exit 0 ;;
  bootstrap) exec "$python" "$scripts/bootstrap.py" "$@" ;;
  inventory) cat /opt/environment-provenance/image.json; exit 0 ;;
  asconcordance|prepare-ac|configure-ac|environment-smoke) ;;
  *) echo "Unknown command: $command_name. Use help to see available commands." >&2; exit 2 ;;
esac
"$python" "$scripts/bootstrap.py" --verify-cache
export PYTHONPATH=/cache/concordance
case "$command_name" in
  asconcordance) exec "$python" -m ascompare.concordance "$@" ;;
  prepare-ac) exec "$python" "$scripts/cohort_runtime.py" prepare "$@" ;;
  configure-ac) exec "$python" "$scripts/cohort_runtime.py" configure "$@" ;;
  environment-smoke) exec "$scripts/smoke.sh" "$@" ;;
esac
