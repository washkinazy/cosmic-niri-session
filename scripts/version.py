#!/usr/bin/env python3

"""Prepare and validate the RPM version for a pull request."""

import argparse
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SPEC = "packaging/cosmic-niri-session.spec"
VERSION = re.compile(r"^(Version:[ \t]+)((?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*))$", re.MULTILINE)
FEATURE = re.compile(r"^feat(?:\([^)]+\))?:")
MAJOR = re.compile(r"^release: v[0-9]+\.0\.0$")


def read_version(source):
    versions = VERSION.findall(source)
    if len(versions) != 1:
        raise ValueError(f"{SPEC} must contain one literal X.Y.Z Version")
    return versions[0][1]


def next_version(base, title):
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", f"{base}^{{commit}}"], cwd=ROOT, text=True
    ).strip()
    if not subprocess.check_output(
        ["git", "ls-tree", "--name-only", commit, "--", SPEC], cwd=ROOT, text=True
    ):
        return "0.1.0"

    source = subprocess.check_output(
        ["git", "show", f"{commit}:{SPEC}"], cwd=ROOT, text=True
    )
    major, minor, patch = map(int, read_version(source).split("."))
    if MAJOR.fullmatch(title):
        expected = f"{major + 1}.0.0"
        if title != f"release: v{expected}":
            raise ValueError(f"Use the PR title release: v{expected}")
        return expected
    if FEATURE.match(title):
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "prepare"))
    parser.add_argument("--base")
    parser.add_argument("--title")
    args = parser.parse_args()
    if (args.base is None) != (args.title is None) or (args.command == "prepare" and args.base is None):
        parser.error("--base and --title must be supplied together and are required for prepare")

    path = ROOT / SPEC
    source = path.read_text(encoding="utf-8")
    current = read_version(source)
    if args.base is None:
        print(current)
        return

    expected = next_version(args.base, args.title)
    if args.command == "prepare":
        path.write_text(
            VERSION.sub(lambda match: match[1] + expected, source), encoding="utf-8"
        )
    elif current != expected:
        raise ValueError(f"RPM version is {current}, expected {expected} for this pull request")
    print(expected)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
