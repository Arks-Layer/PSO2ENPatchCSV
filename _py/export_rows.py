"""Join translation rows to Japanese CSVs before writing release artifacts."""
import csv
import io
import os
from pathlib import Path
import subprocess
from collections import defaultdict


SALON_FILES = {"ui_charamake_parts.csv", "ui_accessories_text.csv"}


def readcsv(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return list(csv.reader(handle, strict=True))


def previous_layout(name, keys):
    """Find the JP text that used the same occurrence numbers as the older table."""
    repo = os.environ.get("PSO2_EXPORT_REPO")
    if not repo:
        return []
    path = "Files/" + name
    git = ["git", "-C", repo]
    revisions = subprocess.check_output(
        git + ["log", "--format=%H", "--diff-filter=AM", "upstream/JP", "--", path]
    ).splitlines()
    for revision in revisions:
        blob = subprocess.check_output(git + ["show", revision.decode("ascii") + ":" + path])
        rows = list(csv.reader(io.StringIO(blob.decode("utf-8-sig"), newline=""), strict=True))
        if [row[0] if row else None for row in rows] == keys:
            return rows
    return []


def groups(rows):
    result = defaultdict(set)
    for row in rows:
        if row:
            result[row[0].partition("#")[0]].add(row[0])
    return result


def aligned_values(jp, translated, filename):
    """Return one quoted CSV value per JP row, using JP for missing or ambiguous IDs."""
    keys = [row[0] if row else None for row in translated]
    if keys == [row[0] for row in jp]:
        return [row[1] if len(row) > 1 else original[1] for original, row in zip(jp, translated)]

    by_id = defaultdict(set)
    for row in translated:
        if len(row) > 1:
            by_id[row[0]].add(row[1])

    name = Path(filename).name
    if name in SALON_FILES and translated:
        # In the salon, NoNNN#1 can become NoNNN#2 when a part is inserted.
        # Only reuse those translations when the part number AND JP name still match.
        history = previous_layout(name, keys)
        if history:
            by_part = defaultdict(set)
            for original, row in zip(history, translated):
                if len(original) > 1 and len(row) > 1:
                    by_part[original[0].partition("#")[0], original[1]].add(row[1])
            old_jp = {row[0]: row[1] for row in history if len(row) > 1}
            for row in jp:
                key, source = row[:2]
                if old_jp.get(key) != source:
                    by_id[key] = by_part[key.partition("#")[0], source]
        else:
            old_groups = groups(translated)
            for part, ids in groups(jp).items():
                if ids != old_groups.get(part):
                    for key in ids:
                        by_id.pop(key, None)

    values = []
    for row in jp:
        candidates = by_id[row[0]]
        values.append(next(iter(candidates)) if len(candidates) == 1 else row[1])
    return values
