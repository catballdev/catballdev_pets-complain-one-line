#!/usr/bin/env python3
"""Write the single-line entry into the grader output directory.

This script reads the file `line.txt` located next to this script and writes
its exact bytes to `entry.txt` inside the directory indicated by the
MAKEFUN_OUTPUT_DIR environment variable (or /output if unset). The output file
is created with mode 0644 so it is world-readable. The program is
deterministic and uses only the standard library.
"""

from pathlib import Path
import os

def main() -> None:
    # Read the single-line entry from the file next to this script.
    src = Path(__file__).resolve().parent / "line.txt"
    # Use bytes to preserve exact file content (including newline).
    data = src.read_bytes()

    # Determine output directory from env, defaulting to /output.
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)

    # Write entry.txt with exact bytes and make it world-readable.
    target = outdir / "entry.txt"
    target.write_bytes(data)
    target.chmod(0o644)


if __name__ == "__main__":
    main()
