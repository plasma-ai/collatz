#!/usr/bin/env python3
"""Digest of the frozen program's per-cell E_0 and E_3, for comparison.

Loads the frozen evidence program with the repository harness standing in
for the package `tools`, computes its pair_moments on every cell at length
120 for both widths, and prints the SHA-256 of the lines "index u E_0 E_3",
in the format of grader_certificate.py. Also names the cut that opens each
width-5 cell whose record repeats the previous cell's.

Usage: nice -n 19 <checkout>/.venv/bin/python -I compare_frozen.py MAIN HARNESS
  MAIN     the frozen evidence/main.py
  HARNESS  the repository's tools/core/harness.py
"""

import hashlib
import importlib.util
import sys
from fractions import Fraction


def load(name: str, path: str):
    """Load a module from a file under the given name."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    """Print the digests."""
    load('tools', sys.argv[2])
    frozen = load('frozen_main', sys.argv[1])
    for width in (5, 8):
        data = frozen.cells(120, width)
        digest = hashlib.sha256()
        for index, (u, advances, caps, _) in enumerate(data):
            e0, e3 = frozen.pair_moments(advances, caps)
            digest.update(f'{index} {u} {e0} {e3}\n'.encode())
        print(f'R = {width}: frozen pair_moments on {len(data)} cells, sha256 = '
              f'{digest.hexdigest()}')
        if width == 5:
            for index in range(1, len(data)):
                if data[index][1:3] == data[index - 1][1:3]:
                    u = data[index][0]
                    times = [i for i in range(121)
                             if u * 3**i * Fraction(4, 5)
                             == 2 ** frozen.floor_log2(u * 3**i * Fraction(4, 5))]
                    print(f'R = 5: cell {index} repeats cell {index - 1}; '
                          f'it opens at the cap cut of time(s) {times}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
