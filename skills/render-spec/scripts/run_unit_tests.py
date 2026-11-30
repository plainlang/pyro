#!/usr/bin/env python3
"""Run a configured unit-test command in a temporary copy of the build."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("build_folder", type=Path)
    parser.add_argument("command", nargs="+")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if not args.command[0].strip():
        parser.error("the command must name an executable")
    if not args.build_folder.is_dir():
        parser.error("build_folder must be a directory")

    with tempfile.TemporaryDirectory(prefix="pyro-tests-") as stage:
        root = Path(stage)
        build = root / "build"
        shutil.copytree(args.build_folder, build)
        scratch = root / "tmp"
        scratch.mkdir()
        env = os.environ.copy()
        env.update(TMPDIR=str(scratch), TMP=str(scratch), TEMP=str(scratch))
        if Path(args.command[0]).name.lower() in {"go", "go.exe"}:
            # Discover the staged workspace instead of using a caller-supplied path.
            env.pop("GOWORK", None)
            env.update(
                GOCACHE=str(root / "go-build-cache"),
                GOMODCACHE=str(root / "go-mod-cache"),
                GOTMPDIR=str(scratch),
            )
        try:
            return subprocess.run(
                args.command, cwd=build, env=env, timeout=args.timeout
            ).returncode
        except subprocess.TimeoutExpired:
            print("Unit-test command timed out after %d seconds" % args.timeout, file=sys.stderr)
            return 124
        except FileNotFoundError:
            print("Unit-test executable not found: %s" % args.command[0], file=sys.stderr)
            return 127


if __name__ == "__main__":
    sys.exit(main())
