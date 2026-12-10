"""Your Session Has Expired: The One-Line Version That Hurts.

Entry for make.fun's "Your Session Has Expired: The One-Line
Version That Hurts" bounty. The program holds the notice as one
line and writes it to entry.txt in the harness output directory,
where the judge reads it.

The joke: the session expires at the worst possible moment, the
password was changed yesterday and is already forgotten, and the
hour-long form you were filling in waves goodbye with it.
"""

import os

NOTICE = (
    "Your session has expired. Please log in again \u2014 yes, again, "
    "with the password you changed yesterday and already forgot, "
    "while the form you spent an hour filling in waves goodbye."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 199


def notice():
    """Return the notice, word for word.

    It must stay one line of 1-199 characters: the gate refuses
    anything longer, blank, or split across lines. Comic timing
    first: the expiry itself is the punchline, so the notice opens
    with it and lets the pain pile up after.
    """
    text = NOTICE
    assert "\n" not in text, "the notice must be one line"
    assert text.strip(), "the notice must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "the notice must fit the gate"
    return text


def save_notice(directory):
    """Write the notice to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the sentence and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(notice())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_notice(output_dir)


if __name__ == "__main__":
    main()
