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

## Publishing

Every change is checked by `check.py` before it goes to the public page. A list that fails the check is not
published and the page keeps what it had.
