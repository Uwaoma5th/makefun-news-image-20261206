#!/usr/bin/env python3
"""News-image entry for the Dec 6 2026 make.fun bounty.

The program ships the front page it was built with: it takes the
bundled picture (news.png, sitting next to this file) and places an
exact copy at /output/entry.png, the path the bounty harness reads.
Only the Python standard library is used, nothing is downloaded, and
the same input always produces the same output bytes.
"""

from pathlib import Path
import shutil


def main():
    here = Path(__file__).resolve().parent
    picture = here / "news.png"
    target_dir = Path("/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.png"
    shutil.copyfile(picture, destination)
    size = destination.stat().st_size
    print(f"entry written to {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
