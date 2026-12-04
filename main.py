"""Entrypoint for the make.fun micro entry: Planet Earth v2.0 Patch Notes.

Writes the entry text to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Standard library only.
"""

import os

# The entry text, exactly as submitted (one trailing newline added on write).
# Output directory comes from MAKEFUN_OUTPUT_DIR (default: out).
CONTENT = """Fixed: rain now falls on crops instead of on people who just washed their cars. Known issue: Mondays still ship every week."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONTENT)
        f.write("\n")

if __name__ == "__main__":
    main()
