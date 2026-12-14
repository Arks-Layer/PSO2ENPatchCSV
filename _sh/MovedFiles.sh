#!/bin/bash
set -euo pipefail

ALLOWLIST_FILE="${ALLOWLIST_FILE:-./_sh/whitelist.txt}"

git ls-tree -r --name-only upstream/JP -z -- Files > /tmp/Moved.lst
find . -mindepth 1 -maxdepth 1 -type d -not -path "./Files*" -not -path "./_*" -not -path "./.*" -print0 >> /tmp/Moved.lst

declare -A allowlist=()
if [[ -f "$ALLOWLIST_FILE" ]]; then
  while IFS= read -r line || [[ -n "$line" ]]; do
    # Trim leading and trailing whitespace
    entry="${line#"${line%%[![:space:]]*}"}"
    entry="${entry%"${entry##*[![:space:]]}"}"

    [[ -z "$entry" || "$entry" == \#* ]] && continue

    allowlist["$entry"]=1
    if [[ "$entry" == ./* ]]; then
      allowlist["${entry#./}"]=1
    else
      allowlist["./$entry"]=1
    fi
  done < "$ALLOWLIST_FILE"
fi

: > /tmp/Moved.filtered.lst
while IFS= read -r -d '' path; do
  [[ -z "$path" ]] && continue
  if [[ -z "${allowlist[$path]+x}" ]]; then
    printf '%s\0' "$path" >> /tmp/Moved.filtered.lst
  fi
done < /tmp/Moved.lst

xargs -r --arg-file=/tmp/Moved.filtered.lst --null \
  git diff --name-status --find-renames=100% --diff-filter=R --exit-code upstream/JP --
