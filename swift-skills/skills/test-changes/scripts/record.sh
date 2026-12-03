#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "Usage: $(basename "$0") start <name> | stop | screenshot <name>" >&2
  exit 1
}

udid="${SIM_UDID:-$(xcrun simctl list devices booted | sed -nE 's/.*\(([0-9A-F-]{36})\) \(Booted\).*/\1/p' | head -1)}"
[[ -n "$udid" ]] || { echo "Error: no booted simulator. Boot one or set SIM_UDID." >&2; exit 1; }

branch="$(git rev-parse --abbrev-ref HEAD)"
dir="$(git rev-parse --show-toplevel)/.claude/test-evidence/${branch##*/}"
state="$dir/.recording"
mkdir -p "$dir"

slug() {
  echo "$1" | tr '[:upper:]' '[:lower:]' | tr -cs 'a-z0-9' '-' | sed -E 's/^-|-$//g'
}

case "${1:-}" in
  start)
    [[ -n "${2:-}" ]] || usage
    if [[ -f "$state" ]] && kill -0 "$(head -1 "$state")" 2>/dev/null; then
      echo "Error: already recording to $(sed -n 2p "$state"). Stop it first." >&2
      exit 1
    fi
    file="$dir/$(date +%Y%m%d-%H%M%S)-$(slug "$2").mp4"
    log="$dir/.recording.log"
    perl -e '$SIG{INT} = "DEFAULT"; exec @ARGV' \
      xcrun simctl io "$udid" recordVideo --codec=h264 --force "$file" >"$log" 2>&1 </dev/null &
    pid=$!
    printf '%s\n%s\n' "$pid" "$file" >"$state"
    for _ in $(seq 1 50); do
      grep -q "Recording started" "$log" && break
      kill -0 "$pid" 2>/dev/null || { cat "$log" >&2; rm -f "$state"; exit 1; }
      sleep 0.2
    done
    echo "Recording $udid to $file"
    ;;
  stop)
    [[ -f "$state" ]] || { echo "Error: nothing is recording." >&2; exit 1; }
    pid="$(sed -n 1p "$state")"
    file="$(sed -n 2p "$state")"
    kill -INT "$pid" 2>/dev/null || true
    for _ in $(seq 1 150); do
      kill -0 "$pid" 2>/dev/null || break
      sleep 0.2
    done
    rm -f "$state"
    [[ -s "$file" ]] || { echo "Error: no video was written." >&2; cat "$dir/.recording.log" >&2; exit 1; }
    echo "Saved $file ($(du -h "$file" | cut -f1 | tr -d ' '))"
    ;;
  screenshot)
    [[ -n "${2:-}" ]] || usage
    file="$dir/$(date +%Y%m%d-%H%M%S)-$(slug "$2").png"
    xcrun simctl io "$udid" screenshot "$file" >/dev/null 2>&1
    echo "Saved $file"
    ;;
  *)
    usage
    ;;
esac
