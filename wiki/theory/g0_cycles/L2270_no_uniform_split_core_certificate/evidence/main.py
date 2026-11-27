"""Exact all-splits counterwords and the initial-cell/delayed-tail repair.

Run from the repository root with:
uv run --no-sync python -O \
wiki/theory/g0_cycles/L2270_no_uniform_split_core_certificate/evidence/main.py

Uses GMP integers, dyadic rational intervals and retained F/G words. The two
counterwords are checked at every macro phase, with a proved common-context
bound covering every phase pair. Also checks exact repair seeds, three finite
positive calibrations, small-word valuation identities, and signed/multiplier
controls. Runtime: about ten seconds; memory below 1 GiB. No floating arithmetic,
external premise verification, infinite word census, or independent audit.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import gmpy2 as g

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parent / 'assets'
# Multiplier, binary denominator exponent, forcing, physical odd count.
MAPS = {'A': (531441, 17, 607537, 12), 'B': (59049, 16, 70025, 10)}


def check(ok: bool, label: str) -> None:
    """Fail through the shared harness, including under python -O."""
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def debruijn(order: int) -> str:
    """Concatenate binary Lyndon words whose lengths divide order."""
    work = [0] * (2 * order)
    digits = []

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


def near_word() -> str:
    """Apply the specified permutation and threshold to order-15 windows."""
    base = debruijn(15)
    check(
        len(base) == 32768 and context_unique(base, 15),
        'order-15 binary windows complete',
    )
    doubled = base + base
    result = []
    for i in range(32768):
        window = doubled[i : i + 15].translate(str.maketrans('FG', '01'))
        rank = (40503 * int(window, 2) + 17) % 32768
        result.append('G' if rank < 14094 else 'F')
    return ''.join(result)


def expand(tokens: str) -> str:
    """Expand F=AB^13 and G=AB^14 chronologically."""
    check(bool(tokens) and set(tokens) <= {'F', 'G'}, 'token alphabet')
    return ''.join('A' + 'B' * (13 if x == 'F' else 14) for x in tokens)


@dataclass(frozen=True)
class Affine:
    """The unreduced map (pY+c)/2^a, with its odd count."""

    p: g.mpz
    a: int
    c: g.mpz
    v: int

    @property
    def q(self) -> g.mpz:
        """Return the exact binary denominator."""
        return g.mpz(1) << self.a


def follow(left: Affine, right: Affine) -> Affine:
    """Concatenate in time order, without reducing either multiplier."""
    return Affine(
        left.p * right.p,
        left.a + right.a,
        right.p * left.c + (right.c << left.a),
        left.v + right.v,
    )


def affine(word: str) -> Affine:
    """Balanced composition avoids quadratic growth of full numerators."""
    if len(word) > 32:
        mid = len(word) // 2
        return follow(affine(word[:mid]), affine(word[mid:]))
    p, c, a, v = g.mpz(1), g.mpz(0), 0, 0
    for letter in word:
        mult, exponent, forcing, odd = MAPS[letter]
        c = mult * c + (g.mpz(forcing) << a)
        p *= mult
        a += exponent
        v += odd
    return Affine(p, a, c, v)


def split_core(left: Affine, right: Affine) -> tuple[g.mpz, int, int, g.mpz]:
    """Return the full core, both removed valuations and signed kappa."""
    kap = left.c * (right.q - right.p) - right.c * (left.q - left.p)
    check(kap != 0, 'nonzero split cross difference')
    twos = g.bit_scan1(abs(kap))
    core, threes = g.remove(abs(kap) >> twos, 3)
    check(g.gcd(core, 6) == 1, 'full 2/3-free core')
    return core, twos, int(threes), kap


def enclose_phases(word: str, precision: int = 512):
    """Enclose the exact rational cycle using integer-directed rounding."""
    scale = g.mpz(1) << precision
    count_a = word.count('A')
    count_b = len(word) - count_a
    v, a = 12 * count_a + 10 * count_b, 17 * count_a + 16 * count_b
    p = g.mpz(3) ** v
    D = (g.mpz(1) << a) - p
    check(D > 0, 'positive conductor')
    r_lo = (p << precision) >> a
    r_hi = r_lo + 1
    check(r_hi < scale, 'strict contraction interval')
    params = {
        letter: (mult, exponent, forcing * scale, (1 << exponent) - 1)
        for letter, (mult, exponent, forcing, _) in MAPS.items()
    }

    def step(letter, lo, hi):
        mult, exponent, add, mask = params[letter]
        return (mult * lo + add) >> exponent, (mult * hi + add + mask) >> exponent

    lo = hi = g.mpz(0)
    for letter in word:
        lo, hi = step(letter, lo, hi)
    # W(Y)=rho*Y+tau. Both tau and rho have certified intervals.
    lo0 = lo * scale // (scale - r_lo)
    hi0 = (hi * scale + scale - r_hi - 1) // (scale - r_hi)
    lo, hi = lo0, hi0
    phases = []
    for i, letter in enumerate(word):
        phases.append((lo, hi, i))
        lo, hi = step(letter, lo, hi)
    check(lo <= hi0 and lo0 <= hi, 'closing interval intersects initial interval')
    return phases, D, v, a, scale


def context_unique(tokens: str, length: int) -> bool:
    """Check every cyclic context as an exact string, with no hashing pin."""
    doubled = tokens + tokens
    return len({doubled[i : i + length] for i in range(len(tokens))}) == len(tokens)


def repair(word: str, spec: dict) -> dict:
    """Check an exact initial cell and the next attainable tail count."""
    i, j = spec['repair_pair']
    left, right = affine(word[i:j]), affine(word[j:] + word[:i])
    whole = follow(left, right)
    D = whole.q - whole.p
    core, twos, threes, kap = split_core(left, right)
    check(D > 0 and 0 < abs(kap) < D, 'two distinct phases less than one apart')
    check(core < D and whole.c % D != 0, 'initial cell nonintegral')
    phase_numerator, remainder = divmod(left.p * whole.c + left.c * D, left.q)
    check(remainder == 0 and phase_numerator - whole.c == kap, 'exact cut identity')
    b = min(left.v, right.v)
    V = whole.v + b
    # K<D<2^a. The following stronger inequality certifies the delayed tail.
    exponent = 47 * V + 48 * whole.v - 60 * whole.a
    rhs = (720**2 * g.mpz(V) ** 30) ** 30
    check(exponent >= rhs.bit_length(), 'delayed tail at next attainable count')
    check(60 * (core.bit_length() - 1) >= 95 * whole.v, 'chosen split fails original C')
    check([left.v, right.v] == spec['seed_counts'], 'repair seed counts')
    check(core.bit_length() == spec['repair_core_bits'], 'repair full core size')
    check([twos, threes] == spec['repair_valuations'], 'repair full valuations')
    return {
        'pair': [i, j],
        'seed_counts': [left.v, right.v],
        'V': V,
        'K_bits': core.bit_length(),
        'tail_exponent': exponent,
        'tail_rhs_bits': rhs.bit_length(),
    }


def counterword(spec: dict) -> None:
    """Certify every pair through sorted intervals and the context lemma."""
    tokens = ''.join((ASSETS / spec['file']).read_text().split())
    expected = debruijn(14) if spec['name'] == 'far' else near_word()
    check(tokens == expected, 'explicit word construction')
    check([len(tokens), tokens.count('G')] == spec['token_counts'], 'token counts')
    length = spec['context_length']
    check(context_unique(tokens, length), 'all cyclic token contexts distinct')
    word = expand(tokens)
    phases, D, v, a, scale = enclose_phases(word)
    check([len(word), v, a] == spec['totals'], 'macro and exponent totals')
    check((2 * D < (g.mpz(1) << a)) == (spec['name'] == 'near'), 'near/far cell')
    phases.sort()
    gap = min(phases[j + 1][0] - phases[j][1] for j in range(len(phases) - 1))
    loss = spec['gap_loss']
    check(gap >= scale >> loss, 'every distinct phase separated by dyadic floor')
    d_lower = spec['conductor_lower_exponent']
    check(D > g.mpz(1) << d_lower, 'strict conductor lower bound')
    removal = (1216 * length + 1161 + 4) // 5
    lower = d_lower - loss - removal
    check([removal, lower] == spec['core_bounds'], 'all-pair core lower bound')
    check(60 * lower >= 95 * v, 'every split fails C even without polynomial factor')
    result = repair(word, spec)
    sharper = exact_three_repair(word, spec)
    print(
        f'{spec["name"]}: {len(word)} phases, {len(word) * (len(word) - 1) // 2} pairs; '
        f'every K > 2^{lower}; repair {result}.'
    )
    print(f'Exact powers-of-three repair: {sharper}.')


def exact_three_repair(word: str, spec: dict) -> dict:
    """Test the sharper sufficient seed inequality without lowering log_2(3)."""
    i, j = spec['exact_three_pair']
    left, right = affine(word[i:j]), affine(word[j:] + word[:i])
    core, twos, threes, _ = split_core(left, right)
    v = left.v + right.v
    lhs = g.mpz(3) ** (2 * v)
    rhs = 720**2 * core**2 * g.mpz(v) ** 30
    check(lhs > rhs, 'exact powers-of-three seed certificate')
    check(
        core.bit_length() == spec['exact_three_core_bits'], 'sharper repair core size'
    )
    return {
        'pair': [i, j],
        'K_bits': core.bit_length(),
        'valuations': [twos, threes],
        'bit_margin': lhs.bit_length() - rhs.bit_length(),
    }


def exact_phases(word: str):
    """Build full integer cyclic numerators for small calibration words."""
    whole = affine(word)
    D = whole.q - whole.p
    check(D > 0, 'positive calibration cell')
    value = whole.c
    phases = []
    for letter in word:
        phases.append(value)
        p, a, c, _ = MAPS[letter]
        value, remainder = divmod(p * value + c * D, 1 << a)
        check(remainder == 0, 'integer cyclic numerator')
    check(value == whole.c, 'exact numerator closure')
    return phases, D, whole.v


def calibrations(records: list[dict]) -> None:
    """Complete core minima from mismatching-next-letter representatives."""
    for spec in records:
        tokens = spec['word']
        word = expand(tokens)
        check(word not in (word + word)[1:-1], 'primitive calibration word')
        phases, _, v = exact_phases(word)
        aa = [i for i, letter in enumerate(word) if letter == 'A']
        bb = [i for i, letter in enumerate(word) if letter == 'B']
        best = None
        for i in aa:
            for j in bb:
                delta = abs(phases[i] - phases[j])
                check(g.bit_scan1(delta) == 5, 'mismatching next letters have v2=5')
                core, _ = g.remove(delta >> 5, 3)
                best = core if best is None else min(best, core)
        check(
            best is not None and best.bit_length() == spec['core_bits'],
            'complete core minimum',
        )
        check(
            (g.mpz(1) << (95 * v)) > (720**2 * best**2 * g.mpz(v) ** 30) ** 30,
            'finite positive split certificate',
        )
        print(
            f'Biased near calibration: {len(tokens)} tokens, minimum core {best.bit_length()} bits.'
        )


def local_identities() -> None:
    """Check the exact valuation rule and enclosures on a small whole word."""
    word = expand('FFGFGG')
    phases, D, _ = exact_phases(word)
    intervals, _, _, _, scale = enclose_phases(word, 128)
    for lo, hi, i in intervals:
        check(
            lo * D <= phases[i] * scale <= hi * D,
            'dyadic enclosure contains exact phase',
        )
    n = len(word)
    for i in range(n):
        for j in range(i + 1, n):
            f = a = 0
            while word[(i + f) % n] == word[(j + f) % n]:
                a += MAPS[word[(i + f) % n]][1]
                f += 1
                check(f < n, 'finite common future')
            h = v = 0
            while word[(i - h - 1) % n] == word[(j - h - 1) % n]:
                v += MAPS[word[(i - h - 1) % n]][3]
                h += 1
                check(h < n, 'finite common past')
            delta = abs(phases[i] - phases[j])
            twos = g.bit_scan1(delta)
            _, threes = g.remove(delta >> twos, 3)
            check((twos, threes) == (5 + a, 2 + v), 'both exact small-prime valuations')
    check(3**5 < 2**8, 'valuation exponent enclosure')
    check(61**30 < 2 * 60**30 and 2**30 < 2**47, 'analytic tail monotonicity constants')
    check(9**5 > 2**13, 'exact powers-of-three tail growth exceeds two')


def controls() -> None:
    """Accept actual signed and multiplier cycles through the cut identity."""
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
            check(a is not None and a >= 1, 'literal odd control valuation')
            maps.append(Affine(g.mpz(mult), a, g.mpz(offset), 1))
            x = value // (1 << a)
        check(x == start, 'control cycle accepted')
        whole = Affine(g.mpz(1), 0, g.mpz(0), 0)
        for f in maps:
            whole = follow(whole, f)
        D = whole.q - whole.p
        check(whole.c == D * start, 'control fixed point')
        for cut in range(1, len(maps)):
            left = right = Affine(g.mpz(1), 0, g.mpz(0), 0)
            for f in maps[:cut]:
                left = follow(left, f)
            for f in maps[cut:]:
                right = follow(right, f)
            kap = left.c * (right.q - right.p) - right.c * (left.q - left.p)
            check(kap == D * (states[cut] - start), 'cut identity preserves controls')


def main() -> int:
    """Run all stated checks without using previous output."""
    evidence_parser(__doc__, quick=False).parse_args()
    specs = json.loads((ASSETS / 'words.json').read_text())
    local_identities()
    controls()
    calibrations(specs['calibrations'])
    for spec in specs['counterwords']:
        counterword(spec)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
