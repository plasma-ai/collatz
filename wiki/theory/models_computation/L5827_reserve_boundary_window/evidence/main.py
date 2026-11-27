"""Compute the complete negative boundary windows and compare 675 complete inverse minima.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5827_reserve_boundary_window/evidence/main.py

All inputs are embedded and arithmetic is exact. Runtime is seconds.
Failed guards raise even under python -O. The written proof states the
bridge from finite checks to any claimed infinite conclusion.
"""

from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import runpy

from tools import Checker, evidence_parser

_core = runpy.run_path(
    str(
        Path(__file__).resolve().parents[2]
        / 'L5824_negative_reserve_minima/evidence/util/core.py'
    )
)
require = _core['require']
step = _core['step']
branch = _core['branch']
forward = _core['forward']
inverse = _core['inverse']
endpoint = _core['endpoint']
shadow_inverse = _core['shadow_inverse']
smaller = _core['smaller']
minimum = _core['minimum']
terminal_charge = _core['terminal_charge']
smaller_union = _core['smaller_union']
native_minimum = _core['native_minimum']


def over_bound(v, charge, bound):
    if charge >= 0:
        return v * 3**charge > bound * 2**charge
    return v * 2 ** (-charge) > bound * 3 ** (-charge)


def reduced_head(v, slack):
    """Find the unique inverse head from v=2, with initial UV loops removed."""
    bound = 2 * Fraction(3, 2) ** slack
    x, charge, reverse_letters = (v, 0, [])
    while x not in (2, 3):
        if x < 2 or over_bound(x, charge, bound):
            return None
        if x % 2 == 0:
            x = 3 * x // 2
            charge -= 1
            reverse_letters.append('V')
        elif x % 4 == 3:
            x = (3 * x - 1) // 4
            charge += 1
            reverse_letters.append('U')
        else:
            x = (x - 1) // 4
            charge += 4
            reverse_letters.append('P')
    word = ('U' if x == 3 else '') + ''.join(reversed(reverse_letters))
    a = sum((letter != 'P' for letter in word))
    s = sum(({'P': 4, 'U': 1, 'V': -1}[letter] for letter in word))
    if s > slack:
        return None
    z = -3
    for letter in word:
        if letter == 'P':
            z = 4 * z + 2
        elif letter == 'U':
            if not z % 3 == 0:
                raise ValueError('Failed exact guard')
            z = 4 * z // 3
        else:
            if not z % 3 == 2:
                raise ValueError('Failed exact guard')
            z = (2 * z - 1) // 3
    if not (z == -v - 1 and (not word.startswith('UV'))):
        raise ValueError('Failed exact guard')
    if not s % 2 == a % 2:
        raise ValueError('Failed exact guard')
    return {'v': v, 'word': word, 'a': a, 'slack': s}


@lru_cache(None)
def frontier(slack):
    limit = 2 * 3**slack // 2**slack
    return tuple(
        (h for v in range(2, limit + 1) if (h := reduced_head(v, slack)) is not None)
    )


def slack_cap(extra, parity):
    rhs_n, rhs_d = (64 * 9 ** (extra + parity), 49 * 8 ** (extra + parity))
    s = 0
    while 2 ** (s + 1) * rhs_d < rhs_n:
        s += 1
    cap = extra + s
    return cap - (cap - parity) % 2


def window(extra, parity):
    cap = slack_cap(extra, parity)
    candidates = [h for h in frontier(cap) if h['a'] % 2 == parity]
    if not candidates:
        raise ValueError('Failed exact guard')
    witness = max(candidates, key=lambda h: h['a'])
    return (witness['a'], cap, witness)


def test_minima(max_k, max_extra, units):
    checks = normalized_trits = 0
    for extra in range(1, max_extra + 1):
        for k in range(extra + 3, max_k + 1):
            h, cap, _ = window(extra, k % 2)
            if k <= h:
                continue
            loops = (k - h) // 2
            if not (k - h) % 2 == 0:
                raise ValueError('Failed exact guard')
            for unit in units:
                if unit % 3 == 0:
                    continue
                y = 3**k * unit - 3
                z = endpoint(y, 'UV' * loops)
                full = minimum(y, k + extra)
                clipped = minimum(z, k + extra - 2 * loops)
                if not full == clipped:
                    raise ValueError((y, k, extra, h, full, clipped))
                checks += 1
                normalized_trits += 2 * loops
    return {'comparisons': checks, 'normalized_trits': normalized_trits}


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    expected = [
        (0, 1),
        (2, 1),
        (2, 1),
        (2, 1),
        (2, 1),
        (2, 3),
        (4, 3),
        (4, 5),
        (10, 11),
        (12, 11),
        (12, 11),
        (12, 11),
    ]
    for e, row in enumerate(expected, 1):
        check.check(
            f'complete windows {e}', tuple(window(e, p)[0] for p in (0, 1)) == row
        )
    counts = test_minima(18, 6, (1, 2, 4, 5, 7, 8, 10, 17, 80))
    check.check(
        'complete comparison coverage',
        counts == {'comparisons': 675, 'normalized_trits': 7218},
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
