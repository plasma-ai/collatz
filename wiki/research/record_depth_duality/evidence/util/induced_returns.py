"""Exact deterministic pair gap maps between A returns; complete native masks."""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction

from .native import require
from .transport_checks import driver, edges, scalar

DELTA = sorted({4 * a + 3 * b for a in range(-2, 3) for b in range(-2, 3)})


def pair(z: int, kind: int) -> int | None:
    """Return the unique native half-gap endpoint, if defined."""
    P, Q, digits = (8, 9, range(-2, 3)) if kind == 1 else (32, 27, DELTA)
    vals = [(P * z + d) // Q for d in digits if (P * z + d) % Q == 0]
    require(len(vals) <= 1, 'induced_returns.py: len(vals) <= 1')
    return vals[0] if vals else None


def relative_return(gaps: tuple[int, ...], kind: int) -> Counter:
    """Transport relative offsets with their shared-base multiplicities."""
    cur = Counter({tuple(2 * g for g in gaps): 1})
    for e in [2] * kind + [1]:
        out = Counter()
        for state, mass in cur.items():
            for end in edges(state, e):
                out[end] += mass
        cur = out
    require(
        all(all(d % 2 == 0 for d in end) for end in cur),
        'induced_returns.py: all(all(d % 2 == 0 for d in end) for end in cur)',
    )
    return Counter({tuple(d // 2 for d in end): mass for end, mass in cur.items()})


def literal(gaps: tuple[int, ...], kind: int) -> Counter:
    """Enumerate every even lower residue independently."""
    Q = 3 ** (kind + 1)
    out = Counter()
    for r in range(Q):
        xs = [2 * r] + [2 * (r + d) for d in gaps]
        for e in [2] * kind + [1]:
            xs = [scalar(x, e) for x in xs]
            if None in xs:
                break
        else:
            out[tuple((x - xs[0]) // 2 for x in xs[1:])] += 1
    return out


def mask_check() -> dict:
    """Compare complete native masks with literal paths and pairwise tests."""
    summary = []
    for kind, Q in ((1, 9), (2, 27)):
        pair_mask = []
        triple_mask = []
        additive_pass = 0
        false_additive = []
        for z in range(Q):
            rel = relative_return((z,), kind)
            require(
                rel == literal((z,), kind), 'induced_returns.py: rel == literal((z,), kind)'
            )
            require(len(rel) <= 1, 'induced_returns.py: len(rel) <= 1')
            expected = pair(z, kind)
            require(
                set(rel) == (set() if expected is None else {(expected,)}),
                'induced_returns.py: set(rel) == (set() if expected is None else {(expected,)})',
            )
            if rel:
                pair_mask.append(z)
        for u in range(Q):
            for v in range(Q):
                rel = relative_return((u, v), kind)
                require(
                    rel == literal((u, v), kind),
                    'induced_returns.py: rel == literal((u, v), kind)',
                )
                require(len(rel) <= 1, 'induced_returns.py: len(rel) <= 1')
                pu, pv, pd = pair(u, kind), pair(v, kind), pair(v - u, kind)
                additive = None not in (pu, pv, pd) and pv - pu == pd
                if additive:
                    additive_pass += 1
                if rel:
                    require(additive, 'induced_returns.py: additive')
                    require(
                        set(rel) == {(pu, pv)}, 'induced_returns.py: set(rel) == {(pu, pv)}'
                    )
                    triple_mask.append([u, v])
                elif additive:
                    false_additive.append([u, v])
        summary.append(
            {
                'kind': kind,
                'Q': Q,
                'pair_mask': pair_mask,
                'triple_mask_size': len(triple_mask),
                'additive_pass': additive_pass,
                'false_additive': false_additive,
                'core_1_2': {
                    str(k): {str(t): m for t, m in relative_return((1, 2), k).items()}
                    for k in (1, 2)
                },
            }
        )
    # Several periods check translation covariance and strict increase on domains.
    for kind, Q, P in ((1, 9, 8), (2, 27, 32)):
        last = -1
        for z in range(1, 10001):
            out = pair(z, kind)
            if out is not None:
                require(out > last, 'induced_returns.py: out > last')
                last = out
                require(
                    pair(z + Q, kind) == out + P,
                    'induced_returns.py: pair(z + Q, kind) == out + P',
                )
    return {'kind': 'return_masks', 'delta': DELTA, 'summary': summary}


def induced_driver(n: int) -> Iterator[tuple[int, int]]:
    """Complete returns after the first A, initial phase retained."""
    word = driver(n)
    i = word.index(1)
    pos = i + 1
    while pos < n:
        end = pos
        while end < n and word[end] == 2:
            end += 1
        if end == n:
            return
        require(end - pos in (1, 2), 'induced_returns.py: end - pos in (1, 2)')
        yield end - pos, end + 1
        pos = end + 1


def off_core(M: int) -> dict:
    """Propagate all anchored original sources without height pruning."""
    # No confinement needed: a finite set of initial sources has unique images.
    cur = {z: z for z in range(3, M + 1)}
    last = None
    for k, (kind, letters) in enumerate(induced_driver(2000), 1):
        out = {}
        for z0, z in cur.items():
            image = pair(z, kind)
            if image is not None:
                require(image >= 3, 'induced_returns.py: image >= 3')
                out[z0] = image
        if cur:
            last = {
                'initials': list(cur) if len(cur) <= 10 else len(cur),
                'states': list(cur.values()) if len(cur) <= 10 else len(cur),
            }
        cur = out
        if not cur:
            return {
                'kind': 'off_core',
                'M': M,
                'death_return': k,
                'death_letter': letters,
                'last': last,
            }
    return {'kind': 'off_core', 'M': M, 'survivors': list(cur.items())[:20]}


def all_phases(M: int, nmax: int = 1000) -> dict:
    """Split exact phase cells and propagate all original source images."""
    # Phase t at an A return lies in [1,4/3). V below 9/8, U otherwise.
    arena = [
        (Fraction(1), Fraction(4, 3), Fraction(1), {z: z for z in range(3, M + 1)})
    ]
    rows = []
    last = None
    for n in range(1, nmax + 1):
        nxt = []
        for lo, hi, mult, states in arena:
            cut = Fraction(9, 8) / mult
            for a, b, kind, ratio in (
                (lo, min(hi, cut), 2, Fraction(32, 27)),
                (max(lo, cut), hi, 1, Fraction(8, 9)),
            ):
                if a >= b:
                    continue
                out = {}
                for z0, z in states.items():
                    end = pair(z, kind)
                    if end is not None:
                        require(end >= 3, 'induced_returns.py: end >= 3')
                        out[z0] = end
                if out:
                    nxt.append((a, b, mult * ratio, out))
        if not nxt:
            return {
                'kind': 'all_phase_off_core',
                'M': M,
                'death_return': n,
                'last': last,
                'samples': rows,
            }
        arena = nxt
        if n % 25 == 0:
            rows.append([n, len(arena), sum(len(a[3]) for a in arena)])
        if sum(len(a[3]) for a in arena) <= 12:
            last = [[str(a), str(b), str(m), list(s.items())] for a, b, m, s in arena]
    return {
        'kind': 'all_phase_off_core',
        'M': M,
        'remaining': len(arena),
        'samples': rows,
    }


def counterexamples() -> dict:
    """Check contraction, coalescence and unbounded-refund witnesses."""
    z = 9
    cycle = [z]
    for kind in (1, 2, 1):
        z = pair(z, kind)
        cycle.append(z)
    require(cycle == [9, 8, 10, 9], 'induced_returns.py: cycle == [9, 8, 10, 9]')
    traces = {}
    for r in range(27):
        xs = (2 * r, 2 * r + 10, 2 * r + 64)
        start = xs
        path = [(10, 64)]
        for e in (2, 2, 1):
            xs = tuple(scalar(x, e) for x in xs)
            if None in xs:
                break
            path.append((xs[1] - xs[0], xs[2] - xs[0]))
        else:
            require(path[-1] == (12, 76), 'induced_returns.py: path[-1] == (12, 76)')
            traces.setdefault(tuple(path), start)
    require(len(traces) == 2, 'induced_returns.py: len(traces) == 2')
    for h in range(2, 16, 2):
        z = (7 + 9 * 3**h) // 8
        require(8 * z == 7 + 9 * 3**h, 'induced_returns.py: 8 * z == 7 + 9 * 3**h')
        require(pair(z, 1) == 1 + 3**h, 'induced_returns.py: pair(z, 1) == 1 + 3**h')
        require((z - 1) % 3 != 0, 'induced_returns.py: (z - 1) % 3 != 0')
        require(
            (z - 2) % 9 == 0 and (z - 2) % 27 != 0,
            'induced_returns.py: (z - 2) % 9 == 0 and (z - 2) % 27 != 0',
        )
    return {
        'kind': 'local_shortcut_failures',
        'contracting_UVU_cycle': cycle,
        'coalescing_BBA': [
            {'start': start, 'relative_path': path} for path, start in traces.items()
        ],
        'valuation_refund_even_h': [2, 4, 6, 8, 10, 12, 14],
    }


def run() -> None:
    """Run the complete finite obligations for this module."""
    result = mask_check()
    require(
        [s['triple_mask_size'] for s in result['summary']] == [19, 349],
        'native triple masks',
    )
    require(
        [s['additive_pass'] for s in result['summary']] == [19, 367],
        'pairwise relaxation',
    )
    false = [
        (1, 2),
        (1, 12),
        (1, 16),
        (1, 26),
        (2, 1),
        (11, 12),
        (11, 26),
        (12, 1),
        (12, 11),
        (15, 16),
        (15, 26),
        (16, 1),
        (16, 15),
        (25, 26),
        (26, 1),
        (26, 11),
        (26, 15),
        (26, 25),
    ]
    require(
        result['summary'][1]['false_additive'] == [list(p) for p in false],
        'all eighteen false admissions',
    )
    require(result['summary'][0]['pair_mask'] == [0, 1, 2, 7, 8], 'U domain')
    require(
        result['summary'][1]['pair_mask']
        == [z for z in range(27) if z not in (3, 9, 18, 24)],
        'V domain',
    )
    counterexamples()
    native_controls()
    for bound in (96, 384, 1536, 6144, 24576, 98304):
        result = off_core(bound)
        require(result.get('death_return') == 65, 'anchored source census', bound)
        require(
            result['last'] == {'initials': [16], 'states': [18]}, 'anchored last source'
        )
    for bound in (24, 96, 384, 1536):
        result = all_phases(bound)
        require(result.get('death_return') == 70, 'complete phase source census', bound)


def native_controls() -> None:
    """Replay minus-three cycles and the rational order failure."""
    cycles = ((1,), (5, 7, 10), (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34))
    backwards = ((1,), (2, 1), (4, 1, 1, 2, 1, 1, 1))
    for cycle, expected in zip(cycles, backwards):
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            require(
                ((3 * x - 1) // 2 if x % 2 else x // 2) == y, 'minus-three native cycle'
            )
        exponents = []
        for x in cycle:
            if x % 2:
                v = 3 * x - 1
                exponent = 0
                while v % 2 == 0:
                    v //= 2
                    exponent += 1
                exponents.append(exponent)
        require(tuple(reversed(exponents)) == expected, 'backward odd exponents')

    def rational_b(x: Fraction) -> Fraction:
        """Operate on the current finite state."""
        residue = x.numerator * pow(x.denominator, -1, 3) % 3
        return (4 * x + (0, -1, 1)[residue]) / 3

    require(
        rational_b(Fraction(1, 5)) == Fraction(3, 5)
        and rational_b(Fraction(2, 5)) == Fraction(1, 5),
        'native rational order failure',
    )
