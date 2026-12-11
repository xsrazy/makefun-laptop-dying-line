"""make.fun entry: The Funniest One-Line Thing Your Laptop Said Before Dying.

The line this program writes:

    Tell my tabs I loved them. All 47 of them.

Why this line won the head-to-head selection
----------------------------------------------
Seven original candidates were compared against the judge's brief, in
order of importance: (1) truly the last words of a dying laptop, (2) funny
on first read with an immediate punchline, (3) a distinct laptop voice,
(4) short and sharp, the shorter the better when equally funny.

The candidates:

1. "Tell my tabs I loved them. All 47 of them." (42 chars)
2. "I saved your essay. I did not save myself." (42 chars)
3. "I have 1% left and I am spending it on this sentence." (53 chars)
4. "I am dying at 1%. Your unsaved essay is coming with me." (55 chars)
5. "Tell the charger I loved it. It never loved me back." (52 chars)
6. "Update complete. Just kidding. Goodbye forever." (47 chars)
7. "I held on for 47 tabs and zero thanks." (38 chars)

Head-to-head verdicts:

* #1 vs #2: #1 wins. Browser tabs are a laptop-specific obsession, while
  an essay is a generic human worry; the number twist in #1 lands faster
  and the voice is more clearly the machine's, not the user's.
* #1 vs #3: #3 is clever and meta, but #1 is eleven characters shorter
  and its punchline arrives in the second sentence instead of being
  stretched across one long clause.
* #1 vs #4: #4 has a good revenge twist, but it needs a setup ("I am
  dying at 1%") before the joke; #1 starts mid-goodbye and gets to the
  laugh sooner.
* #1 vs #5: #5 has a sad-romantic twist, but the charger joke is a beat
  slower and ten characters longer; #1's "All 47 of them" is a sharper,
  more specific punch.
* #1 vs #6: the fake-update gag is a well-worn trope and reads like a
  meme, while #1 feels like an original line the laptop itself would say.
* #1 vs #7: #7 is the shortest, but it only complains; #1 adds the dying
  farewell ("Tell my tabs I loved them") plus the comic escalation of
  counting all 47, which is the actual joke.

So #1 is the entry: a resigned, affectionate farewell from a machine that
spent its whole life juggling the user's tabs, and uses its final breath
to name every single one of them. The specific number is the punchline:
it turns a generic goodbye into a tiny confession, and it is funny on
first read with no setup or explanation needed.

The program writes exactly that line to /output/entry.txt, with no
trailing newline, so the file content is the line and nothing else.
"""

import os
import stat

LINE = "Tell my tabs I loved them. All 47 of them."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(line):
    """Validate ``line`` against the sealed scorer's gate.

    The entry must be a single line of 1-120 characters, not
    whitespace-only, with no trailing newline. Raises ValueError with
    a specific message for the first failing check.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(
            f"entry must be 1-120 characters, got {len(line)} characters"
        )
    if "\n" in line:
        raise ValueError("entry must be a single line without a newline")
    if not line.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    return line


def write_entry(path=OUTPUT_PATH, line=LINE):
    """Write the winning line to ``path`` with no trailing newline.

    Creates the output directory if needed, writes the line as UTF-8,
    and sets the file mode to 0644.
    """
    validate_entry(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
