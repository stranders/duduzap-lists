# DuduZap lists

Small lists of known answers for DuduZap, an app for Android TV and Google TV. The app fetches them by itself,
at most once a day, so that a correction reaches every copy without an update of the app. They are the same
files for everybody.

## v1/not_channels.txt

Names that IPTV playlists list among their live TV channels but that are no live TV: a film or a series
playing on a loop, an event's slot that is empty outside the event, a radio station.

Each line is `key TAB letter`:

- the key is a place, a bar and the name written small without spaces or signs (`NL|smurfen`);
- the letter is `L` for a loop, `E` for an event's slot, `R` for a radio station.

Lines that begin with `#` say nothing. The last line is `# end`: a file without it is cut off and is not used.

Every entry was judged one by one. Only what is surely no live TV is listed; anything doubtful is left out.

## v1/shown_names.txt

Channels' names known one by one: the name to show where playlists misspell a channel's name or write it in a
way no rule can put right.

Each line is `key TAB name`:

- the key is the channel's place, a bar and the name as playlists write it, small without spaces or signs
  (`PL|cbsrrality`);
- the name is the channel's own name (`CBS Reality`), 60 letters at most.

An entry touches the channels of exactly that key and nothing else. Every entry was judged one by one against
the channel's own name in public sources; anything doubtful is left out.

## v1/known_logos-k<N>.txt

Channels' own logos, made once a week from [iptv-org's public channel database](https://github.com/iptv-org/database).

Each line is `key TAB logo TAB id`:

- the key is the channel's place, a bar and its name written small without spaces or signs (`GB|dave`);
- the logo is its address, written short for the two hosts most logos are on (`i:` and `u:`, `t:`), whole otherwise;
- the id is the channel's id in that database.

`<N>` is the number of the rules the keys are made by: a copy of the app reads only the list made by its own rules.

## v1/shared_names-k<N>.txt

Names that more than one channel of the same public database carries, made once a week with the logos above. One
entry a line: a name written small without spaces or signs (`fem`), or a place, a bar and such a name where it is a
part of another channel's name in that place (`FI|fem`). Where a name stands here, a channel abroad does not take a
logo by its name alone. The app reads it together with its own copy, never instead of it.

## v1/checked_logos-k<N>.txt

Logos of the list above that were looked at by eye. Each line is `key TAB address`, the address written as in the
list above, after `!` where it was found not the channel's logo of today, after `~` where it is the channel's but no
better than what its copies show, after `+` where it was added by hand. The app reads it together with its own copy;
a "found not" of either stands.

Both lists may hold the two lines `# off` and `# end` instead: every copy of the app then reads its own copy alone.

## v1/games.txt

The real games of the coming days, made several times a day from open data: NBA, NFL, MLB and WNBA from
[BALLDONTLIE](https://www.balldontlie.io), German leagues, Premier League, Eredivisie and UEFA cups from
[OpenLigaDB](https://www.openligadb.de) under the [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), Spain, Italy
and France from [openfootball](https://github.com/openfootball) (public domain). Each line is `league TAB start TAB team TAB
team TAB state`, the start in UTC, and the two scores where known. The rows taken from OpenLigaDB may be used under the same
licence.

## v1/sums.txt

Written when the page is published: each list's name and its SHA-256, so that a copy of the app fetches only the lists that
changed.

## Publishing

Every change is checked by `check.py` before it goes to the public page. A list that fails the check is not
published and the page keeps what it had.
