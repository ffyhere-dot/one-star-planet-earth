"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one line — the funniest one-star review of Planet Earth — to
/output/entry.txt (or ./output/entry.txt when run locally without a
sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (review voice, a concrete flaw of
# the planet, a turn, no weather/traffic/Monday grumble, no shock gag):
# 1. "One star for Earth. Would give zero if I could — checkout takes
#    nine months and there's no guest option."
# 2. "One star. Earth advertised itself as a blue planet; 70% of it is
#    water you can't even drink."
# 3. "One star for Earth. The product photos showed a lush blue marble;
#    mine arrived mostly desert with a broken thermostat."
# 4. "One star. Came with free oxygen, but breathable air is a premium
#    upgrade in most cities."
# 5. "One star for Earth. The landlord keeps raising the sea level and
#    never answers maintenance requests."
# 6. "One star. Earth calls itself 'all-inclusive' yet charges extra
#    for drinkable water, clean air, and a place to live."
# 7. "One star for Earth. The deluxe model comes with four seasons and
#    not one of them asked my permission."
# Winner: #1. It opens with the classic one-star-review line, names the
# planet outright, and its complaint is a concrete experience every
# reader has met — being born here, reframed as a nine-month checkout
# with no guest option. The turn lands on the last phrase and the joke
# still holds on a second read.
LINE = (
    "One star for Earth. Would give zero if I could \u2014 checkout "
    "takes nine months and there's no guest option."
)

MAX_CHARS = 159

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-159 characters, a single line, no extra
    # whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry.txt must be a single line", file=sys.stderr)
        return 1
    if written != written.strip():
        print("error: entry.txt has leading or trailing whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
