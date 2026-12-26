#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Writes the bundled wordless picture (entry.png, 1024x1024) to
/output/entry.png. The image path is resolved relative to this
script, never the current working directory.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    destination = os.path.join("/output", "entry.png")
    if not os.path.isfile(source):
        raise FileNotFoundError(f"bundled picture missing: {source}")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
