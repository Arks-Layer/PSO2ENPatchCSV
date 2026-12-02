#!/usr/bin/env python3
"""Run the classic KO CircleCI build against a disposable Linux checkout."""
import argparse
from datetime import datetime
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

import yaml


def output(command, cwd):
    return subprocess.check_output(command, cwd=cwd, env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})


def source_git(root):
    for name in ("git", "git.exe"):
        if shutil.which(name) and subprocess.run(
            [name, "rev-parse", "--verify", "HEAD"], cwd=root,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        ).returncode == 0:
            return name
    raise RuntimeError("Cannot open the source worktree with Git or Git for Windows.")


def snapshot(root, checkout, staged):
    git = source_git(root)
    head = output([git, "rev-parse", "HEAD"], root).decode().strip()
    common = output([git, "rev-parse", "--path-format=absolute", "--git-common-dir"], root).decode().strip()
    if git == "git.exe":
        common = output(["wslpath", "-u", common], root).decode().strip()
    if output([git, "ls-files", "-u"], root):
        raise RuntimeError("Resolve the source worktree's merge conflicts before running CI.")

    # A borrowed object store under /tmp would be hidden during the CI steps.
    clone_mode = "--dissociate" if Path(common).resolve().is_relative_to("/tmp") else "--shared"
    subprocess.run(["git", "clone", "-q", clone_mode, "--no-checkout", common, checkout], check=True)

    def isolated(*args, data=None):
        subprocess.run(["git", "-c", "core.autocrlf=false", "-c", "core.safecrlf=false", *args],
                       cwd=checkout, input=data, check=True)

    isolated("checkout", "-q", "--detach", head)
    diff = [git, "-c", "core.safecrlf=false", "diff", "--binary", "--full-index", "--no-color",
            "--no-renames", "--no-ext-diff", "--no-textconv"]
    if staged:
        diff.append("--cached")
    patch = output([*diff, "HEAD", "--", "."], root)
    if patch:
        isolated("apply", "--index", "--whitespace=nowarn", "-", data=patch)

    if not staged:
        # The private _local_ folder is untracked but not gitignored on KO.
        names = output([git, "ls-files", "--others", "--exclude-standard", "-z", "--", ".",
                        ":(top,exclude)_local_/**", ":(top,exclude)_local/**"], root)
        for entry in filter(None, names.split(b"\0")):
            path = Path(os.fsdecode(entry))
            source, target = root / path, checkout / path
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.is_symlink():
                target.symlink_to(os.readlink(source))
            else:
                shutil.copyfile(source, target)
                target.chmod(0o755 if git != "git.exe" and os.access(source, os.X_OK) else 0o644)
        if names:
            isolated("--literal-pathspecs", "add", "--pathspec-from-file=-", "--pathspec-file-nul", data=names)
            # Re-create the Linux checkout bytes (including Git's CSV EOL conversion).
            isolated("checkout-index", "--force", "-z", "--stdin", data=names)
    print(f"Source {head} ({'index' if staged else 'working tree'})", flush=True)


def run_build(checkout, private_tmp, results):
    config = yaml.safe_load((checkout / ".circleci/config.yml").read_text())
    job = config["jobs"]["build"]
    env = {**os.environ, **job["docker"][0].get("environment", {})}
    steps = job["steps"]
    start = time.monotonic()
    number = 0
    try:
        for step in steps:
            kind, spec = next(iter(step.items()))
            if kind in ("setup_remote_docker", "checkout", "store_artifacts"):
                continue
            if kind != "run":
                raise RuntimeError(f"Unsupported CircleCI step: {kind}")
            number += 1
            name = spec["name"]
            log = results / f"{number:02d}.log"
            print(f"[{number:02d}] {name}", flush=True)
            # Upstream scripts remove fixed /tmp paths. Each run gets its own mount.
            cmd = ["unshare", "--user", "--map-root-user", "--mount", "--propagation", "private",
                   "--", "bash", "-ec", 'mount --bind "$1" /tmp; exec bash -eo pipefail -c "$2"',
                   "local-ci", str(private_tmp), spec["command"]]
            with log.open("wb") as stream:
                status = subprocess.run(cmd, cwd=checkout, env=env, stdout=stream, stderr=subprocess.STDOUT)
            if status.returncode:
                sys.stderr.write(log.read_text(errors="replace")[-6000:])
                print(f"FAIL [{number:02d}] {name} (exit {status.returncode})\nLog: {log}", file=sys.stderr)
                return status.returncode
        print(f"PASS: {number} steps in {time.monotonic() - start:.0f}s")
        return 0
    finally:
        for step in steps:
            if "store_artifacts" in step:
                artifact = step["store_artifacts"]
                source = private_tmp / Path(artifact["path"]).relative_to("/tmp")
                if source.is_file():
                    shutil.copyfile(source, results / artifact["destination"])
        print(f"Results: {results}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true", help="test only the changes staged for commit")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    for binary in ("git", "parallel", "rsync", "unshare", "mount", "strings"):
        if not shutil.which(binary):
            parser.error(f"Missing {binary}. See the local CI section in README.md.")
    dest = root / "_local" / "circleci"
    dest.mkdir(parents=True, exist_ok=True)
    results = Path(tempfile.mkdtemp(prefix=datetime.now().strftime("%Y%m%d-%H%M%S-"), dir=dest))
    print(f"Results: {results}", flush=True)
    cache = Path.home() / ".cache"
    cache.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pso2-ci-", dir=cache) as scratch:
        checkout = Path(scratch) / "wc"
        private_tmp = Path(scratch) / "tmp"
        private_tmp.mkdir()
        snapshot(root, checkout, args.staged)
        return run_build(checkout, private_tmp, results)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
