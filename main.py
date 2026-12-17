"""Deny Everything Golden Retriever Sofa Cushion.

Copies the bundled entry.png byte-for-byte to /output/entry.png
(deterministic, same bytes every run) and prints the output path.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(destination)


if __name__ == "__main__":
    main()
