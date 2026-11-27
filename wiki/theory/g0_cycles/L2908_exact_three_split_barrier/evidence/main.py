"""Exact all-splits failure of the exact-three certificate and its repairs.

Run from the repository root with:
uv run --no-sync python -O \
wiki/theory/g0_cycles/L2908_exact_three_split_barrier/evidence/main.py

Reconstructs the complete order-13 token word, checks every cyclic context,
and encloses all 176128 macro phases with directed integer rounding. The
context lemma then covers every phase pair. Also checks the interval repair
for every word in the two contracting seeds, one delayed-tail pair, and the
signed/multiplier controls. Seconds, below 1 GiB; no logarithm premise is
used for the barrier or the interval repair.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import gmpy2 as g

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
MAPS = {'A': (531441, 17, 607537, 12), 'B': (59049, 16, 70025, 10)}


def check(ok: bool, label: str) -> None:
    """Use the shared failure harness even under Python -O."""
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def debruijn(order: int) -> str:
    """Use the stated lexicographic binary Lyndon-word construction."""
    work = [0] * (2 * order)
    digits: list[int] = []

    def visit(t: int, period: int) -> None:
        if t > order:
            if order % period == 0:
                digits.extend(work[1 : period + 1])
            return
        work[t] = work[t - period]
        visit(t + 1, period)
        for digit in range(work[t - period] + 1, 2):
            work[t] = digit
            visit(t + 1, t)

    visit(1, 1)
    return ''.join('FG'[digit] for digit in digits)


@dataclass(frozen=True)
class Affine:
    """An unreduced positive affine map (pY+c)/2^a."""

    p: g.mpz
    a: int
    c: g.mpz
    v: int

    @property
    def q(self) -> g.mpz:
        """The exact power-of-two denominator."""
        return g.mpz(1) << self.a


def follow(left: Affine, right: Affine) -> Affine:
    """Compose in chronological order."""
    return Affine(
        left.p * right.p,
        left.a + right.a,
        right.p * left.c + (right.c << left.a),
        left.v + right.v,
    )


def affine(word: str) -> Affine:
    """Balanced composition keeps the full numerator calculation fast."""
    if len(word) > 32:
        middle = len(word) // 2
        return follow(affine(word[:middle]), affine(word[middle:]))
    result = Affine(g.mpz(1), 0, g.mpz(0), 0)
    for letter in word:
        p, a, c, v = MAPS[letter]
        result = follow(result, Affine(g.mpz(p), a, g.mpz(c), v))
    return result


def intervals(word: str) -> tuple[list[tuple[g.mpz, g.mpz]], g.mpz, int, int]:
    """Enclose the fixed orbit using exact rounding at 512 binary places."""
    scale = g.mpz(1) << 512
    count_a = word.count('A')
    count_b = len(word) - count_a
    v, a = 12 * count_a + 10 * count_b, 17 * count_a + 16 * count_b
    p = g.mpz(3) ** v
    conductor = (g.mpz(1) << a) - p
    r_lo = (p << 512) >> a
    r_hi = r_lo + 1
    check(conductor > 0 and r_hi < scale, 'strict positive contraction')
    params = {
        letter: (mult, exponent, forcing * scale, (1 << exponent) - 1)
        for letter, (mult, exponent, forcing, _) in MAPS.items()
    }

    def step(letter: str, lo: g.mpz, hi: g.mpz) -> tuple[g.mpz, g.mpz]:
        mult, exponent, add, mask = params[letter]
        return (mult * lo + add) >> exponent, (mult * hi + add + mask) >> exponent

    lo = hi = g.mpz(0)
    for letter in word:
        lo, hi = step(letter, lo, hi)
    lo0 = lo * scale // (scale - r_lo)
    hi0 = (hi * scale + scale - r_hi - 1) // (scale - r_hi)
    lo, hi = lo0, hi0
    phases = []
    for letter in word:
        phases.append((lo, hi))
        lo, hi = step(letter, lo, hi)
    check(lo <= hi0 and lo0 <= hi, 'closing intervals intersect')
    return phases, conductor, v, a


def interval_repair() -> None:
    """All seed-phase values lie between two fixed points in (18,21)."""
    for run, expected_floor in ((20, 20), (21, 18)):
        seed = affine('A' + 'B' * run)
        conductor = seed.q - seed.p
        check(0 < seed.p < seed.q, 'seed is a strict positive contraction')
        check(18 * conductor < seed.c < 21 * conductor, 'seed fixed point in (18,21)')
        check(
            expected_floor * conductor < seed.c < (expected_floor + 1) * conductor,
            'seed fixed point interval side',
        )
        check(seed.c != 19 * conductor, 'seed does not fix the sole odd integer')
        check(seed.c % 2 == 1 and seed.p % 2 == 1, 'integer closure forces odd input')


def delayed_repair(tokens: str, word: str) -> None:
    """Check the initial cell and the delayed-tail inequality at an actual cut."""
    cut = sum(21 if x == 'F' else 22 for x in tokens[: len(tokens) // 2])
    left, right = affine(word[:cut]), affine(word[cut:])
    whole = follow(left, right)
    conductor = whole.q - whole.p
    kap = left.c * (right.q - right.p) - right.c * (left.q - left.p)
    check(kap != 0, 'repair split is nonzero')
    twos = g.bit_scan1(abs(kap))
    core, threes = g.remove(abs(kap) >> twos, 3)
    check(core < conductor and whole.c % conductor != 0, 'initial cell nonintegral')
    threshold = whole.v + min(left.v, right.v)
    exponent = 47 * threshold + 48 * whole.v - 60 * whole.a
    rhs = (720**2 * g.mpz(threshold) ** 30) ** 30
    check(exponent >= rhs.bit_length(), 'stronger delayed-tail inequality')
    check(
        [cut, left.v, right.v, core.bit_length(), twos, int(threes)]
        == [87674, 884932, 892732, 2823861, 1353, 646],
        'repair seed parameters',
    )
    check([exponent, rhs.bit_length()] == [40895484, 19780], 'delayed-tail margin')
    print(
        f'Delayed repair: cut {cut}, core {core.bit_length()} bits; initial cell excluded.'
    )


def controls() -> None:
    """Preserve real cycles of the alternate signed and multiplier maps."""
    for mult, offset, start in (
        (3, 1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
        (5, 1, 13),
        (5, 1, 17),
    ):
        states, maps = [], []
        x = start
        while x not in states and len(states) < 100:
            states.append(x)
            value = mult * x + offset
            a = g.bit_scan1(abs(value))
            check(a is not None and a >= 1, 'literal odd control step')
            maps.append(Affine(g.mpz(mult), a, g.mpz(offset), 1))
            x = value // (1 << a)
        check(x == start, 'control closes')
        whole = Affine(g.mpz(1), 0, g.mpz(0), 0)
        for f in maps:
            whole = follow(whole, f)
        conductor = whole.q - whole.p
        check(whole.c == conductor * start, 'control fixed point retained')
        for cut in range(1, len(maps)):
            left = right = Affine(g.mpz(1), 0, g.mpz(0), 0)
            for f in maps[:cut]:
                left = follow(left, f)
            for f in maps[cut:]:
                right = follow(right, f)
            kap = left.c * (right.q - right.p) - right.c * (left.q - left.p)
            check(
                kap == conductor * (states[cut] - start), 'cut identity accepts control'
            )


def main() -> int:
    """Recompute the complete witness and each stated repair."""
    evidence_parser(__doc__, quick=False).parse_args()
    tokens = ''.join(
        (Path(__file__).parent / 'assets' / 'word.txt').read_text().split()
    )
    check(tokens == debruijn(13), 'retained token word matches exact generator')
    check(len(tokens) == 8192 and tokens.count('G') == 4096, 'token counts')
    doubled = tokens + tokens
    check(
        len({doubled[i : i + 13] for i in range(8192)}) == 8192,
        'every cyclic context unique',
    )
    word = ''.join('A' + 'B' * (20 if letter == 'F' else 21) for letter in tokens)
    phases, conductor, v, a = intervals(word)
    check([len(phases), v, a] == [176128, 1777664, 2826240], 'complete word totals')
    phases.sort()
    gap = min(phases[i + 1][0] - phases[i][1] for i in range(len(phases) - 1))
    check(gap >= g.mpz(1) << (512 - 17), 'every distinct phase separated by 2^-17')
    check(conductor > g.mpz(1) << (a - 1), 'far cell lower conductor bound')
    removal = ((96 + 80 * 21) * 13 + 80 * 21 + 41 + 4) // 5
    lower = a - 1 - 17 - removal
    check((removal, lower) == (4962, 2821260), 'all-pair context core bound')
    three = g.mpz(3) ** v
    check(three.bit_length() == 2817531, 'exact multiplier power size')
    check(g.mpz(1) << lower > three, 'every core exceeds 3^v')
    print(f'All {len(phases)} phases: every split core > 2^{lower} > 3^{v}.')
    interval_repair()
    delayed_repair(tokens, word)
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
