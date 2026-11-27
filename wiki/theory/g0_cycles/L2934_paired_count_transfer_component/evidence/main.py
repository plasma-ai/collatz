"""Rebuild the declared G14 graph and exact calibration data in a few seconds.

No finite search is interpreted as coverage of all ordinary source words.
Run from the repository root with uv run --no-sync python -O <this path>.
"""

from __future__ import annotations

import importlib.util
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

STATES = (
    (-1, 1, 1),
    (-1, 1, 2),
    (0, 0, 1),
    (0, 1, 5),
    (1, 0, 1),
    (1, 0, 3),
    (1, 1, 7),
    (2, -1, 1),
)
S2 = (0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1)
V7 = (1, 1, 1, 2, 2, 0, 1, 1, 2, 2, 1, 1, 2, 2, 1, 2, 2)


@lru_cache(None)
def words(k: int, a: int) -> tuple[tuple[int, ...], ...]:
    """Every positive composition, including every boundary case."""
    if k == 1:
        return ((a,),) if a >= 1 else ()
    if k < 1 or a < k:
        return ()
    return tuple(
        (e, *tail) for e in range(1, a - k + 2) for tail in words(k - 1, a - e)
    )


def rho(word: tuple[int, ...]) -> int:
    """Compute the complete affine numerator by exact forward composition."""
    n = a = 0
    for e in word:
        n = 3 * n + 2**a
        a += e
    return n


def branch(word: tuple[int, ...], x: F) -> F:
    """Apply a literal exponent word to an exact rational value."""
    for e in word:
        x = (3 * x + 1) / 2**e
    return x


def build() -> list[tuple]:
    """Enumerate every literal edge between the eight declared states."""
    edges = []
    for u in STATES:
        h, j, b = u
        for v in STATES:
            hh, jj, bb = v
            for s in range(3):
                k, a = s + 2 + jj - j, s + 4 + h - hh
                expected = (
                    F(2) ** a * bb
                    - F(3) ** k * b
                    + 14 * F(2) ** h * F(3) ** jj * (0, 1, 5)[s]
                )
                edges.extend(
                    (u, v, s, word) for word in words(k, a) if rho(word) == expected
                )
    return edges


def accepts(edges: list[tuple], labels: tuple[int, ...]) -> bool:
    """Test one-lap closure with at least one strict block-saving edge."""
    by = defaultdict(list)
    for u, v, s, word in edges:
        by[u, s].append((v, max(word) >= 3))
    for start in STATES:
        current = {(start, False)}
        for s in labels:
            current = {(v, hit or mark) for u, hit in current for v, mark in by[u, s]}
        if (start, True) in current:
            return True
    return False


def main() -> int:
    """Replay the component, calibration paths and scoped repair controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    edges = build()
    check.check('all declared edges', len(edges) == 37 and len(set(edges)) == 37)
    for u, v, s, target in edges:
        for w in (F(0), F(1)):
            left = branch(target, 14 * F(2) ** u[0] * F(3) ** u[1] * w + u[2])
            wn = (3 ** (s + 2) * w + (0, 1, 5)[s]) / 2 ** (s + 4)
            right = 14 * F(2) ** v[0] * F(3) ** v[1] * wn + v[2]
            check.check('independent affine identity', left == right)
    for a in range(1, 4):
        for b in range(1, 4):
            for labels in (
                (0,),
                (1,),
                (2,) * a + (0,),
                (2,) * a + (1, 2),
                (2,) * a + (1, 1) + (0,) * b + (1,),
            ):
                check.check(
                    'generator marked path', accepts(edges, labels) == any(labels)
                )
    names = dict(zip('ABCDEFGH', STATES, strict=True))
    route = 'AECB DGBBDDDDDGBDGA'.replace(' ', '')
    output = []
    selected = []
    for i, s in enumerate(S2):
        options = [
            e for e in edges if e[:3] == (names[route[i]], names[route[i + 1]], s)
        ]
        check.check('S2 unique displayed edge', len(options) == 1)
        if len(options) != 1:
            return check.finish()
        selected.append(options[0])
        output.extend(options[0][3])
    source = tuple(e for s in S2 for e in (1,) * s + (2, 2))
    target = tuple(output)
    delta = 2 ** sum(source) - 3 ** len(source)
    x = F(rho(source), delta)
    w = (x - 1) / 18
    y = 21 * w + 1
    check.check(
        'S2 full return and counts',
        branch(target, y) == y and (len(target), sum(target)) == (58, 92),
    )
    check.check('S2 denominator containment', x.denominator % y.denominator == 0)
    check.check(
        'S2 strict block count', sum(e > 1 for e in target) < sum(e > 1 for e in source)
    )
    check.check('S2 accepted', accepts(edges, S2))
    check.check('V7 finite dictionary rejection', not accepts(edges, V7))
    old_path = (
        Path(__file__).resolve().parents[2]
        / 'L2930_paired_phase_state_descent/evidence/graph.py'
    )
    spec = importlib.util.spec_from_file_location('comparison_graph', old_path)
    if spec is None or spec.loader is None:
        raise RuntimeError('cannot read the stated comparison graph')
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    old_states, old_edges = old.build()
    check.check(
        'comparison graph definition', (len(old_states), len(old_edges)) == (182, 681)
    )
    check.check(
        'V7 comparison rejection', old.accept(old_states, old_edges, list(V7)) is None
    )
    vword = tuple(e for s in V7 for e in (1,) * s + (2, 2))
    vd = 2 ** sum(vword) - 3 ** len(vword)
    vx = F(rho(vword), vd)
    values = []
    for e in vword:
        values.append(vx)
        vx = (3 * vx + 1) / 2**e
    check.check(
        'V7 primitive seven residual',
        (len(vword), sum(vword)) == (58, 92)
        and gcd(vd, rho(vword)) == 7
        and vd == 241631459895276264674893207
        and all(
            vword != vword[:d] * (len(vword) // d)
            for d in range(1, len(vword))
            if len(vword) % d == 0
        ),
    )
    check.check(
        'V7 exact minimum',
        min(values) == F(6560937629413540667099215063, 34518779985039466382127601),
    )
    seams = []
    for u in STATES:
        pu = 14 * F(2) ** u[0] * F(3) ** u[1]
        for v in old_states:
            pv = 29 * F(2) ** v[0] * F(3) ** v[1]
            check.check('different slope classes', pu != pv)
            w = F(v[2] - u[2], pu - pv)
            if w.denominator == 1 and w >= 2:
                value = initial = 18 * w.numerator + 1
                for _ in range(2000):
                    if value == 1:
                        break
                    value = 3 * value + 1
                    value //= abs(value) & -abs(value)
                check.check('every integer seam is in the trivial basin', value == 1)
                seams.append(initial)
    check.check('complete finite seam count', len(seams) == 53 and max(seams) == 577)
    windows = (
        (
            (1, 0, 1, 1),
            (173037, 146000, 82125, 69293, 58466),
            ((0, 0, 46), (1, 0, 77), (2, -1, 29), (2, 0, 73), (0, 0, 15)),
            ((1, 1, 2), (3,), (2, 1, 1, 1), (3, 2, 2)),
            (-7, F(51, 64)),
        ),
        (
            (1, 0, 1, 2),
            (664557, 560720, 315405, 266123, 336812),
            ((0, 0, -56), (0, 0, -47), (2, -1, -35), (2, 0, -89), (0, 0, -29)),
            ((2, 2, 1), (2,), (2, 1, 1, 1), (1, 5, 1, 1)),
            (-8, F(33, 64)),
        ),
    )
    for labels, ws, phases, chunks, expected_end in windows:
        k = a = 0
        for i, s in enumerate(labels):
            check.check(
                'ordinary source window',
                2 ** (s + 4) * ws[i + 1] == 3 ** (s + 2) * ws[i] + (0, 1, 5)[s],
            )
            u, v, target = phases[i], phases[i + 1], chunks[i]
            for w in (F(0), F(1)):
                wn = (3 ** (s + 2) * w + (0, 1, 5)[s]) / 2 ** (s + 4)
                check.check(
                    'count-changing window identity',
                    branch(target, 29 * F(2) ** u[0] * F(3) ** u[1] * w + u[2])
                    == 29 * F(2) ** v[0] * F(3) ** v[1] * wn + v[2],
                )
            k += s + 2
            a += s + 4
        flat = tuple(e for word in chunks for e in word)
        check.check(
            'open strict window counters',
            len(flat) == k
            and sum(flat) == a
            and sum(e > 1 for e in flat) < 2 * len(labels)
            and phases[-1] != phases[0],
        )
        value = 29 * ws[0] - 2
        out = []
        for _ in range(k):
            n = 3 * value + 1
            e = (n & -n).bit_length() - 1
            value = n // 2**e
            out.append(e)
        h = a - sum(out)
        b = F(value) - 29 * F(2) ** h * ws[-1]
        check.check('exact fractional-intercept repair', (h, b) == expected_end)
    for w in (F(0), F(1)):
        check.check(
            'long-zero phase transport',
            branch((1, 1, 2, 3, 4), 84 * w + 7) == 56 * F(9, 16) ** 3 * w + 1,
        )
    for multiplier, forcing, initial in (
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ):
        value = initial
        seen = set()
        for _ in range(1000):
            if value in seen:
                break
            seen.add(value)
            n = multiplier * value + forcing
            e = (abs(n) & -abs(n)).bit_length() - 1
            if e < 1:
                break
            value = n // 2**e
        check.check('native literal control closes', value == initial)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
