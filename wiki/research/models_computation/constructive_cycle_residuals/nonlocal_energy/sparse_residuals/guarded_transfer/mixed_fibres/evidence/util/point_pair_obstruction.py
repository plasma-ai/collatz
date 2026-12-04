"""Check the entire finite group for the retained unbounded point obstruction."""

import json
import os

from common import HERE, require
from mixed_family import group_orbit


def main():
    print(f'pid {os.getpid()}', flush=True)
    H = 4670029
    require(
        'exact factorization and exponent bounds',
        H == 7 * 13 * 19 * 37 * 73 and pow(2, 36, H) == pow(3, 36, H) == 1,
    )
    orbit = group_orbit(5, H)
    residues = {h % H for h in orbit}
    rectangle = {
        5 * pow(2, r, H) * pow(3, s, H) % H for r in range(36) for s in range(36)
    }
    require(
        'two complete group enumerations',
        residues == rectangle and len(residues) == 1296,
    )
    odd = sorted(h if h % 2 else h + H for h in residues)
    require('unique odd lifts', len(set(odd)) == 1296 and all(h % 2 for h in odd))
    single = min(min(h, 2 * H - h) for h in odd)
    gaps = [odd[i + 1] - odd[i] for i in range(len(odd) - 1)] + [
        2 * H + odd[0] - odd[-1]
    ]
    gap = min(gaps)
    require('complete minima', single == 5 and gap == 10)
    result = dict(
        exponent=36,
        H=str(H),
        H_bits=H.bit_length(),
        group_size=len(orbit),
        single_minimum=single,
        pair_minimum=gap,
        N=str(5 + 2 * H),
        D=5,
    )
    (HERE / 'unbounded_pair_obstruction.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(result, flush=True)


if __name__ == '__main__':
    main()
