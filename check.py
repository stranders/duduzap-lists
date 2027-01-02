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
- tv_logos-k<N>.txt (D-472): the tv-logos collection's pictures. "@PLACE TAB folder TAB letters" heads a folder; then
  "file" (the key PLACE|file without its dashes) or "name TAB file"; no address stands in it. 1,000 keys at least, none
  twice; against the list published before no more than a tenth lost. OR the switch that takes the collection off every
  TV: the two lines "# off" and "# end" (an off after a list, and a list after an off, are both passed).
- shared_names-k<N>.txt (D-484): the names more than one channel of the public database carries, read by the app together
  with its own copy (never instead of it). Every entry is a name ("cnn") or "PLACE|name" on a line of its own, no tab;
  no address stands in it. 1,000 entries at least, none twice; against the list published before no more than a tenth
  lost. OR the off switch, as for tv_logos ("# off", "# end"): every TV then reads its own copy alone.
- checked_logos-k<N>.txt (D-484): the logos looked at by eye, read by the app together with its own copy (a "wrong" mark
  of either stands). Every entry is "key TAB address", the address after "!" (wrong), "~" (held), "+" (added) or none
  (right), written short or a whole https address; 100 entries at least, a key once; against the list published before
  no more than a tenth lost. OR the off switch, as for tv_logos.
- name_spelling.txt (D-489): a channel's name in its own spelling. Every entry is "letters TAB spelling [TAB places]":
  the letters are the spelling's own letters, figures, "+" and "&" in small letters without accents, the spelling 60
  letters at most, the places two to eight capital letters each with a space between (a
  country or a region of the app: ARAB, AFRICA, LATAM, EXYU); no address stands in it; 20 entries at
  least; not half of the entries published before are lost.
- judged_homes-k<N>.txt (D-514): the region lists' channels judged one country's own. Every entry is "PLACE|name TAB XX",
  the country two capital letters, or "PLACE|name TAB -": the key's answer taken back (read only by copies of the app
  that know it). A key once; 100 answers at least; against the list published before no more than a tenth lost.
- others_listings-k<N>.txt (D-514): guide IDs judged another channel's. Every entry is "PLACE|name TAB id", the id one
  word, or "PLACE|name TAB -" (the key's pairs taken back); a pair once; 100 pairs at least; no more than a tenth lost.
  And (D-660) "* TAB id TAB TAB words": an ID sellers fill in on every channel, its own channel's other names (none, or some
  with commas between), or "* TAB id TAB -" (taken back).
- own_listings-k<N>.txt (D-600): guide listings known to be a channel's own under another name. As others_listings.
- wrong_logo_files-k<N>.txt (D-514): logo files judged by eye to draw another channel. Every entry is "PLACE|name TAB
  file file ...", the files' names without a slash, or "PLACE|name TAB -" (taken back); a key may stand on two lines (its
  files are joined); 200 keys at least; no more than a tenth lost.
- game_channels-k<N>.txt (D-536): channels seen while a game was on that their guide named. Every entry is "PLACE|name TAB
  league TAB right", "wrong", "doubt" (right at other games, wrong at one), or "-" (taken back), and may end in "TAB 2026-12-26", the day it was last seen; "PLACE|name#1f0c93ab" is one copy of the channel alone; a channel or
  a copy once per league; no address; not half of the entries published before are lost.
- renames-k<N>.txt (D-688): channels that got another name, found each week by the public channel database and a free guide of
  their country. Every entry is "PLACE|name TAB name of today TAB logo TAB name before TAB 2025-09-04", the logo an address
  written short or a whole https address, or "-"; a key once; not half of the entries published before are lost.
- moved_listings-k<N>.txt (D-717): listings of the free guide files that got another ID, found each week by their letters or name
  and their programmes. Every entry is "ID before TAB ID of today TAB 2026-12-28", both as the guide files write them, no
  address; a pair once; not half of the entries published before are lost.
- film_origins.txt (D-791): films made from a book and films of a real person's life, from Wikidata, made each week. Every entry is "book" or
  "life" TAB name TAB year TAB how many Wikipedias know it; a film once per origin; no address; 2,000 and 300 at least; no more than
  a quarter of the entries published before are lost. And "gem" (films) and "gems" (series), known to some Wikipedias and not to most.
- official_films.txt, official_series.txt (D-799): every film and series with a public number, from Wikidata (CC0). Every entry is "number
  TAB languages it was made in TAB name TAB original title, "=" for the name TAB years TAB marks TAB marks", the marks short sums of its
  other names, three letters each; a number once; no address; 150,000 and 30,000 at least; no more than a tenth lost; 40 MB at most.
  official_films_new.txt, official_series_new.txt: the same for what is new since; may be empty.
- official_genres_films.txt, official_genres_series.txt (D-805): what kind of film each is, from Wikidata (CC0). The first line is "# genres"
  and their names; every entry is "number TAB genres as one number TAB keys", a key a short sum of a name and a year, six letters; a number
  once; 100,000 and 20,000 at least; no more than a tenth lost; 40 MB at most.
  official_genres_films_new.txt, official_genres_series_new.txt: the same for what is new or other since; may be empty.
- official_learned_films.txt, official_learned_series.txt (D-830): names of films and series that homes met, as the keys of the genre files. Every
  entry is "number TAB keys". The app does not read them; the job that makes the genre files does.
- official_posters_films.txt, official_posters_series.txt (D-837): which work a poster belongs to. Every entry is "number TAB keys", a key a short
  sum of the picture's file name, six letters; a number once; no address; no more than a tenth lost.
- official_local_LANGUAGE.txt (D-806): under which name a film or a series airs in another country, from Wikidata (CC0). Every entry is "key
  TAB f or s TAB years TAB number TAB English name (and another after a bar), or =", the key a short sum of the name in that language, six
  letters; sorted, as the app looks a name up in place; 300 at least; no more than a tenth lost; 40 MB at most.
- official_intros.txt (D-940): the sound of series' opening titles as the project's own TVs heard it, 32 bits for every 64 ms (no sound can be
  made of them): "key TAB seasons TAB print", the key a short sum of the series' number, six letters, the print in base64; or "key TAB = TAB
  key", another name of it. Sorted, as the app looks a series up in place; 20 at least; no more than a tenth lost.
- games.txt (D-528): the real games of the coming days, made anew several times a day from open data alone (who may be
  credited stands in its head). Its first line ends in "made 2026-12-22T19:52Z". Every entry is "league TAB start TAB team
  TAB team TAB state [TAB score TAB score] [TAB record TAB record]", the start in UTC, no more than three days before the
  list was made nor eleven after; the state scheduled, live, final or postponed; a record is what the team won and lost
  before the game, "22-8" or "8-5-1", never of a game that is over; a game once; no address; 5 games at least.
"""
import datetime
import os
import unicodedata
import re
import subprocess
import sys

MAX_BYTES = 4 * 1024 * 1024
END = "# end"
LETTERS = {"L", "E", "R"}
GAMES = "games"
# The parts of the app switched off for everybody: "off TAB name", nothing else; usually none.
SWITCHES = "switches"
SWITCH_NAMES = {"actor-photos"}
FEWEST_GAMES = 5
ORIGINS = "origins"
FEWEST_ORIGINS = {"book": 2_000, "life": 300}
# (Asked for only once the list has them: the job may have made it without.)
FEWEST_GEMS = {"gem": 8_000, "gems": 1_500}
OFFICIAL_FILE = re.compile(r"official_(films|series)(_new)?\.txt$")
OFFICIAL = "official"
GENRES_FILE = re.compile(r"official_genres_(films|series)(_new)?\.txt$")
GENRES = "genres"
LOCAL_FILE = re.compile(r"official_local_[a-z]{2}\.txt$")
LOCAL = "local names"
INTROS = "intros"
INTRO_LINE = re.compile(r"([A-Za-z0-9+/]{6})\t(?:=\t([A-Za-z0-9+/]{6})|(\d{1,4}(?:,\d{1,4})*)\t([A-Za-z0-9+/]{100,16000}))$")
LEARNED_FILE = re.compile(r"official_(?:learned|posters)_(films|series)\.txt$")
LEARNED = "learned names"
LEARNED_LOCAL = "learned names by language"
LEARNED_LOCAL_LINE = re.compile(r"([a-z]{2}\t[fs]\t\d{1,9})\t((?:!?[A-Za-z0-9+/]{6})+)(?:\t(\d{4})\t([^\t]+))?$")
LEARNED_LINE = re.compile(r"(\d{1,9})\t((?:[A-Za-z0-9+/]{6})+)$")
LOCAL_LINE = re.compile(r"([A-Za-z0-9+/]{6}\t[fs])\t(\d{4}(?:,\d{4}){0,2})\t(\d{1,9})\t([^\t]+)$")
FEWEST_LOCAL = 300
GENRES_LINE = re.compile(r"(\d{1,9})\t([1-9]\d{0,6})\t((?:[A-Za-z0-9+/]{6})*)$")
FEWEST_OFFICIAL = {"official_films.txt": 150_000, "official_series.txt": 30_000, "official_genres_films.txt": 100_000, "official_genres_series.txt": 20_000}
MOST_OFFICIAL = 40 * 1024 * 1024
OFFICIAL_LINE = re.compile(r"(\d{1,9})\t([a-z][a-z0-9,-]*)?\t([^\t]*)\t([^\t]*)\t((?:\d{4})(?:,\d{4})*)?\t((?:[A-Za-z0-9+/]{3})*)\t((?:[A-Za-z0-9+/]{3})*)$")
MADE = re.compile(r"# .* made (\d{4}-\d\d-\d\dT\d\d:\d\d)Z\n")
LEAGUE = re.compile(r"[a-z][a-z0-9]{1,19}$")
START = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:00Z$")
RECORD = re.compile(r"\d{1,3}-\d{1,3}(-\d{1,2})?$")
STATES = {"scheduled", "live", "final", "postponed"}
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
TV_FILE = re.compile(r"tv_logos-k\d+\.txt$")
SHARED_FILE = re.compile(r"shared_names-k\d+\.txt$")
FEWEST_SHARED = 1_000
SHARED_WORD = re.compile(r"[^\s\t]([^\t]*[^\s\t])?$")
MARKS_FILE = re.compile(r"checked_logos-k\d+\.txt$")
FEWEST_MARKS = 100
FEWEST_TV = 1_000
# (A place may be "4K" or "F1"; a folder may lie three deep: "united-states/us-local/cw".)
TV_HEAD = re.compile(r"@[A-Z0-9]{2,8}\t[a-z0-9-]+(/[a-z0-9-]+){0,2}\t[a-z]{2,3}$")
TV_WORD = re.compile(r"[^\s/\\#@]+$")
OFF = "# off"
NOT, NAMES, LOGO, HOMES, WIDE, CHANNELS, TV, SHARED, MARKS, SPELL = "not", "names", "logos", "homes", "wide", "channels", "tv", "shared", "marks", "spell"
FEWEST_SPELL = 20
JUDGED_FILE = re.compile(r"judged_homes-k\d+\.txt$")
OTHERS_FILE = re.compile(r"(?:others_listings|own_listings)-k\d+\.txt$")
WRONG_FILE = re.compile(r"wrong_logo_files-k\d+\.txt$")
JUDGED, OTHERS, WRONG = "judged", "others", "wrong"
SEEN_FILE = re.compile(r"game_channels-k\d+\.txt$")
SEEN = "seen"
RENAMES_FILE = re.compile(r"renames-k\d+\.txt$")
RENAMES = "renames"
MOVED_FILE = re.compile(r"moved_listings-k\d+\.txt$")
MOVED = "moved"
SEEN_KEY = re.compile(r"[A-Z0-9]{2,8}\|[^#\s]([^#\t]*[^#\s])?(#[0-9a-f]{8})?$")
SEEN_DAY = re.compile(r"20\d\d-[01]\d-[0-3]\d$")
SEEN_ANSWERS = {"right", "wrong", "doubt", "-"}
TAKEN_BACK = "-"
FEWEST_JUDGED, FEWEST_OTHERS, FEWEST_WRONG = 100, 100, 200
ID_WORD = re.compile(r"[^\s/\\]+$")
# A guide listing's ID may hold a slash or a space ("bbc.three./.cbbc.ch"), never an address.
LISTING_ID = re.compile(r"(?!.*(?://|\\|www\.))\S(?:[^\t]*\S)?$")
FILE_WORDS = re.compile(r"[^\s/\\]+( [^\s/\\]+)*$")
PLACES = re.compile(r"[A-Z]{2,8}( [A-Z]{2,8})*$")


def letters_of(s):
    """The app's NameSpelling.lettersOf: letters, figures, '+' and '&', accents dropped, small."""
    plain = s if s.isascii() else unicodedata.normalize("NFD", s)
    return "".join(c.lower() for c in plain if unicodedata.category(c) != "Mn" and (c.isalnum() or c in "+&"))


def kind_of(name):
    if name == "not_channels.txt":
        return NOT
    if name == "games.txt":
        return GAMES
    if name == "switches.txt":
        return SWITCHES
    if name == "film_origins.txt":
        return ORIGINS
    if OFFICIAL_FILE.match(name):
        return OFFICIAL
    if GENRES_FILE.match(name):
        return GENRES
    if LOCAL_FILE.match(name):
        return LOCAL
    if name == "official_intros.txt":
        return INTROS
    if name == "official_learned_local.txt":
        return LEARNED_LOCAL
    if LEARNED_FILE.match(name):
        return LEARNED
    if name == "shown_names.txt":
        return NAMES
    if name == "name_spelling.txt":
        return SPELL
    if HOMES_FILE.match(name):
        return HOMES
    if WIDE_FILE.match(name):
        return WIDE
    if CHANNELS_FILE.match(name):
        return CHANNELS
    if TV_FILE.match(name):
        return TV
    if SHARED_FILE.match(name):
        return SHARED
    if MARKS_FILE.match(name):
        return MARKS
    if JUDGED_FILE.match(name):
        return JUDGED
    if OTHERS_FILE.match(name):
        return OTHERS
    if WRONG_FILE.match(name):
        return WRONG
    if RENAMES_FILE.match(name):
        return RENAMES
    if MOVED_FILE.match(name):
        return MOVED
    if SEEN_FILE.match(name):
        return SEEN
    return LOGO if LOGOS.match(name) else None


def game_lines(text):
    """The real games: "league|start|team|team" -> state and score, the faults found."""
    out = {}
    head = MADE.match(text)
    if not head:
        return out, ["the first line does not say when it was made"]
    made = datetime.datetime.strptime(head[1], "%Y-%m-%dT%H:%M")
    faults = []
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        teams = p[2:4]
        # (The two records are the last, if any: taken off, what is left is as it was before there were any.)
        if len(p) >= 7 and p[4] in ("scheduled", "live") and all(RECORD.match(r) for r in p[-2:]):
            p = p[:-2]
        ok = len(p) in (5, 7) and LEAGUE.match(p[0]) and START.match(p[1]) and all(t and t == t.strip() and len(t) <= LONGEST_NAME for t in teams) \
            and teams[0] != teams[1] and p[4] in STATES and all(re.fullmatch(r"\d{1,3}", s) for s in p[5:]) and (len(p) == 5 or p[4] != "scheduled")
        if not ok:
            faults.append(f"line {n}: not 'league TAB start TAB team TAB team TAB state [TAB score TAB score]'")
            continue
        try:
            away = datetime.datetime.strptime(p[1], "%Y-%m-%dT%H:%M:00Z") - made
        except ValueError:
            faults.append(f"line {n}: no such day")
            continue
        if not datetime.timedelta(days=-3) <= away <= datetime.timedelta(days=11):
            faults.append(f"line {n}: a game too far from the day the list was made")
            continue
        key = "|".join(p[:4])
        if key in out:
            faults.append(f"line {n}: the game stands twice")
            continue
        out[key] = "|".join(p[4:])
    return out, faults


def entries(text, kind):
    if kind == SWITCHES:
        out, faults = {}, []
        for n, line in enumerate(text.splitlines(), 1):
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) != 2 or parts[0] != "off" or parts[1] not in SWITCH_NAMES:
                faults.append(f"line {n}: not 'off TAB name' of a part the app knows")
            else:
                out[parts[1]] = "off"
        return out, faults
    if kind == GAMES:
        return game_lines(text)
    if kind == GENRES:
        out, faults = {}, []
        lines = text.split("\n")
        if not re.fullmatch(r"# genres [a-z]+(,[a-z]+[0-9]?){9,}", lines[0]):
            faults.append("the first line does not name the genres")
        for n, line in enumerate(lines, 1):
            if not line or line.startswith("#"):
                continue
            m = GENRES_LINE.match(line)
            if not m:
                faults.append(f"line {n}: not 'number TAB genres TAB keys'")
            elif m[1] in out:
                faults.append(f"line {n}: the number stands twice")
            else:
                out[m[1]] = ""
        return out, faults
    if kind == LEARNED:
        out, faults = {}, []
        for n, line in enumerate(text.split("\n"), 1):
            if not line or line.startswith("#"):
                continue
            m = LEARNED_LINE.match(line)
            if not m:
                faults.append(f"line {n}: not 'number TAB keys'")
            elif m[1] in out:
                faults.append(f"line {n}: the number stands twice")
            else:
                out[m[1]] = m[2]
        return out, faults
    if kind == LEARNED_LOCAL:
        out, faults = {}, []
        for n, line in enumerate(text.split("\n"), 1):
            if not line or line.startswith("#"):
                continue
            m = LEARNED_LOCAL_LINE.match(line)
            if not m:
                faults.append(f"line {n}: not 'language TAB f or s TAB number TAB keys'")
            elif m[1] in out:
                faults.append(f"line {n}: the work stands twice")
            else:
                out[m[1]] = m[2]
        return out, faults
    if kind == INTROS:
        out, faults, last, leads = {}, [], "", {}
        for n, line in enumerate(text.split("\n"), 1):
            if not line or line.startswith("#"):
                continue
            m = INTRO_LINE.match(line)
            size = len(m[4]) * 6 // 8 if m and m[4] else 0
            if not m or size and size != size * 8 // 33 * 4 + (size * 8 // 33 + 7) // 8:
                faults.append(f"line {n}: not 'key TAB seasons TAB print' or 'key TAB = TAB key'")
            elif line < last:
                faults.append(f"line {n}: not sorted")
            elif m[2]:
                leads[m[1]] = m[2]
            else:
                out.update({f"{m[1]}\t{x}": "" for x in m[3].split(",")})
            last = line
        there = {k.split("\t")[0] for k in out}
        faults += [f"{k}: leads to {x}, which is not there" for k, x in leads.items() if x not in there]
        return out, faults
    if kind == LOCAL:
        out, faults, last = {}, [], ""
        for n, line in enumerate(text.split("\n"), 1):
            if not line or line.startswith("#"):
                continue
            m = LOCAL_LINE.match(line)
            if not m:
                faults.append(f"line {n}: not 'key TAB f or s TAB years TAB number TAB name'")
            elif line < last:
                faults.append(f"line {n}: not sorted")
            else:
                out[m[1] + "\t" + m[3]] = ""
            last = line
        return out, faults
    if kind == OFFICIAL:
        out, faults = {}, []
        for n, line in enumerate(text.split("\n"), 1):
            if not line or line.startswith("#"):
                continue
            m = OFFICIAL_LINE.match(line)
            if not m or not (m[3] or m[4]) or any(ord(ch) < 32 for ch in m[3] + m[4]):
                faults.append(f"line {n}: not 'number TAB languages TAB name TAB title TAB years TAB marks TAB marks'")
            elif m[1] in out:
                faults.append(f"line {n}: the number stands twice")
            else:
                out[m[1]] = ""
        return out, faults
    if kind == ORIGINS:
        out, faults = {}, []
        for n, line in enumerate(text.splitlines(), 1):
            if not line.strip() or line.startswith("#"):
                continue
            p = line.split("\t")
            if len(p) != 4 or p[0] not in FEWEST_ORIGINS and p[0] not in FEWEST_GEMS or not p[1].strip() or p[1] != p[1].strip() or len(p[1]) > 250 \
                    or any(ord(ch) < 32 for ch in p[1]) or not re.fullmatch(r"(18|19|20)\d\d", p[2]) or not re.fullmatch(r"\d{1,3}", p[3]):
                faults.append(f"line {n}: not 'origin TAB name TAB year TAB count'")
            elif "\t".join(p[:3]) in out:
                faults.append(f"line {n}: the film stands twice")
            else:
                out["\t".join(p[:3])] = p[3]
        gems = FEWEST_GEMS if any(k.startswith("gem") for k in out) else {}
        for origin, least in {**FEWEST_ORIGINS, **gems}.items():
            have = sum(k.startswith(origin + "\t") for k in out)
            if have < least:
                faults.append(f"{have} films of '{origin}' where {least} are the least")
        return out, faults
    if kind == TV:
        return tv_lines(text)
    # (D-484: the shared names and the looks have the tv-logos list's off switch too, and no entry may stand beside it.)
    if kind in (SHARED, MARKS) and is_off(text):
        bad = any(line.strip() and not line.startswith("#") for line in text.split("\n"))
        return {}, (["an entry beside the off switch"] if bad else [])
    if kind == SHARED:
        return shared_lines(text)
    out = {}
    faults = []
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        key = parts[0]
        if kind == SPELL:
            ok = len(parts) in (2, 3) and parts[0] and parts[1] and parts[1] == parts[1].strip() and len(parts[1]) <= LONGEST_NAME \
                and not any(ord(c) < 32 for c in parts[1]) and letters_of(parts[1]) == parts[0] \
                and (len(parts) == 2 or PLACES.match(parts[2]))
            if not ok:
                faults.append(f"line {n}: not 'letters TAB spelling [TAB places]' with the spelling's own letters")
                continue
            key = parts[0] + ("\t" + parts[2] if len(parts) == 3 else "")
            if key in out:
                faults.append(f"line {n}: the letters stand twice for the same places")
                continue
            out[key] = parts[1]
            continue
        if kind == CHANNELS:
            faults += channel_line(n, parts, out)
            continue
        if kind == OTHERS and key == "*":
            words = parts[3].split(",") if len(parts) == 4 and parts[3] else []
            ok = len(parts) in (3, 4) and LISTING_ID.match(parts[1]) and (parts[2] == TAKEN_BACK if len(parts) == 3 else parts[2] == "") \
                and all(w and w == w.strip() and len(w) <= LONGEST_NAME and LISTING_ID.match(w) for w in words)
            if not ok:
                faults.append(f"line {n}: not '* TAB id TAB TAB words' or '* TAB id TAB -'")
                continue
            if key + "\t" + parts[1] in out:
                faults.append(f"line {n}: the ID stands twice")
                continue
            out[key + "\t" + parts[1]] = parts[-1]
            continue
        if kind == MOVED:
            if len(parts) != 3 or not LISTING_ID.match(key) or not LISTING_ID.match(parts[1]) or key == parts[1] or not SEEN_DAY.match(parts[2]):
                faults.append(f"line {n}: not 'ID before TAB ID of today TAB day'")
            elif key + "\t" + parts[1] in out:
                faults.append(f"line {n}: the pair stands twice")
            else:
                out[key + "\t" + parts[1]] = parts[2]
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
        elif kind == MARKS:
            address = parts[1][1:] if len(parts) == 2 and parts[1][:1] in ("!", "~", "+") else (parts[1] if len(parts) == 2 else "")
            if not address.startswith(SHORT) or " " in address:
                faults.append(f"line {n}: not 'key TAB address'")
                continue
        elif kind == WIDE:
            if len(parts) != 2 or not COUNTRIES.match(parts[1]):
                faults.append(f"line {n}: not 'REGION|name TAB countries'")
                continue
        elif kind == JUDGED:
            if len(parts) != 2 or not (STATE.match(parts[1]) or parts[1] == TAKEN_BACK):
                faults.append(f"line {n}: not 'PLACE|name TAB country' or 'PLACE|name TAB -'")
                continue
        elif kind == OTHERS:
            if len(parts) != 2 or not LISTING_ID.match(parts[1]):
                faults.append(f"line {n}: not 'PLACE|name TAB id' or 'PLACE|name TAB -'")
                continue
            # (A key's pairs are one entry each; a key taken back and given pairs again after it is fine.)
            key = key + "\t" + parts[1]
        elif kind == SEEN:
            if len(parts) not in (3, 4) or len(parts) == 4 and not SEEN_DAY.match(parts[3]) or not SEEN_KEY.match(key) or not LEAGUE.match(parts[1]) or parts[2] not in SEEN_ANSWERS:
                faults.append(f"line {n}: not 'PLACE|name[#copy] TAB league TAB right, wrong, doubt or -'")
                continue
            key = key + "\t" + parts[1]
            if key in out:
                faults.append(f"line {n}: the key stands twice for the same league")
                continue
            out[key] = parts[2]
            continue
        elif kind == RENAMES:
            if len(parts) != 5 or not SEEN_KEY.match(key) or not all(p and p == p.strip() and len(p) <= LONGEST_NAME and "://" not in p for p in (parts[1], parts[3])) \
                    or not (parts[2] == "-" or parts[2].startswith(SHORT) and " " not in parts[2]) or not (parts[4] == "-" or SEEN_DAY.match(parts[4])):
                faults.append(f"line {n}: not 'PLACE|name TAB name of today TAB logo or - TAB name before TAB day or -'")
                continue
        elif kind == WRONG:
            if len(parts) != 2 or not FILE_WORDS.match(parts[1]):
                faults.append(f"line {n}: not 'PLACE|name TAB files' or 'PLACE|name TAB -'")
                continue
            # (The made list's and the hand answers' lines of one key: its files joined, as the app reads them.)
            if key in out:
                out[key] = " ".join(sorted(set(out[key].split(" ")) | set(parts[1].split(" "))))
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


def shared_lines(text):
    """The shared names (D-484): name -> name, the faults found."""
    out = {}
    faults = []
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        if "\t" in line or not SHARED_WORD.match(line) or "://" in line or (line.count("|") > 1) or line.startswith("|") or line.endswith("|"):
            faults.append(f"line {n}: not a name or 'PLACE|name'")
            continue
        if line in out:
            faults.append(f"line {n}: the name stands twice")
            continue
        out[line] = line
    return out, faults


def is_off(text):
    """The tv-logos switch (D-472): a line "# off"."""
    return any(line.strip() == OFF for line in text.split("\n"))


def tv_lines(text):
    """The tv-logos list's keys (key -> folder/file), the faults found; the off switch has none, and no entry may stand beside it."""
    out = {}
    faults = []
    if is_off(text):
        if any(line.strip() and not line.startswith("#") for line in text.split("\n")):
            faults.append("an entry beside the off switch")
        return out, faults
    head = None
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        if line.startswith("@"):
            head = line[1:].split("\t") if TV_HEAD.match(line) else None
            if head is None:
                faults.append(f"line {n}: not '@PLACE TAB folder TAB letters'")
            continue
        parts = line.split("\t")
        if head is None or len(parts) > 2 or not all(p and p == p.strip() and TV_WORD.match(p.replace(" ", "x") if i < len(parts) - 1 else p) for i, p in enumerate(parts)):
            faults.append(f"line {n}: not 'file' or 'name TAB file' under a head")
            continue
        key = f"{head[0]}|" + (parts[0] if len(parts) == 2 else parts[0].replace("-", ""))
        if key in out:
            faults.append(f"line {n}: the key stands twice")
            continue
        out[key] = f"{head[1]}/{parts[-1]}-{head[2]}.png"
    return out, faults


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
        if len(raw) > (MOST_OFFICIAL if kind in (OFFICIAL, GENRES, LOCAL, INTROS) else MAX_BYTES):
            faults.append("larger than it may be")
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            print(f"{path}: not UTF-8")
            bad = True
            continue
        if "\r" in text:
            faults.append("carriage returns")
        if not ("\n" + text.rstrip()).endswith("\n" + END):
            faults.append(f"the last line is not '{END}'")
        if kind not in (LOGO, CHANNELS, MARKS, RENAMES) and "://" in text:
            faults.append("an address stands in it")
        now, more = entries(text, kind)
        faults += more[:20]
        # (The tv-logos switch, D-472: no entry, and no loss to count against the list before it, nor a list's after it.)
        off = kind in (TV, SHARED, MARKS) and is_off(text)
        if not now and not off and kind != SWITCHES and not name.endswith("_new.txt"):
            faults.append("no entry")
        if kind == TV and not off and len(now) < FEWEST_TV:
            faults.append(f"{len(now)} keys where {FEWEST_TV} are the least")
        if kind == LOGO and len(now) < FEWEST_LOGOS:
            faults.append(f"{len(now)} entries where {FEWEST_LOGOS} are the least")
        if kind == CHANNELS and len(now) < FEWEST_CHANNELS:
            faults.append(f"{len(now)} keys where {FEWEST_CHANNELS} are the least")
        if kind == SPELL and len(now) < FEWEST_SPELL:
            faults.append(f"{len(now)} entries where {FEWEST_SPELL} are the least")
        if kind == SHARED and not off and len(now) < FEWEST_SHARED:
            faults.append(f"{len(now)} entries where {FEWEST_SHARED} are the least")
        if kind == MARKS and not off and len(now) < FEWEST_MARKS:
            faults.append(f"{len(now)} entries where {FEWEST_MARKS} are the least")
        if kind in (HOMES, WIDE) and len(now) < FEWEST_REGION:
            faults.append(f"{len(now)} entries where {FEWEST_REGION} are the least")
        fewest = {JUDGED: FEWEST_JUDGED, OTHERS: FEWEST_OTHERS, WRONG: FEWEST_WRONG}.get(kind)
        if fewest is not None:
            answers = sum(1 for k, v in now.items() if v != TAKEN_BACK and not k.endswith("\t" + TAKEN_BACK))
            if answers < fewest:
                faults.append(f"{answers} answers where {fewest} are the least")
        if kind == INTROS and len(now) < 20:
            faults.append(f"{len(now)} seasons where 20 are the least")
        if kind == LOCAL and len(now) < FEWEST_LOCAL:
            faults.append(f"{len(now)} entries where {FEWEST_LOCAL} are the least")
        if len(now) < FEWEST_OFFICIAL.get(name, 0):
            faults.append(f"{len(now)} works where {FEWEST_OFFICIAL[name]} are the least")
        if kind == GAMES and len(now) < FEWEST_GAMES:
            faults.append(f"{len(now)} games where {FEWEST_GAMES} are the least")
        # (The games change by the day: how many stood in the list before says nothing.)
        old = None if kind in (GAMES, SWITCHES) or name.endswith("_new.txt") else before(path, kind)
        if old and not off:
            lost = sum(1 for k in old if k not in now)
            other = sum(1 for k in old if k in now and now[k] != old[k])
            if kind == LOGO:
                if lost * 10 > len(old):
                    faults.append(f"{lost} of the {len(old)} entries published before are gone")
                if other * 5 > len(old):
                    faults.append(f"{other} of the {len(old)} entries published before have another logo")
            elif kind in (HOMES, WIDE, CHANNELS, TV, SHARED, MARKS, JUDGED, OTHERS, WRONG, OFFICIAL, GENRES, LOCAL, LEARNED, LEARNED_LOCAL, INTROS):
                if lost * 10 > len(old):
                    faults.append(f"{lost} of the {len(old)} entries published before are gone")
                if kind == HOMES and other * 10 > len(old):
                    faults.append(f"{other} of the {len(old)} entries published before have another state")
            elif kind == ORIGINS and lost * 4 > len(old):
                faults.append(f"{lost} of the {len(old)} entries published before are gone")
            elif len(now) * 2 < len(old):
                faults.append(f"{len(now)} entries where {len(old)} were published before")
        if faults:
            bad = True
            for f in faults:
                print(f"{path}: {f}")
        else:
            was = "" if old is None else f" ({len(old)} before)"
            print(f"{path}: " + ("the off switch: every TV reads its own copy alone" if off else f"{len(now)} entries{was}") + ", whole")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
