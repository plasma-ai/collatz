#!/usr/bin/env python3
"""Run a Python script in this process, without writing bytecode, and time it.

Usage: run_timed.py <script> [arguments...]

The script runs as __main__ with the given arguments. Its exit status is
passed through, and the time spent inside the script (excluding interpreter
and uv start-up) is printed to stderr.
"""

import runpy
import sys
import time

sys.dont_write_bytecode = True


def main() -> int:
    path = sys.argv[1]
    sys.argv = [path] + sys.argv[2:]
    start = time.perf_counter()
    code = 0
    try:
        runpy.run_path(path, run_name="__main__")
    except SystemExit as exit_:
        code = exit_.code if isinstance(exit_.code, int) else 1
    elapsed = time.perf_counter() - start
    print(f"in-process time: {elapsed:.3f} s, exit status {code}", file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
