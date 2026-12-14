#!/bin/bash
set -euo pipefail

ALLOWLIST="${ALLOWLIST_FILE:-./_sh/whitelist.txt}"

git ls-tree -r --name-only upstream/JP -z -- Files > /tmp/Moved.lst
find . -mindepth 1 -maxdepth 1 -type d -not -path "./Files*" -not -path "./_*" -not -path "./.*" -print0 >> /tmp/Moved.lst

declare -A skip=()
if [[ -f "$ALLOWLIST" ]]; then
  while IFS= read -r line || [[ -n "$line" ]]; do
    [[ -z "$line" || "$line" == \#* ]] && continue
    skip["$line"]=1
    skip["${line#./}"]=1
    skip["./${line#./}"]=1
  done < "$ALLOWLIST"
fi

: > /tmp/Moved.filtered.lst
while IFS= read -r -d '' p; do
  [[ -n "$p" && -z "${skip[$p]+x}" ]] && printf '%s\0' "$p" >> /tmp/Moved.filtered.lst
done < /tmp/Moved.lst

xargs --arg-file=/tmp/Moved.filtered.lst --null git diff --name-status --find-renames=100% --diff-filter=R --exit-code upstream/JP --
