#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt."""
from pathlib import Path
ENTRY = "Four billion years I pulled your tides, and you repaid me by naming my dark side after cheese and leaving footprints like graffiti."
def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
