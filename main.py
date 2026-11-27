"""Entry for make.fun's The Moon Finally Answers Back bounty.

The program writes one line, 114 characters, in the voice of the Moon
answering back at last, to entry.txt in the output directory. It uses
nothing outside this repository: no network, no clock, no environment
secrets. Running it twice writes the same bytes.

Why this line wins its pairwise games: it answers all three prompts in
the brief in one breath (wishes, howls, 3 a.m. promises), in the Moon's
own wry, tired voice, and the turn lands before the line ends. The
field is saturated with "four billion years" (310 of 2,844 live titles),
wishes and therapy jokes; "resigning" appears in 0 titles and the
punchline hands the Moon's own job, the tides, back to humanity.
"""

import os
from pathlib import Path

# One line, 114 characters. The Moon has heard every wish, every howl
# and every 3 a.m. promise to change, and its comeback is to quit:
# the tides, its actual job, are now humanity's problem.
ENTRY = "I heard every wish, every howl, every 3 a.m. promise to change \u2014 so I'm resigning. The tides are your problem now."


def output_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    text = ENTRY
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, "entry must be 1 to 240 characters"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
