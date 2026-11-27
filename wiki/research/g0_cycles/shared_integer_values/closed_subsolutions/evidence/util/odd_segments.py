"""Construct odd-endpoint expansion segments with contracting affine multiplier.

This is a bounded constructor, not a classification theorem.
"""
from .common import ASSETS, OUTPUT, require
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent

def main():
    found = []
    for n in range(3, 10001, 2):
        x = n
        q = 1
        p = 1
        values = []
        e = []
        while x != 1:
            values.append(x)
            z = 3 * x + 1
            v = (z & -z).bit_length() - 1
            e.append(v)
            x = z >> v
            q <<= v
            p *= 3
            if q > p and x >= n:
                found.append(dict(n=n, endpoint=x, e=e.copy(), values=values.copy(), K=len(e), E=sum(e)))
            if len(values) > 1000:
                raise ValueError('search cap exhausted; coverage incomplete')
    require(len(found) == 148, 'failed exact check: len(found) == 148')
    (OUTPUT / 'paradox.json').write_text(json.dumps(found, indent=2) + '\n')
    print('Exact odd-endpoint segments:', len(found))
if __name__ == '__main__':
    main()
