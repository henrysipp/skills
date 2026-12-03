#!/usr/bin/env bash
set -euo pipefail

udid="${SIM_UDID:-$(xcrun simctl list devices booted | sed -nE 's/.*\(([0-9A-F-]{36})\) \(Booted\).*/\1/p' | head -1)}"
[[ -n "$udid" ]] || { echo "Error: no booted simulator. Boot one or set SIM_UDID." >&2; exit 1; }
bundle="${BUNDLE_ID:-com.homebound.FieldApp}"

container="$(xcrun simctl get_app_container "$udid" "$bundle" data 2>/dev/null)" || {
  echo "Error: $bundle is not installed on $udid." >&2
  exit 1
}

env="$(plutil -extract selected-environment raw "$container/Library/Preferences/$bundle.plist" 2>/dev/null || true)"

case "$env" in
  DEV | QA)
    echo "Environment: $env"
    ;;
  PROD)
    echo "Environment: PROD. Stop: never drive the app against production data." >&2
    exit 1
    ;;
  "")
    echo "Environment: not set. The build configuration decides: Debug is DEV, QA is QA, Release is PROD." >&2
    exit 2
    ;;
  *)
    echo "Environment: unknown value '$env'. Stop and ask the user." >&2
    exit 1
    ;;
esac
