#!/usr/bin/env python3
"""Saltline Cartographer: a four-line game pitch for The Hundred-Play Pitch Jam.

The program writes exactly four lines to /output/entry.txt:
a name, a one-sentence hook, the core loop of the first 30 seconds,
and why every run plays differently. Deterministic, stdlib only.
"""

import os

LINES = [
    "Name: Saltline Cartographer",
    "Hook: You redraw a drowning island's map at every low tide, and the map you draw becomes the ground your little surveyor walks.",
    "Core loop: In the first 30 seconds you trace three safe paths across the wet sand with one finger, then hold your breath as your surveyor sprints them while the tide creeps in behind her.",
    "Why replay: Every tide deals a new island shape with fresh sinkholes and stranded treasures, and the brass bell-buoy you lost only surfaces on certain tides, so you come back one more tide to find it.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    if not (1 <= len(text) <= 800):
        raise SystemExit(f"entry is {len(text)} characters, must be 1-800")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
