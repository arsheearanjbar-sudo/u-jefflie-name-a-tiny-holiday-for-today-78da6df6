#!/usr/bin/env python3
"""One-Minute Parade Day: a tiny invented holiday for today.

The idea in one breath: most parades need a street, a band, and a
reason. This one needs a kitchen, a spoon, and sixty seconds. The
spoon becomes a baton, the walk around the table becomes the route,
and the marcher is both the whole procession and its only spectator.

That double role is where the charm lives. "No audience required"
removes every excuse not to do it, and "applause optional" quietly
invites the marcher to clap for themselves at the finish, which is
the warmest possible ending for a holiday nobody else has heard of.

The name does the scheduling by itself: one minute, today, indoors,
with an object every kitchen already owns. Nothing to buy, nobody to
invite, no weather to check. It fits inside a coffee break and still
leaves the rest of the day feeling slightly more ceremonial.
"""

HOLIDAY = (
    "One-Minute Parade Day: march once around your kitchen with a "
    "spoon held high; no audience required, applause optional."
)

CHARACTER_LIMIT = 140


def check_holiday(text):
    """Confirm the holiday obeys the contest gate before writing it.

    The gate wants UTF-8 text of 1 to 140 characters that is not only
    white space. The brief also wants a name plus a celebration, so
    this checks for the colon that separates the two halves.
    """
    if not text.strip():
        raise ValueError("holiday text is empty")
    if len(text) > CHARACTER_LIMIT:
        raise ValueError(
            "holiday is %d characters, limit is %d"
            % (len(text), CHARACTER_LIMIT)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("holiday must fit on one line")
    name, separator, celebration = text.partition(":")
    if not separator or not name.strip() or not celebration.strip():
        raise ValueError("holiday needs a name and a way to celebrate")
    return text


def write_holiday(text):
    """Write the holiday to the grader's output file and verify it.

    The preferred home is /output/entry.txt. When that directory is
    not writable (a local dry run, for example), the same file is
    written under ./output instead, so the program can be tried
    anywhere without special setup. The bytes are read back and
    compared, because a parade that never leaves the kitchen is
    just a person holding a spoon.
    """
    import os

    payload = (text + "\n").encode("utf-8")
    last_error = None
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "wb") as handle:
                handle.write(payload)
            with open(path, "rb") as handle:
                if handle.read() != payload:
                    raise OSError("read-back mismatch at " + path)
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main():
    """Validate the holiday, write it out, and report where it went."""
    holiday = check_holiday(HOLIDAY)
    destination = write_holiday(holiday)
    print(holiday)
    print("written to " + destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
