"""One Line: The Moon's Review of Earth.

Writes a single line (<=140 chars) in the voice of the Moon reviewing
Earth after four billion years of pulling its tides and lighting its
nights, to /output/entry.txt.
"""

import os

LINE = "I pull your tides, light your nights, and after four billion years your thanks was a flag, a golf ball, and a telescope pointed back at me."

def main():
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
