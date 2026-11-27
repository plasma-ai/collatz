"""Replay exact ordinary carry witnesses and the scoped cyclic repair controls.

All checks remain active under Python -O. The infinite conclusion comes from
the displayed formulas, not from extrapolating these finite replays.
"""

from __future__ import annotations

import importlib.util
from collections import defaultdict
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from types import ModuleType

from tools import Checker, evidence_parser

P = (0, 2, 2, 1, 0, 2)
CHUNKS = ((2, 2), (1, 2, 1, 1), (1, 1, 3, 1), (1, 1, 1), (2, 1), (1, 2, 2, 2))
STATES = ((14, 1), (14, 1), (28, 3), (28, 3), (112, 9), (224, 11), (112, -1))
OFFSETS = (0, 1, 5)


def native(n: int, multiplier: int = 3, forcing: int = 1) -> tuple[int, int]:
    """One exact native odd row, including signed controls."""
    z = multiplier * n + forcing
    if not z:
        raise ValueError('zero has no finite native valuation')
    a = (z & -z).bit_length() - 1
    return z // 2**a, a


def rho(word: tuple[int, ...]) -> int:
    """Compose the literal target numerator."""
    n = a = 0
    for e in word:
        n = 3 * n + 2**a
        a += e
    return n


def source_data(labels: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose the complete paired-source row."""
    k = a = d = 0
    for s in labels:
        d = 3 ** (s + 2) * d + 2**a * OFFSETS[s]
        k += s + 2
        a += s + 4
    return k, a, d


def symbolic_rows(check: Checker) -> None:
    """Check coefficient identities and the exact minimum inequalities."""
    for i, (s, word) in enumerate(zip(P, CHUNKS, strict=True)):
        p, b = STATES[i]
        pp, bb = STATES[i + 1]
        check.check('entry slope identity', F(pp) == p * F(2) ** (s + 4 - sum(word)))
        check.check(
            'entry constant identity',
            2 ** sum(word) * bb == 3 ** len(word) * b + rho(word) - p * OFFSETS[s],
        )
        check.check('aligned entry counts', len(word) == s + 2)
    check.check('complete entry source', source_data(P) == (19, 31, 443870704))
    target = sum(CHUNKS, ())
    check.check(
        'complete entry target',
        (len(target), sum(target), rho(target)) == (19, 28, 4783492933),
    )
    for p, b, s, word, pp, bb in (
        (14, 1, 2, (1, 2, 1, 1), 28, 3),
        (28, 3, 2, (1, 1, 3, 1), 28, 3),
        (28, 3, 0, (1, 4), 14, 1),
    ):
        check.check('minimum-prefix slope', pp == p * F(2) ** (s + 4 - sum(word)))
        check.check(
            'minimum-prefix intercept',
            2 ** sum(word) * bb == 3 ** len(word) * b + rho(word) - p * OFFSETS[s],
        )
    check.check('uniform growth lower bounds', 3**7 > 2**11 and 3**12 > 2**19)
    check.check('location of homogeneous minimum', F(81, 64) * F(81, 256) < 1)


def ordinary_family(check: Checker, r: int, guarded: bool) -> None:
    """Generate an integer cylinder and replay every source and target row."""
    prefix = (2,) * (6 * r + 10) + (0,) if guarded else ()
    labels = prefix + P + (0,) * (2 * r) + (2,) * r
    k_total, a_total, d_total = source_data(labels)
    modulus = 2**a_total
    w0 = (-d_total * pow(3**k_total, -1, modulus)) % modulus + modulus
    w, y, p, b = w0, 14 * w0 + 1, F(14), F(1)
    states = [(w, y, p, b)]
    chunks = []
    source_odd = [18 * w0 + 1]
    for s in labels:
        x = 18 * w + 1
        source_chunk = []
        for _ in range(s + 2):
            x, e = native(x)
            source_chunk.append(e)
            source_odd.append(x)
        check.check(
            'every native source exponent', tuple(source_chunk) == (1,) * s + (2, 2)
        )
        wn, remainder = divmod(3 ** (s + 2) * w + OFFSETS[s], 2 ** (s + 4))
        check.check(
            'ordinary source coordinate', remainder == 0 and x == 18 * wn + 1 and wn > 0
        )
        out = []
        for _ in range(s + 2):
            y, e = native(y)
            out.append(e)
            check.check('positive native target row', y > 0 and y % 2 == 1 and e >= 1)
        word = tuple(out)
        pp = p * F(2) ** (s + 4 - sum(word))
        bb = F(y) - pp * wn
        check.check(
            'integral affine chart', pp.denominator == bb.denominator == 1 and pp > 0
        )
        j = rho(word) + 2 ** sum(word) - 3 ** len(word)
        check.check(
            'legal defect sign', j >= 0 and (j == 0) == all(e == 1 for e in word)
        )
        v = F(states[-1][1] + 1) / p
        vv = F(y + 1) / pp
        check.check(
            'height-compensated exact recurrence',
            vv == F(3 ** (s + 2), 2 ** (s + 4)) * v + F(j, 2 ** (s + 4)) / p,
        )
        for q in (1, 16, 64, 257):
            res, nxt = w % q, wn % q
            t, tt = w // q, wn // q
            kap = F(3 ** (s + 2) * res + OFFSETS[s] - 2 ** (s + 4) * nxt, q)
            c, cc = p * res + b, pp * nxt + bb
            check.check(
                'fixed-modulus source carry',
                kap.denominator == 1 and 2 ** (s + 4) * tt == 3 ** (s + 2) * t + kap,
            )
            check.check(
                'full integer target seam',
                2 ** sum(word) * cc == 3 ** len(word) * c + rho(word) - p * q * kap,
            )
        chunks.append(word)
        w, p, b = wn, pp, bb
        states.append((w, y, p, b))
    base = len(prefix)
    check.check('minimum prefix restores chart', states[base][2:] == (14, 1))
    check.check(
        'entry chunks and chart',
        tuple(chunks[base : base + len(P)]) == CHUNKS
        and states[base + len(P)][2:] == (112, -1),
    )
    entry = base + len(P) + 2 * r
    wi, yi, pi, bi = states[entry]
    check.check('zero-run state', pi == 112 * 4 ** (2 * r) and bi == -1 and wi % 2 == 1)
    runway = ((yi + 1) & -(yi + 1)).bit_length() - 1
    check.check('exact exponent-one runway', runway == 4 + 4 * r)
    check.check(
        'zero-run native words',
        all(word == (1, 1) for word in chunks[base + len(P) : entry]),
    )
    check.check(
        'final native words', all(word == (1, 1, 1, 1) for word in chunks[entry:])
    )
    dr, rem = divmod(5 * (81**r - 64**r), 17)
    check.check('integer repeated offset', rem == 0 and dr > 0 and dr % 2 == 1)
    check.check(
        'all-length final chart', p == 112 * 4 ** (3 * r) and b == -1 - 112 * dr
    )
    check.check(
        'unbounded-carry formula',
        b / p == -F(5, 17) * (F(81, 64) ** r - 1) - F(1, 112 * 4 ** (3 * r)),
    )
    invariant = F(wi) / (wi + F(5, 17))
    for ww, yy, pp, bb in states[entry:]:
        check.check(
            'projective invariant at every cut',
            (ww + (bb + 1) / pp) / (ww + F(5, 17)) == invariant,
        )
        check.check('positive actual target', yy > 0)
    if guarded:
        check.check(
            'all odd source states above initial minimum',
            all(x > source_odd[0] for x in source_odd[1:]),
        )
        check.check(
            'guarded exact counts',
            (k_total, a_total, sum(map(sum, chunks)))
            == (32 * r + 61, 50 * r + 95, 44 * r + 92),
        )
    else:
        check.check(
            'bare exact counts',
            (k_total, a_total, sum(map(sum, chunks)))
            == (8 * r + 19, 14 * r + 31, 8 * r + 28),
        )
    if r == 32:
        check.check(
            'retained carry fixture',
            (F(w % 64) + b / p) // 64 == (-8 if guarded else -9),
        )
    check.check(
        'all slopes and intercepts integral',
        all(pp.denominator == bb.denominator == 1 for _, _, pp, bb in states),
    )


def load(name: str, path: Path) -> ModuleType:
    """Load one retained dictionary by its repository path."""
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f'cannot load retained graph: {path}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def first_nonone_return(check: Checker, r: int) -> None:
    """Test the exact first compressed return without assuming phase repayment."""
    labels = (2,) * (6 * r + 10) + (0,) + P + (0,) * (2 * r) + (2,) * (r + 1)
    k, a, d = source_data(labels)
    modulus = 2**a
    w0 = (-d * pow(3**k, -1, modulus)) % modulus + modulus
    y = 14 * w0 + 1
    word = []
    for _ in range(k):
        y, e = native(y)
        word.append(e)
    wend, rem = divmod(3**k * w0 + d, 2**a)
    dr = 5 * (81 ** (r + 1) - 64 ** (r + 1)) // 17
    pp = 112 * 4 ** (3 * r)
    bb = -F(1 + 7 * dr, 4)
    check.check('first non-one chunk', tuple(word[-4:]) == (1, 1, 1, 3))
    check.check('phase unchanged at first non-one return', a - sum(word) == 3 + 6 * r)
    check.check(
        'first return remains ordinary',
        rem == 0 and bb.denominator == 1 and y == pp * wend + bb and y > 0,
    )
    check.check('first-return constant residue', dr % 8 == 5 and bb < -1)


def cyclic_controls(check: Checker) -> None:
    """Rebuild the declared finite failures and native cycle controls."""
    root = Path(__file__).resolve().parents[2]
    new = load(
        'carry_comparison_c14',
        root / 'L2934_paired_count_transfer_component/evidence/main.py',
    )
    old = load(
        'carry_comparison_c29',
        root / 'L2930_paired_phase_state_descent/evidence/graph.py',
    )
    word = tuple(e for s in new.V7 for e in (1,) * s + (2, 2))
    delta = 2 ** sum(word) - 3 ** len(word)
    x0 = F(rho(word), delta)
    w = (x0 - 1) / 18
    cuts = []
    for s in new.V7:
        cuts.append(w)
        w = (3 ** (s + 2) * w + OFFSETS[s]) / 2 ** (s + 4)
    cut = min(range(len(cuts)), key=cuts.__getitem__)
    labels = new.V7[cut:] + new.V7[:cut]
    for states, edges in ((new.STATES, new.build()), old.build()):
        by = defaultdict(list)
        for u, v, s, _ in edges:
            by[u, s].append(v)
        relation = []
        for start in states:
            current = {start}
            for s in labels:
                current = {v for u in current for v in by[u, s]}
            relation.extend((start, end) for end in current)
        check.check('V7 entire one-lap relation empty', relation == [])
    cases = {
        'S2': new.S2,
        'V7': new.V7,
        'W': (0, 1, 1, 2, 2, 1, 1, 2, 2, 1, 2, 2),
        'S1': (1, 0, 2, 1, 1, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1),
    }
    result = {}
    for name, ss in cases.items():
        k, a, d = source_data(ss)
        w = F(d, 2**a - 3**k)
        starts = closed = 0
        for s in ss:
            for c, b in ((14, 1), (29, -2)):
                y = c * w + b
                if y <= 0 or y.numerator % 2 == 0 or gcd(y.denominator, 6) != 1:
                    continue
                starts += 1
                n, den = y.numerator, y.denominator
                n0 = n
                for _ in range(k):
                    n, _ = native(n, forcing=den)
                closed += n == n0
            w = (3 ** (s + 2) * w + OFFSETS[s]) / 2 ** (s + 4)
        result[name] = starts, closed
    check.check(
        'whole-fold residual failures',
        result['V7'] == (33, 0) and result['W'] == (23, 0),
    )
    check.check(
        'whole-fold positive calibrations',
        result['S2'] == (32, 5) and result['S1'] == (33, 12),
    )
    for multiplier, forcing, cycle in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
        (3, 1, (-1,)),
        (3, 1, (-5, -7)),
        (3, 1, (-17, -25, -37, -55, -41, -61, -91)),
    ):
        for i, n in enumerate(cycle):
            nxt, e = native(n, multiplier, forcing)
            check.check(
                'native signed or multiplier control',
                nxt == cycle[(i + 1) % len(cycle)] and e >= 1,
            )


def main() -> int:
    """Run every exact witness and return the common checker status."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    symbolic_rows(check)
    for r in (1, 2, 4, 8, 16, 32):
        ordinary_family(check, r, False)
        ordinary_family(check, r, True)
        first_nonone_return(check, r)
    cyclic_controls(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
