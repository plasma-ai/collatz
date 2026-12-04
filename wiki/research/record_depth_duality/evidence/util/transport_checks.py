"""Exact native transport, span dictionary and repeated-correction checks.

All counts include paths with multiplicity unless explicitly called support.
No asymptotic conclusion is inferred. Run under the memory wrapper.
"""

from __future__ import annotations

import itertools
from collections import Counter
from collections.abc import Iterator

from .native import require


def driver(n: int) -> list[int]:
    """Construct the anchored critical exponent word by integer powers."""
    lengths = [0] + [(3**j).bit_length() for j in range(1, n + 1)]
    return [lengths[j + 1] - lengths[j] for j in range(n)]


def scalar(x: int, e: int) -> int | None:
    """Apply the native single-integer map with its A guard."""
    if e == 1:
        return 2 * x // 3 if x % 3 == 0 else None
    return (4 * x + 1) // 3


def edges(gaps: tuple[int, ...], e: int) -> Iterator[tuple[int, ...]]:
    """Enumerate relative edges using one shared lower residue."""
    if e == 1:
        if all(g % 3 == 0 for g in gaps):
            yield tuple(2 * g // 3 for g in gaps)
        return
    for r in range(3):
        yield tuple((4 * (r + g) + 1) // 3 - (4 * r + 1) // 3 for g in gaps)


def transport(cur: Counter, e: int, lo: int, hi: int) -> Counter:
    """Advance the whole endpoint-mass dictionary with diameter guards."""
    out = Counter()
    for gaps, mass in cur.items():
        for end in edges(gaps, e):
            if lo <= end[-1] <= hi:
                out[end] += mass
    return out


def exact_interfaces() -> dict:
    """Compare the span dictionary and all declared literal mass transfers."""
    # The B pair support is the 4/3 span automaton translated by one.
    for d in range(1, 1001):
        native = {end[0] - 1 for end in edges((d,), 2)}
        span = {
            (4 * (d - 1) + a) // 3 for a in range(-1, 4) if (4 * (d - 1) + a) % 3 == 0
        }
        require(native == span, 'transport_checks.py: native == span')
        for end, mult in Counter(edges((d,), 2)).items():
            eta = 3 * end[0] - 4 * d
            require(mult == 3 - abs(eta), 'transport_checks.py: mult == 3 - abs(eta)')
    # Every complete length <= 5 binary word, literal bases versus the arena.
    tests = 0
    for n in range(1, 6):
        for w in itertools.product((1, 2), repeat=n):
            M = 8
            starts = [(u, v) for v in range(2, M + 1) for u in range(1, v)]
            arena = Counter(dict.fromkeys(starts, 1))
            for e in w:
                arena = transport(arena, e, 1, M)
            literal = Counter()
            for u, v in starts:
                for x in range(3**n):
                    path = [x, x + u, x + v]
                    for e in w:
                        path = [scalar(a, e) for a in path]
                        if None in path or path[-1] - path[0] > M:
                            break
                    else:
                        literal[path[1] - path[0], path[2] - path[0]] += 1
            require(arena == literal, (w, arena, literal))
            tests += 1
    return {
        'kind': 'interfaces',
        'B_span_gaps': 1000,
        'literal_complete_words': tests,
        'ordinary_tree_counterexample': {
            'gap': 2,
            'native_next_gaps': [2, 3],
            'ordinary_tree_next_gaps': [3],
        },
    }


def block_patterns(start: tuple[int, ...], q: int = 41, copies: int = 2) -> dict:
    """One exact full ordinary integer triple, not free independent residues."""
    word = driver(q + 1)[1:] * copies
    xs = tuple(start)
    pats = []
    boundaries = [tuple(x - xs[0] for x in xs[1:])]
    pattern = []
    for n, e in enumerate(word, 1):
        if e == 1 and any(x % 3 for x in xs):
            return {
                'start': start,
                'death': n,
                'boundaries': boundaries,
                'patterns': pats,
                'last': xs,
            }
        label = tuple(0 if e == 1 else (0, -1, 1)[x % 3] for x in xs)
        pattern.append(label)
        xs = tuple(scalar(x, e) for x in xs)
        if n % q == 0:
            pats.append(pattern)
            pattern = []
            boundaries.append(tuple(x - xs[0] for x in xs[1:]))
    return {
        'start': start,
        'death': None,
        'boundaries': boundaries,
        'patterns': pats,
        'last': xs,
    }


def repeated_correction_test() -> dict:
    """Check two equal correction patterns and the resulting divisibility."""
    # Enough initial powers of three make every chosen correction zero.
    q = 41
    start = (3 ** (2 * q), 2 * 3 ** (2 * q), 3 * 3 ** (2 * q))
    r = block_patterns(start, q)
    require(r['death'] is None, 'transport_checks.py: r["death"] is None')
    require(
        r['patterns'][0] == r['patterns'][1],
        'transport_checks.py: r["patterns"][0] == r["patterns"][1]',
    )
    ds = r['boundaries']
    delta = [ds[1][j] - ds[0][j] for j in (0, 1)]
    require(
        all(z % 3**q == 0 for z in delta),
        'transport_checks.py: all(z % 3**q == 0 for z in delta)',
    )
    return {
        'kind': 'BDL_zero_correction',
        'q': q,
        'boundaries': ds,
        'delta_divisible_by_3q': True,
    }


def reverse_edges(gaps: tuple[int, ...], e: int) -> Iterator[tuple[int, ...]]:
    """Time reverse, enumerating one common output residue."""
    modulus = 2**e
    for r in range(modulus):
        xs = [r] + [r + g for g in gaps]
        if e == 1:
            if any(x % 2 for x in xs):
                continue
            ys = [3 * x // 2 for x in xs]
        else:
            if any(x % 4 == 2 for x in xs):
                continue
            ys = [(3 * x + 1) // 4 for x in xs]
        yield tuple(y - ys[0] for y in ys[1:])


def bidirectional_test() -> dict:
    """Check reversal of all declared native relative edges."""
    # Match full source, terminal, and residue counts for one-letter relations.
    # Forward multiplicities and reverse multiplicities need not agree:
    # their lower-base moduli are respectively 3 and 2**e.
    checks = 0
    for e in (1, 2):
        for v in range(2, 40):
            for u in range(1, v):
                for end in edges((u, v), e):
                    require(
                        (u, v) in set(reverse_edges(end, e)),
                        'transport_checks.py: (u, v) in set(reverse_edges(end, e))',
                    )
                    checks += 1
    return {'kind': 'bidirectional', 'edges_checked': checks}


def run() -> None:
    """Run the complete finite obligations for this module."""
    result = exact_interfaces()
    require(result['literal_complete_words'] == 62, 'complete binary-word census')
    result = bidirectional_test()
    require(
        result['edges_checked'] == 3 * (39 * 38 // 2) + (13 * 12 // 2),
        'complete reverse-edge check',
    )
    repeated_correction_test()
