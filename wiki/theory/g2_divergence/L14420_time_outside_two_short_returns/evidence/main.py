"""Check the finite parts of the two short return bounds.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/main.py

Both modes use exact integers, the Python standard library and repository
tools. Expect a few seconds. Check the potential on every edge, all words
of length 16, the return table modulo 512 and the extremal examples.
Telescoping, lifting and the asymptotic conclusions are proved on paper.
"""

from __future__ import annotations

from collections import Counter

from tools import Checker, evidence_parser

A = '10110110110'
B = '1011011010110110'
Q = '111'
WEIGHTS = {A: 10, B: 5, Q: 55}
VALUES = (0, -25, -10, -35, -60, -20, -45, -70, -30, -55, -15, -40, -65, -25, -50, -75)


def step(x: int) -> int:
    """Advance one shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def path(x: int, length: int) -> list[int]:
    """Return the departures, excluding the landing."""
    sites = []
    for _ in range(length):
        sites.append(x)
        x = step(x)
    return sites


def bits(sites: list[int]) -> str:
    """Read the departure bits in chronological order."""
    return ''.join(str(x % 2) for x in sites)


def counts(sites: list[int]) -> tuple[int, int, int, int, int]:
    """Count odd sites and the three residues, then measure the uncovered set."""
    starts_a = [i for i, x in enumerate(sites) if x % 2304 == 2297]
    starts_b = [i for i, x in enumerate(sites) if x % 73728 == 39737]
    triples = sum(x % 8 == 7 for x in sites)
    covered = {i + h for i in starts_a for h in range(3)}
    covered.update(i + h for i in starts_b for h in range(8))
    uncovered = sum(i not in covered for i in range(len(sites)))
    return sum(x % 2 for x in sites), len(starts_a), len(starts_b), triples, uncovered


def check_potential(chk: Checker) -> None:
    """Test both possible next bits at every proper prefix."""
    value = {B[:i]: v for i, v in enumerate(VALUES)}
    value.update({'11': -50, '1011011011': -80})
    prefixes = {w[:i] for w in WEIGHTS for i in range(len(w))}
    chk.check('All 18 states', value.keys() == prefixes and len(value) == 18)
    slacks = []
    boundary = []
    for s, v in value.items():
        for bit in '01':
            word = s + bit
            t = max((p for p in prefixes if word.endswith(p)), key=len)
            pay = sum(cost for w, cost in WEIGHTS.items() if word.endswith(w))
            slacks.append(v + 40 - 65 * int(bit) + pay - value[t])
            boundary.append(v + pay)
    chk.check('36 potential inequalities', len(slacks) == 36 and min(slacks) == 0)
    chk.check('Terminal value with one further bit', min(boundary) == -70)


def check_words(chk: Checker) -> None:
    """Test pattern charges and the inequalities on a complete set of words."""
    words = set()
    hits = Counter()
    for x in range(1, 2**16 + 1):
        sites = path(x, 16)
        word = bits(sites)
        words.add(word)
        for pattern, offset, residue, modulus in (
            (A, 3, 2297, 2304),
            (B, 3, 39737, 73728),
            (Q, 0, 7, 8),
        ):
            if word.endswith(pattern):
                y = sites[16 - len(pattern) + offset]
                if y % modulus == residue:
                    hits[pattern] += 1
        j, a, b, q, e = counts(sites)
        d = a + 7 * q - 8 * j + 5 * len(sites)
        slacks = (
            10 * a + 5 * b + 55 * q - 65 * j + 40 * len(sites) + 70,
            d - q + 8,
            5 * e - d + 21,
            13 * d - 3 * q + 119 - e,
        )
        if min(slacks) < 0:
            chk.check(f'Bounds from {x}', False)
            return
    chk.check('Bounds on 65536 distinct words', len(words) == 2**16)
    chk.check('All suffix charges', hits == {A: 32, B: 1, Q: 8192})
    for x, w in ((2041, A), (35321, B)):
        chk.check(f'Pattern from {x}', bits(path(x, len(w))) == w)


def check_returns(chk: Checker) -> None:
    """Recover every first return, including the parity of its parameter."""
    rows = Counter()
    even = set()
    for n in range(1, 513):
        x = 288 * n - 7
        sites = path(x, 9)
        h = next((i for i in range(1, 9) if (sites[i] + 7) % 288 == 0), 0)
        actual = (bits(sites[:h]), 2**h * ((sites[h] + 7) // 288)) if h else None
        if n % 8 == 0:
            expected = ('101', 9 * n)
        elif n % 64 == 45:
            expected = ('101100', 27 * n + 1)
        elif n % 256 == 138:
            expected = ('10110101', 243 * n + 2)
        elif n % 256 == 139:
            expected = ('10110001', 81 * n + 5)
        else:
            expected = None
        if actual != expected:
            chk.check(f'First return at n={n}', False)
            return
        if actual is not None:
            word = actual[0]
            rows[word] += 1
            if word in ('101', '10110101') and (sites[h] + 7) % 576 == 0:
                even.add(n % 512)
    chk.check(
        'Two lifts of all 38 returning classes modulo 256',
        rows == {'101': 64, '101100': 8, '10110101': 2, '10110001': 2},
    )
    chk.check('Regular returns with even landing', even == set(range(0, 512, 16)) | {394})


def lift(word: str) -> int:
    """Choose a positive representative one bit at a time."""
    x = y = 0
    scale = 1
    for i, bit in enumerate(word):
        if y % 2 != int(bit):
            x += 2**i
            y += scale
        if y % 2:
            scale *= 3
        y = step(y)
    return x or 2**len(word)


def main() -> int:
    """Check the certificate, returns, endpoint witness and periodic interiors."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    check_potential(chk)
    check_words(chk)
    check_returns(chk)
    chk.check('Sharp errors at 507', counts(path(507, 8)) == (6, 0, 0, 0, 8))
    for period, expected in (
        ('1101101011010', (8, 0, 0, 0, 13)),
        ('1110110110', (7, 0, 0, 1, 10)),
        ('0', (0, 0, 0, 0, 1)),
    ):
        word = period * 5
        sites = path(lift(word), len(word))
        middle = sites[2 * len(period) : 3 * len(period)]
        chk.check(f'Lift of {period}', bits(sites) == word and counts(middle) == expected)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
