#!/usr/bin/env bash
set -euo pipefail

build="$(xcodebuild -version | awk '/Build version/ { print $3 }')"
dir="$HOME/Library/Caches/claude-xcode-skills/$build"
skill="$dir/device-interaction/SKILL.md"

if [[ ! -f "$skill" ]]; then
  mkdir -p "$dir"
  xcrun agent skills export --output-dir "$dir" --replace-existing >/dev/null || {
    echo "Error: 'xcrun agent skills export' failed. The selected Xcode ($(xcode-select -p)) may not ship agent skills." >&2
    exit 1
  }
fi

echo "$skill"
