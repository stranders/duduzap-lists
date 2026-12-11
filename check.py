#!/usr/bin/env python3
"""Checks every list in v1/ before it is published. A list that fails is not published; the one online stays.

A list is whole when its last line is "# end"; it is 4 MB at most; it holds no address; every entry is
"key TAB letter" with a key of the form PLACE|name and a letter L, E or R; no key twice; and it has not
lost more than half of the entries of the list published before (a cut-off file with an end line).
"""
import os
import subprocess
import sys

MAX_BYTES = 4 * 1024 * 1024
END = "# end"
LETTERS = {"L", "E", "R"}


def entries(text):
    out = {}
    faults = []
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 2 or parts[1] not in LETTERS:
            faults.append(f"line {n}: not 'key TAB letter'")
            continue
        key = parts[0]
        bar = key.find("|")
        if bar <= 0 or key.endswith("|") or key != key.strip():
            faults.append(f"line {n}: the key is not PLACE|name")
            continue
        if key in out:
            faults.append(f"line {n}: the key stands twice")
            continue
        out[key] = parts[1]
    return out, faults


def before(path):
    try:
        old = subprocess.run(["git", "show", f"HEAD~1:{path}"], capture_output=True, timeout=30)
    except Exception:
        return None
    if old.returncode != 0:
        return None
    return entries(old.stdout.decode("utf-8", "replace"))[0]


def main():
    bad = False
    names = sorted(f for f in os.listdir("v1") if f.endswith(".txt"))
    if not names:
        print("no list in v1/")
        return 1
    for name in names:
        path = f"v1/{name}"
        raw = open(path, "rb").read()
        faults = []
        if len(raw) > MAX_BYTES:
            faults.append("larger than 4 MB")
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            print(f"{path}: not UTF-8")
            bad = True
            continue
        if "\r" in text:
            faults.append("carriage returns")
        if not text.rstrip().endswith("\n" + END):
            faults.append(f"the last line is not '{END}'")
        if "://" in text:
            faults.append("an address stands in it")
        now, more = entries(text)
        faults += more[:20]
        if not now:
            faults.append("no entry")
        old = before(path)
        if old and len(now) * 2 < len(old):
            faults.append(f"{len(now)} entries where {len(old)} were published before")
        if faults:
            bad = True
            for f in faults:
                print(f"{path}: {f}")
        else:
            was = "" if old is None else f" ({len(old)} before)"
            print(f"{path}: {len(now)} entries{was}, whole")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
