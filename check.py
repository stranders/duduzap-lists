#!/usr/bin/env python3
"""Checks every list in v1/ before it is published. A list that fails is not published; the one online stays.

Every list is whole when its last line is "# end", is 4 MB at most, has no key twice and every key of the form
PLACE|name.

- not_channels.txt: every entry is "key TAB letter", the letter L, E or R; no address stands in it; it has not
  lost more than half of the entries of the list published before (a cut-off file with an end line).
- shown_names.txt: every entry is "key TAB name", a name of 60 letters at most on one line; no address stands
  in it; not half of the entries published before are lost.
- known_logos-k<N>.txt: every entry is "key TAB logo TAB id"; the logo is an address written short (i:, u:, t:)
  or a whole https address; the list holds 10,000 entries at least; against the list published before it has
  lost no more than a tenth of its entries and changed the logo of no more than a fifth (a database that went
  wrong for a week is not passed on).
- region_homes-k<N>.txt (D-438): every entry is "ARAB|name TAB state TAB id", the state two capital letters; 300
  entries at least; against the list published before it has lost no more than a tenth of its entries and moved no
  more than a tenth to another state.
- region_wide-k<N>.txt (D-438): every entry is "REGION|name TAB countries", the countries "-" or two capital letters
  each, comma between; 300 entries at least; against the list published before no more than a tenth lost.
- known_channels-k<N>.txt (D-459, D-463): the channels the list of logos has no line for. Three kinds of line:
  "PLACE|name TAB id" with "@" after the id for a channel carried from abroad and, where the list of logos has no logo
  of the channel, "TAB logo" (an address written short or a whole https address); "PLACE|name*end,end TAB id": the keys
  name+end; "PLACE=OTHER TAB name,name" ("@" after OTHER: carried from abroad): PLACE|name is the channel the list of
  logos has as OTHER|name. No address stands in it but a channel's logo. 1,500 keys at least, none twice; against the list published before no more than a tenth lost.
"""
import os
import re
import subprocess
import sys

MAX_BYTES = 4 * 1024 * 1024
END = "# end"
LETTERS = {"L", "E", "R"}
LOGOS = re.compile(r"known_logos-k\d+\.txt$")
HOMES_FILE = re.compile(r"region_homes-k\d+\.txt$")
WIDE_FILE = re.compile(r"region_wide-k\d+\.txt$")
CHANNELS_FILE = re.compile(r"known_channels-k\d+\.txt$")
FEWEST_CHANNELS = 1_500
SAME = re.compile(r"[A-Z]{2,8}=[A-Z]{2,8}@?$")
SHORT = ("i:", "u:", "t:", "https://")
FEWEST_REGION = 300
STATE = re.compile(r"[A-Z]{2}$")
COUNTRIES = re.compile(r"(-|[A-Z]{2}(,[A-Z]{2})*)$")
FEWEST_LOGOS = 10_000
LONGEST_NAME = 60
NOT, NAMES, LOGO, HOMES, WIDE, CHANNELS = "not", "names", "logos", "homes", "wide", "channels"


def kind_of(name):
    if name == "not_channels.txt":
        return NOT
    if name == "shown_names.txt":
        return NAMES
    if HOMES_FILE.match(name):
        return HOMES
    if WIDE_FILE.match(name):
        return WIDE
    if CHANNELS_FILE.match(name):
        return CHANNELS
    return LOGO if LOGOS.match(name) else None


def entries(text, kind):
    out = {}
    faults = []
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        key = parts[0]
        if kind == CHANNELS:
            faults += channel_line(n, parts, out)
            continue
        bar = key.find("|")
        if bar <= 0 or key.endswith("|") or key != key.strip():
            faults.append(f"line {n}: the key is not PLACE|name")
            continue
        if kind == NAMES:
            name = parts[1] if len(parts) == 2 else ""
            if not name or name != name.strip() or len(name) > LONGEST_NAME or not any(c.isalnum() for c in name) or any(ord(c) < 32 for c in name):
                faults.append(f"line {n}: not 'key TAB name'")
                continue
        elif kind == LOGO:
            ok = len(parts) == 3 and parts[2] and (parts[1].startswith(("i:", "u:", "t:", "https://"))) and " " not in parts[1]
            if not ok:
                faults.append(f"line {n}: not 'key TAB logo TAB id'")
                continue
        elif kind == HOMES:
            if len(parts) != 3 or not key.startswith("ARAB|") or not STATE.match(parts[1]) or not parts[2]:
                faults.append(f"line {n}: not 'ARAB|name TAB state TAB id'")
                continue
        elif kind == WIDE:
            if len(parts) != 2 or not COUNTRIES.match(parts[1]):
                faults.append(f"line {n}: not 'REGION|name TAB countries'")
                continue
        elif len(parts) != 2 or parts[1] not in LETTERS:
            faults.append(f"line {n}: not 'key TAB letter'")
            continue
        if key in out:
            faults.append(f"line {n}: the key stands twice")
            continue
        out[key] = parts[1]
    return out, faults


def channel_line(n, parts, out):
    """One line of known_channels: its keys into [out] (key -> the channel), the faults found."""
    key = parts[0]
    found = {}
    if any("://" in x for x in parts[:2]):
        return [f"line {n}: an address stands in it that is no channel's logo"]
    if "|" not in key:
        names = parts[1].split(",") if len(parts) == 2 else []
        if not SAME.match(key) or not names or any(not x or x != x.strip() for x in names):
            return [f"line {n}: not 'PLACE=OTHER TAB name,name'"]
        place, country = key.split("=")
        for x in names:
            found[f"{place}|{x}"] = f"{country}|{x}"
    else:
        bar = key.find("|")
        ident = parts[1] if len(parts) in (2, 3) else ""
        logo = parts[2] if len(parts) == 3 else None
        ok = bar > 0 and not key.endswith("|") and key == key.strip() and ident and ident == ident.strip() and " " not in ident \
            and (logo is None or (logo.startswith(SHORT) and " " not in logo))
        if not ok:
            return [f"line {n}: not 'PLACE|name TAB id' or 'PLACE|name TAB id TAB logo'"]
        if "*" in key:
            stem, ends = key.split("*", 1)
            if not ends or any(not e for e in ends.split(",")):
                return [f"line {n}: not 'PLACE|name*end,end TAB id'"]
            for e in ends.split(","):
                found[stem + e] = ident
        else:
            found[key] = ident
    twice = [k for k in found if k in out]
    if twice:
        return [f"line {n}: the key {twice[0]} stands twice"]
    out.update(found)
    return []


def before(path, kind):
    try:
        old = subprocess.run(["git", "show", f"HEAD~1:{path}"], capture_output=True, timeout=60)
    except Exception:
        return None
    if old.returncode != 0:
        return None
    return entries(old.stdout.decode("utf-8", "replace"), kind)[0]


def main():
    bad = False
    names = sorted(f for f in os.listdir("v1") if f.endswith(".txt"))
    if not names:
        print("no list in v1/")
        return 1
    for name in names:
        path = f"v1/{name}"
        kind = kind_of(name)
        if kind is None:
            print(f"{path}: a list this check does not know")
            bad = True
            continue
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
        if kind not in (LOGO, CHANNELS) and "://" in text:
            faults.append("an address stands in it")
        now, more = entries(text, kind)
        faults += more[:20]
        if not now:
            faults.append("no entry")
        if kind == LOGO and len(now) < FEWEST_LOGOS:
            faults.append(f"{len(now)} entries where {FEWEST_LOGOS} are the least")
        if kind == CHANNELS and len(now) < FEWEST_CHANNELS:
            faults.append(f"{len(now)} keys where {FEWEST_CHANNELS} are the least")
        if kind in (HOMES, WIDE) and len(now) < FEWEST_REGION:
            faults.append(f"{len(now)} entries where {FEWEST_REGION} are the least")
        old = before(path, kind)
        if old:
            lost = sum(1 for k in old if k not in now)
            other = sum(1 for k in old if k in now and now[k] != old[k])
            if kind == LOGO:
                if lost * 10 > len(old):
                    faults.append(f"{lost} of the {len(old)} entries published before are gone")
                if other * 5 > len(old):
                    faults.append(f"{other} of the {len(old)} entries published before have another logo")
            elif kind in (HOMES, WIDE, CHANNELS):
                if lost * 10 > len(old):
                    faults.append(f"{lost} of the {len(old)} entries published before are gone")
                if kind == HOMES and other * 10 > len(old):
                    faults.append(f"{other} of the {len(old)} entries published before have another state")
            elif len(now) * 2 < len(old):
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
