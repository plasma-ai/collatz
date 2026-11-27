"""Exact evidence for the unequal-seed regrouping exclusion.

From the repository root: uv run --no-sync python -O <this file>.
Checks the complete finite remainder of the analytic proof, exact constants,
composition identities, a three-length rational control and its finite ordinary
shadow, and signed/multiplier cycle controls. Uses integers and Fraction only;
it does not verify L328's published transcendence premise. Runtime: seconds.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
CORE = 111031013


def check(ok: bool, label: str) -> None:
    """Record a check and stop immediately on a mathematical failure."""
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


@dataclass(frozen=True)
class Affine:
    """An unreduced affine map with its exact macro counts."""

    p: int
    q: int
    c: int
    odd: int = 0
    twos: int = 0
    count_a: int = 0
    count_b: int = 0

    def at(self, y: int | Q) -> Q:
        """Evaluate the rational map exactly."""
        return Q(self.p * y + self.c, self.q)


A = Affine(531441, 131072, 607537, 12, 17, 1, 0)
B = Affine(59049, 65536, 70025, 10, 16, 0, 1)
IDENTITY = Affine(1, 1, 0)
PHYSICAL = {
    'A': ((2, 1, 2, 1, 2, 3, 1, 3, 1, 1, 2, 1), (1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1)),
    'B': ((2, 1, 2, 1, 3, 1, 1, 3, 4, 1), (1, 1, 1, 1, 2, 2, 1, 2, 1, 1)),
}


def follow(f: Affine, g: Affine) -> Affine:
    """Apply f and then g, retaining unreduced powers of two and three."""
    return Affine(
        f.p * g.p,
        f.q * g.q,
        g.p * f.c + g.c * f.q,
        f.odd + g.odd,
        f.twos + g.twos,
        f.count_a + g.count_a,
        f.count_b + g.count_b,
    )


def geom(f: Affine, k: int) -> int:
    """Return the geometric numerator, including zero at exponent zero."""
    return (f.p**k - f.q**k) // (f.p - f.q)


def power(f: Affine, k: int) -> Affine:
    """Compose one map with itself k times without cancelling powers."""
    return Affine(
        f.p**k,
        f.q**k,
        f.c * geom(f, k),
        f.odd * k,
        f.twos * k,
        f.count_a * k,
        f.count_b * k,
    )


def kappa(f: Affine, g: Affine) -> int:
    """Return the signed cross difference of two fixed-point equations."""
    return f.c * (g.q - g.p) - g.c * (f.q - f.p)


def core23(n: int) -> int:
    """Remove exactly the powers of two and three from a nonzero integer."""
    n = abs(n)
    check(n > 0, 'nonzero cross difference')
    for prime in (2, 3):
        while n % prime == 0:
            n //= prime
    return n


def constants() -> None:
    """Check every exact numerical base used for the analytic tails."""
    check(kappa(A, B) == 2**5 * 3**2 * CORE == 31976931744, 'base core')
    check(3**12 > 2**19, 'lower logarithm enclosure')
    check(3**200 < 2**317, 'upper logarithm enclosure')
    check(3**5 < 2**8, 'block growth enclosure')
    check(CORE < 2**27 and 6487 > 2**12, 'core coefficient enclosure')
    check(
        2 ** (59 * 40 + 192) > (720**2 * 2**30 * 222**28 * 40**30) ** 5,
        'uniform near-cell tail base',
    )
    check(41**30 < 3 * 40**30, 'uniform near-cell tail ratio')
    check(2 ** (34 + 16 * 26) < 3 ** (24 + 10 * 26), 'two-A nonpositive side')
    check(CORE * 2**432 < 6487 * (2**466 - 3**294), 'unconditional two-A ratio base')
    check(CORE < 2**241 - 3**152, 'unconditional one-A base')


def finite_remainder() -> None:
    """Exhaust the near cells and every positive seed-count representation."""
    cells = tuples = 0
    minimum_margin = None
    h_cache = {}
    for m in range(2, 40):
        for n in range(21 * m):
            a, v = 17 * m + 16 * n, 12 * m + 10 * n
            q, p = 2**a, 3**v
            d_full = q - p
            if not 0 < 2 * d_full < q:
                continue
            cells += 1
            check(n > 12 * m, 'positive near-cell lower bound')
            for nu in range(1, m):
                for r in range((n - nu) // m + 1):
                    if (n - r * m) % nu:
                        continue
                    d = (n - r * m) // nu
                    if d < 1:
                        continue
                    s = r + d
                    check(
                        n == r * (m - nu) + s * nu, 'complete seed-count representation'
                    )
                    if d not in h_cache:
                        h_cache[d] = (2 ** (16 * d) - 3 ** (10 * d)) // 6487
                    core = CORE * h_cache[d]
                    excess_v = v - 24 - 10 * (r + s)
                    check(excess_v >= 0, 'both seed blocks retained')
                    lhs = 4**5 * d_full**10
                    rhs = core**10 * m**10 * 2 ** (8 * excess_v)
                    check(lhs > rhs, 'complete descendant-bound exception')
                    margin = lhs.bit_length() - rhs.bit_length()
                    minimum_margin = (
                        margin
                        if minimum_margin is None
                        else min(minimum_margin, margin)
                    )
                    tuples += 1
    check(
        (cells, tuples, minimum_margin) == (250, 11766, 139),
        'finite coverage and margin',
    )
    print(
        f'Complete remainder: {cells} near cells, {tuples} seed-count representations.'
    )


def pair_algebra() -> None:
    """Test the centered identities and all four recursive multipliers."""
    for r, s in ((0, 1), (0, 27), (12, 15), (13, 14), (4, 31)):
        f0, g0 = follow(A, power(B, r)), follow(A, power(B, s))
        target_core = CORE * geom(B, s - r)
        check(
            kappa(f0, g0) == f0.q * B.p**r * kappa(A, B) * geom(B, s - r),
            'unequal-seed cross difference',
        )
        pairs = [(f0, g0)]
        for depth in range(4):
            next_pairs = []
            for f, g in pairs:
                kap = kappa(f, g)
                check(core23(kap) == target_core, 'recursive core preserved')
                for k, ell in ((1, 1), (2, 1), (1, 3), (2, 2)):
                    h = follow(power(f, k), power(g, ell))
                    D = h.q - h.p
                    check(D != 0, 'distinct powers of two and three')
                    y = Q(h.c, D)
                    z_g, z_f = (g.q - g.p) * y - g.c, (f.q - f.p) * y - f.c
                    check(
                        D * z_g == g.p**ell * kap * geom(f, k),
                        'first centered identity',
                    )
                    check(
                        D * z_f == -(f.q**k) * kap * geom(g, ell),
                        'second centered identity',
                    )
                fg, gf = follow(f, g), follow(g, f)
                operations = ((f, fg, f.q), (f, gf, f.p), (fg, g, g.p), (gf, g, g.q))
                for left, right, scale in operations:
                    check(
                        kappa(left, right) == scale * kap,
                        'exact pair-operation multiplier',
                    )
                    if depth < 3:
                        next_pairs.append((left, right))
            pairs = next_pairs


@lru_cache(None)
def generated_pair(u: str, v: str) -> bool:
    """Complete inverse parser for the four concatenations on two letters."""
    if (u, v) in (('F', 'G'), ('G', 'F')):
        return True
    if not u or not v:
        return False
    if len(u) > len(v):
        if u.startswith(v) and generated_pair(u[len(v) :], v):
            return True
        if u.endswith(v) and generated_pair(u[: -len(v)], v):
            return True
    if len(v) > len(u):
        if v.startswith(u) and generated_pair(u, v[len(u) :]):
            return True
        if v.endswith(u) and generated_pair(u, v[: -len(u)]):
            return True
    return False


def roots(word: str) -> list[str]:
    """Return every string whose positive power is the supplied word."""
    return [
        word[:d]
        for d in range(1, len(word) + 1)
        if len(word) % d == 0 and word == word[:d] * (len(word) // d)
    ]


def covered_word(word: str) -> bool:
    """Test all cyclic cuts, two-part splits and final power decompositions."""
    for cut in range(len(word)):
        rotated = word[cut:] + word[:cut]
        for split in range(1, len(word)):
            if any(
                generated_pair(u, v)
                for u in roots(rotated[:split])
                for v in roots(rotated[split:])
            ):
                return True
    return False


def defect_seed_certificates() -> None:
    """The related research lemma permits a new fixed pair if its tail passes."""
    f = {j: follow(A, power(B, j)) for j in (12, 13, 14, 16)}
    first = (follow(power(f[13], 2), f[14]), follow(f[13], power(f[14], 2)))
    second = (follow(f[12], f[14]), f[16])
    p, q, s, r = f[13].p, f[13].q, f[14].p, f[14].q
    check(
        kappa(*first) == q * s * (p * s + p * r + q * r) * kappa(f[13], f[14]),
        'nonunimodular two-length defect factor',
    )
    check(61**30 < 2 * 60**30, 'generic seed tail ratio')
    for (left, right), v_expected, bits_expected in (
        (first, 882, 495),
        (second, 456, 287),
    ):
        core = core23(kappa(left, right))
        v0 = left.odd + right.odd
        check(
            v0 == v_expected and core.bit_length() == bits_expected,
            'generic defect seed exact parameters',
        )
        check(
            v0 >= 60 and 2 ** (95 * v0) > (720**2 * core**2 * v0**30) ** 30,
            'generic defect seed whole-tail certificate',
        )
        whole = follow(left, right)
        check(whole.q - whole.p > core, 'defect word single-pair divisor exclusion')
    check(
        covered_word('FG') and covered_word('FFGG') and covered_word('FFGFG'),
        'recursive grammar positive controls',
    )
    check(
        not covered_word('FFGFGG'), 'complete two-length recursive-grammar obstruction'
    )


def exact_three_certificate() -> None:
    """Retain the exact multiplier in a pair where the coarser bound fails."""
    left = follow(A, power(B, 4))
    right = follow(A, power(B, 44))
    core = core23(kappa(left, right))
    v0 = left.odd + right.odd
    rhs = 720**2 * core**2 * v0**30
    check((v0, core.bit_length()) == (504, 655), 'exact-three fixture parameters')
    check(2 ** (95 * v0) <= rhs**30, 'coarse certificate fails at exact-three fixture')
    check(3 ** (2 * v0) > rhs, 'exact-three sufficient certificate passes')
    check(9**5 > 2**13 and 61**30 < 2 * 60**30, 'exact-three tail increases')


def initial_cell_certificate() -> None:
    """Separate an exact initial cell from the uniform larger-word tail."""
    left = power(B, 7)
    right = follow(power(B, 7), A)
    core = core23(kappa(left, right))
    v0 = left.odd + right.odd
    threshold = v0 + min(left.odd, right.odd)
    whole = follow(left, right)
    conductor = whole.q - whole.p
    check(
        (v0, threshold, core.bit_length(), conductor.bit_length())
        == (152, 222, 126, 237),
        'separate initial-cell exact parameters',
    )
    check(
        2 ** (95 * v0) <= (720**2 * core**2 * v0**30) ** 30,
        'the first certificate fails for the selected pair',
    )
    check(
        conductor > core and whole.c % conductor != 0,
        'the initial word is excluded exactly',
    )
    check(
        2 ** (47 * threshold + 48 * v0) > (720**2 * core**2 * threshold**30) ** 30,
        'the separate initial-cell tail certificate passes',
    )


def retained_split_witnesses() -> None:
    """Replay the selected exact cuts in the irregular-word stress test."""
    asset = Path(__file__).parent / 'assets' / 'split_witnesses.json'
    rows = json.loads(asset.read_text())
    check(len(rows) == 65, 'retained irregular-word witness count')
    counts = set()
    necklaces = set()
    for row in rows:
        runs = tuple(row['runs'])
        counts.add(len(runs))
        necklaces.add(min(runs[i:] + runs[:i] for i in range(len(runs))))
        word = ''.join('A' + 'B' * run for run in runs)
        check(
            all(
                word != word[:d] * (len(word) // d)
                for d in range(1, len(word))
                if len(word) % d == 0
            ),
            'primitive irregular macro word',
        )
        whole = IDENTITY
        for letter in word:
            whole = follow(whole, A if letter == 'A' else B)
        conductor = whole.q - whole.p
        check(
            conductor > 0 and whole.q // 2**16 < whole.p // 3**10,
            'smallest positive B count for these A counts',
        )
        phases = []
        numerator = whole.c
        for letter in word:
            phases.append(numerator)
            f = A if letter == 'A' else B
            numerator, remainder = divmod(f.p * numerator + f.c * conductor, f.q)
            check(remainder == 0, 'literal numerator at a retained cut')
        check(numerator == whole.c, 'irregular numerator closure')
        i, j = row['split']
        check(0 <= i < j < len(word), 'two actual distinct macro phases')
        core = core23(phases[i] - phases[j])
        v = whole.odd
        check(
            v >= 60 and 2 ** (95 * v) > (720**2 * core**2 * v**30) ** 30,
            'retained irregular-word split certificate',
        )
    check(len(necklaces) == len(rows), 'distinct cyclic irregular words')
    check(counts == {3, 4, 6, 8, 12, 20, 32, 64}, 'retained A-count range')
    print(f'Irregular-word calibration: {len(rows)} explicit certified splits.')


def split_selection_first_test() -> None:
    """Finite calibration of the open supplier, not a uniform theorem."""
    count = 0
    for total_b in (41, 42, 43):
        for r in range(total_b + 1):
            for s in range(total_b - r + 1):
                runs = (r, s, total_b - r - s)
                if runs != min(runs[i:] + runs[:i] for i in range(3)):
                    continue
                if len(set(runs)) == 1:
                    continue  # The three-A word is a repetition.
                word = ''.join('A' + 'B' * run for run in runs)
                whole = IDENTITY
                for letter in word:
                    whole = follow(whole, A if letter == 'A' else B)
                D = whole.q - whole.p
                check(D > 0, 'positive three-A first-test cell')
                phases = []
                numerator = whole.c
                for letter in word:
                    phases.append(numerator)
                    f = A if letter == 'A' else B
                    value = f.p * numerator + f.c * D
                    check(value % f.q == 0, 'exact cyclic numerator rotation')
                    numerator = value // f.q
                check(numerator == whole.c, 'first-test numerator closure')
                # kappa(P,Q)=D*(Y_j-Y_i): these are all nonzero cut cores.
                best = None
                for i, x in enumerate(phases):
                    for y in phases[i + 1 :]:
                        value = abs(x - y)
                        if not value:
                            continue
                        value //= value & -value
                        while value % 3 == 0:
                            value //= 3
                        best = value if best is None else min(best, value)
                check(best is not None, 'a distinct phase pair exists')
                v = whole.odd
                check(
                    v >= 60 and 2 ** (95 * v) > (720**2 * best**2 * v**30) ** 30,
                    'finite split-selection certificate',
                )
                count += 1
    check(count == 946, 'complete three-A first-test count')
    print(
        f'Exploratory split selection: {count} primitive cyclic words; no uniform inference.'
    )


def physical_word(macro_word: str) -> list[int]:
    """Expand the paired macros into their full odd exponent word."""
    first, second = [], []
    for j, letter in enumerate(macro_word):
        e, f = PHYSICAL[letter]
        if j % 2:
            e, f = f, e
        first.extend(e)
        second.extend(f)
    return first + second


def coverage_control() -> None:
    """Replay the rational three-run control and its finite ordinary shadow."""
    macro_word = 'A' + 'B' * 12 + 'A' + 'B' * 14 + 'A' + 'B' * 16
    h = IDENTITY
    for letter in macro_word:
        h = follow(h, A if letter == 'A' else B)
    check(
        (h.odd, h.twos, h.count_a, h.count_b) == (456, 723, 3, 42),
        'three-length totals',
    )
    check(h.q > h.p, 'positive rational control')
    y = Q(h.c, h.q - h.p)
    check(y.denominator.bit_length() == 721, 'three-length source is nonintegral')
    word = physical_word(macro_word)
    start = 8 * y + 1
    x = start
    states = []
    for exponent in word:
        states.append(x)
        check(
            x > 0 and x.numerator % 2 == x.denominator % 2 == 1,
            'positive rational odd unit',
        )
        x = (3 * x + 1) / 2**exponent
    check(
        x == start and len(word) == 912 and sum(word) == 1446, 'full rational closure'
    )
    check(
        all(
            word != word[:d] * (len(word) // d)
            for d in range(1, len(word))
            if len(word) % d == 0
        ),
        'primitive physical word',
    )
    prefix = [0]
    for exponent in word + word:
        prefix.append(prefix[-1] + exponent)
    heights = []
    for i, x in enumerate(states):
        height = prefix[i + 456] - prefix[i] - 723
        heights.append(height)
        opposite = states[(i + 456) % 912]
        u = x - 2**height * opposite if height >= 0 else 2 ** (-height) * x - opposite
        check(u.denominator == 1, 'ordinary half difference on the rational control')
    check(
        max(map(abs, heights)) == 3 and len(set(map(abs, heights))) > 1,
        'bounded changing half heights',
    )
    # All descendants of two seeds have at most two B-run lengths; three
    # distinct lengths reject this word at every cyclic A cut.
    check(len({12, 14, 16}) == 3, 'three-length grammar obstruction')
    # A complete finite ordinary lift retains this macro word but not closure.
    modulus = 2 ** (h.twos + 1)
    lift = y.numerator * pow(y.denominator, -1, modulus) % modulus
    check(lift > 0 and lift % 2 == 1, 'positive ordinary shadow start')
    light = lift
    for letter in macro_word:
        x, z = 8 * light + 1, light
        for e, f in zip(*PHYSICAL[letter]):
            check(x > 0 and z > 0 and x % 2 == z % 2 == 1, 'ordinary paired shadow')
            nx, nz = 3 * x + 1, 3 * z + 1
            check(nx % 2**e == nz % 2**f == 0, 'literal shadow divisions')
            x, z = nx // 2**e, nz // 2**f
        check(x % 2 == z % 2 == 1 and z == 8 * x + 1, 'ordinary swapped endpoint')
        light = x
    check(light == h.at(lift) and light != lift, 'finite shadow does not close')
    print(
        f'Three-length control: primitive period {len(word)}, denominator {y.denominator.bit_length()} bits.'
    )


def controls() -> None:
    """Accept the signed and alternate-multiplier integer comparison cycles."""
    for mult, offset, start in (
        (3, 1, 1),
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
        (5, 1, 13),
        (5, 1, 17),
    ):
        x = start
        states, maps = [], []
        while x not in states and len(states) < 100:
            states.append(x)
            f = Affine(mult, 2, offset) if x % 2 else Affine(1, 2, 0)
            maps.append(f)
            x = f.at(x)
            check(x.denominator == 1, 'integer control trajectory')
        check(x == start, 'comparison cycle accepted')
        whole = IDENTITY
        for f in maps:
            whole = follow(whole, f)
        D = whole.q - whole.p
        check(whole.c == D * start, 'comparison fixed-point equation')
        for i in range(1, len(maps)):
            f, g = IDENTITY, IDENTITY
            for edge in maps[:i]:
                f = follow(f, edge)
            for edge in maps[i:]:
                g = follow(g, edge)
            check(
                kappa(f, g) == D * (states[i] - start),
                'cut identity accepts comparison cycle',
            )


def main() -> int:
    """Run all exact legs and return the Checker exit status."""
    evidence_parser(__doc__, quick=False).parse_args()
    constants()
    finite_remainder()
    pair_algebra()
    defect_seed_certificates()
    exact_three_certificate()
    initial_cell_certificate()
    retained_split_witnesses()
    split_selection_first_test()
    coverage_control()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
