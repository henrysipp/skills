#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat >&2 <<EOF
Usage: $(basename "$0") <command>
  path                 Print the SwiftData store the app is using
  mark                 Save the latest transaction as the baseline for 'changes'
  changes [since]      Inserts, updates and deletes after the baseline (or transaction id)
  watch [since]        Stream new changes until stopped
  row <Entity> <pk>    Print one row, e.g. 'row PunchlistItem 3'
  entities             Row counts per entity
  sql "<query>"        Run a read-only query
EOF
  exit 1
}

udid="${SIM_UDID:-$(xcrun simctl list devices booted | sed -nE 's/.*\(([0-9A-F-]{36})\) \(Booted\).*/\1/p' | head -1)}"
[[ -n "$udid" ]] || { echo "Error: no booted simulator. Boot one or set SIM_UDID." >&2; exit 1; }
bundle="${BUNDLE_ID:-com.homebound.FieldApp}"

container="$(xcrun simctl get_app_container "$udid" "$bundle" data 2>/dev/null)" || {
  echo "Error: $bundle is not installed on $udid." >&2
  exit 1
}
swiftdata="$container/Library/Application Support/SwiftData"
env="${SWIFTDATA_ENV:-$(plutil -extract selected-environment raw "$container/Library/Preferences/$bundle.plist" 2>/dev/null || true)}"
if [[ -n "$env" ]]; then
  store="$swiftdata/$env/FieldApp.store"
else
  latest="$(ls -t "$swiftdata"/*/FieldApp.store* 2>/dev/null | head -1)"
  store="${latest:+$(dirname "$latest")/FieldApp.store}"
fi
[[ -n "$store" && -f "$store" ]] || { echo "Error: no SwiftData store under $swiftdata. Launch the app first." >&2; exit 1; }

branch="$(git rev-parse --abbrev-ref HEAD)"
markfile="$(git rev-parse --show-toplevel)/.claude/test-evidence/${branch##*/}/.swiftdata-mark-$udid"

q() {
  sqlite3 -readonly -header -column "$store" "$1"
}

latest_txn() {
  sqlite3 -readonly "$store" "select ifnull(max(Z_PK), 0) from ATRANSACTION"
}

baseline() {
  if [[ -n "${1:-}" ]]; then
    echo "$1"
  elif [[ -f "$markfile" ]]; then
    cat "$markfile"
  else
    echo "Error: no baseline. Run '$(basename "$0") mark' first or pass a transaction id." >&2
    exit 1
  fi
}

change_rows() {
  cat <<SQL
select t.Z_PK as txn,
       strftime('%H:%M:%S', t.ZTIMESTAMP + 978307200, 'unixepoch', 'localtime') as time,
       case c.ZCHANGETYPE when 0 then 'insert' when 1 then 'update' when 2 then 'delete' end as change,
       p.Z_NAME as entity,
       c.ZENTITYPK as pk
from ACHANGE c
join ATRANSACTION t on t.Z_PK = c.ZTRANSACTIONID
join Z_PRIMARYKEY p on p.Z_ENT = c.ZENTITY
where c.ZTRANSACTIONID > $1
order by c.Z_PK
SQL
}

case "${1:-}" in
  path)
    echo "$store"
    ;;
  mark)
    mkdir -p "$(dirname "$markfile")"
    latest_txn >"$markfile"
    echo "Baseline set at transaction $(cat "$markfile") in $store"
    ;;
  changes)
    since="$(baseline "${2:-}")"
    total="$(sqlite3 -readonly "$store" "select count(*) from ACHANGE where ZTRANSACTIONID > $since")"
    echo "$total changes after transaction $since (latest is $(latest_txn))"
    [[ "$total" -gt 0 ]] || exit 0
    echo
    q "select entity, change, count(*) as rows from ($(change_rows "$since")) group by entity, change order by entity, change"
    echo
    q "$(change_rows "$since") limit 100"
    [[ "$total" -le 100 ]] || echo "... first 100 of $total shown. Use 'sql' to dig further."
    ;;
  watch)
    since="$(baseline "${2:-$(latest_txn)}")"
    echo "Watching $store from transaction $since"
    while true; do
      now="$(latest_txn)"
      if [[ "$now" -gt "$since" ]]; then
        sqlite3 -readonly -separator ' ' "$store" "$(change_rows "$since")"
        since="$now"
      fi
      sleep 1
    done
    ;;
  row)
    [[ -n "${2:-}" && -n "${3:-}" ]] || usage
    table="$(sqlite3 -readonly "$store" "select 'Z' || upper(Z_NAME) from Z_PRIMARYKEY where lower(Z_NAME) = lower('$2')")"
    [[ -n "$table" ]] || { echo "Error: unknown entity $2. Run 'entities' to list them." >&2; exit 1; }
    sqlite3 -readonly -line "$store" "select * from $table where Z_PK = $3"
    ;;
  entities)
    for entity in $(sqlite3 -readonly "$store" "select Z_NAME from Z_PRIMARYKEY where Z_ENT < 16000 order by Z_NAME"); do
      printf '%-28s %s\n' "$entity" "$(sqlite3 -readonly "$store" "select count(*) from Z$(echo "$entity" | tr '[:lower:]' '[:upper:]')")"
    done
    ;;
  sql)
    [[ -n "${2:-}" ]] || usage
    q "$2"
    ;;
  *)
    usage
    ;;
esac
