#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one pitch line that sells ice to a penguin to
/output/entry.txt. The pitch was written against the judge's
brief in order: it plainly pitches ice to a penguin, the laugh
arrives on the first read (a proposal that melts before the
colony can gossip), the penguin gets a real reason to want
the ice (penguins court with pebbles; ice is the upgrade), the
angle sidesteps the snow, cold and fish jokes, and the 199
characters are spent on a clean setup and a sharp turn.
"""

import os

ENTRY = (
    "Skip the pebble: propose with ice \u2014 it sparkles, it proves "
    "you showed up, and if she says no it melts before the colony "
    "can gossip."
)


def main() -> None:
    # Gate: 1-199 characters, not only white space. The program
    # fails loudly rather than writing an entry the sealed
    # scorer would refuse: a silent bad write would score zero
    # with no chance to fix it after the run. The length is
    # counted in characters, not bytes, because the gate is
    # stated in characters (the em dash is one character).
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.strip() != ""
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert all(ord(c) >= 32 for c in ENTRY), "no control characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write to a sibling temp file first, then rename into place:
    # the grader only ever sees a complete entry.txt, never a
    # half-written one if the run is cut short mid-write.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    # The grader collects outputs as another user, so the file must
    # stay readable by everyone: mode 0644, never the 0600 that a
    # temp-file helper would leave behind. Set it before the rename
    # so the visible file is never briefly unreadable.
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
