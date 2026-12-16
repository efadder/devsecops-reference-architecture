#!/usr/bin/env bash
set -euo pipefail
case "$1" in
  sast) tool=bandit==1.8.6 ;;
  sca) tool=pip-audit==2.9.0 ;;
  iac) tool=checkov==3.2.517 ;;
  *) echo "Choose sast, sca or iac" >&2; exit 2 ;;
esac
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
python3 -m venv "$work/venv"
bin="$work/venv/bin"
"$bin/python" -m pip install --disable-pip-version-check "$tool"
case "$1" in
  sast)
    python3 -m unittest discover -s tests -v
    "$bin/bandit" -r src ;;
  sca)
    "$bin/pip-audit" --strict --disable-pip --no-deps -r requirements.txt ;;
  iac)
    "$bin/checkov" -d infra --framework terraform --check CKV_AZURE_44 -o json >"$work/report.json" || {
      cat "$work/report.json"; exit 1;
    }
    cat "$work/report.json"
    python3 - "$work/report.json" <<'PY'
import json
import sys
with open(sys.argv[1]) as handle:
    passed = json.load(handle)["results"]["passed_checks"]
if not any(item["check_id"] == "CKV_AZURE_44" for item in passed):
    raise SystemExit("Required TLS check did not pass")
PY
    ;;
esac
