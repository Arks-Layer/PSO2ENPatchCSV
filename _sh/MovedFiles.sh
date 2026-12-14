#!/bin/bash
set -euo pipefail

# Resolve the project root (the parent of _sh) so the script works from any cwd.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/.."

WHITELIST="$SCRIPT_DIR/whitelist.txt"
LIST="$(mktemp)"
trap 'rm -f "$LIST"' EXIT

# Load whitelist: one path per line, relative to the project root.
# Blank lines and lines starting with '#' are ignored; CRs and a leading "./" are stripped.
declare -A ALLOWED=()
if [[ -f "$WHITELIST" ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        line="${line%$'\r'}"
        [[ -z "$line" || "$line" == \#* ]] && continue
        ALLOWED["${line#./}"]=1
    done < "$WHITELIST"
fi

git ls-tree -r --name-only upstream/JP -z -- Files > "$LIST"
find . -mindepth 1 -maxdepth 1 -type d -not -path "./Files*" -not -path "./_*" -not -path "./.*" -print0 >> "$LIST"

# Collect detected renames (R100) against upstream/JP.
RENAMES="$(xargs --arg-file="$LIST" --null \
    git -c core.quotepath=off diff --name-status --find-renames=100% --diff-filter=R upstream/JP -- || true)"

# Drop any rename where the old or new path is whitelisted.
BAD=""
while IFS=$'\t' read -r status old new; do
    [[ -z "${status:-}" ]] && continue
    if [[ -n "${ALLOWED[$old]:-}" || -n "${ALLOWED[$new]:-}" ]]; then
        continue
    fi
    BAD+="${status}"$'\t'"${old}"$'\t'"${new}"$'\n'
done <<< "$RENAMES"

if [[ -n "$BAD" ]]; then
    echo "Unchanged files detected:" >&2
    printf '%s' "$BAD" >&2
    exit 1
fi
