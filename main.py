#!/usr/bin/env python3
"""Write a poem to entry.txt.

The poem is the last message never sent: a short, plain-text piece
about a draft message left unsent after a loved one's death.
"""

import os

POEM = """Your number is still in my contacts.
I typed your name today by accident
and the phone offered me your face,
the way it always does, as if you were
just busy, just asleep, just out of signal.

"Hey, you won't believe what happened—"
I got that far. Then I remembered:
the funeral, the rain, the earth, the fact
that no one answers from underneath it.

So the message sits there, unsent, unfinished,
a sentence with nowhere to land.
I never deleted it. Some nights I open it
just to read the first four words,
because for one line, before the remembering,
you are still the person I tell things to."""


def main():
    # Sealed scorer gate: entry.txt must be UTF-8 text of 1 to 1000 chars.
    if not 1 <= len(POEM) <= 1000:
        raise ValueError("poem must be 1 to 1000 characters, got %d" % len(POEM))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
