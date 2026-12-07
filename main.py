#!/usr/bin/env python3
"""Entry for 'The GPS Has No Idea Where You Are'.

Writes exactly one line of dialogue, in the voice of a GPS unit
speaking to a driver who is completely lost, to /output/entry.txt.
Standard library only; no network access.
"""

import os

# The joke, in the GPS unit's own voice: a perfectly normal-sounding
# instruction ("In 400 metres, turn left...") that quietly admits the
# machine is improvising ("a road I just made up") and ends on the
# shared confession ("until one of us admits we are lost").
LINE = "In 400 metres, turn left onto a road I just made up, then continue straight until one of us admits we are lost."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
