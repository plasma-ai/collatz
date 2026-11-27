"""Exact correction costs, parity-switch transport, and closed-output tests."""

from __future__ import annotations

from fractions import Fraction

from .corrected_gap_graphs import graph_cycles
from .selection_probe import orbit, require


def step(s: int, n: int) -> int:
    """Evaluate the literal native shortcut on an integer."""
    return (3 * n + s) // 2 if n % 2 else n // 2


def costs(
    s: int, source: list[int], cap: int, matched: bool
) -> dict[int, tuple[int, int, int, int, int]]:
    """Minimize correction magnitude in the complete declared sparse class."""
    maximum = max(source)
    values = {}
    for x in source:
        for z in source:
            a, power = (0, 1)
            while power * z < x + cap * s:
                base = x - power * z
                lo = max(-cap, (1 - base + s - 1) // s)
                hi = min(cap, (maximum - 1 - base) // s)
                for c in range(lo, hi + 1):
                    y = base + c * s
                    if matched and y % 2 != x % 2:
                        continue
                    v = (abs(c), x, z, a, c)
                    if y not in values or v < values[y]:
                        values[y] = v
                a += 1
                power *= 3
    return values


def analyze_fixture(s: int, start: int, cap: int = 64) -> dict[str, object]:
    """Compare all smaller heavy cycles with their exact correction minima."""
    source = orbit(s, start)
    maximum = max(source)
    complete_cycles = graph_cycles(s, set(range(1, maximum)))
    heavy = [v for v in complete_cycles if 2 * sum(n % 2 for n in v) > len(v)]
    variants = []
    for matched in [False, True]:
        rho = costs(s, source, cap, matched)
        certificates = []
        for v in heavy:
            if not all(n in rho for n in v):
                certificates.append(
                    {'min': min(v), 'missing': sum(n not in rho for n in v)}
                )
                continue
            bound = max(rho[n][0] for n in v)
            certificates.append(
                {
                    'min': min(v),
                    'maximum': max(v),
                    'p': len(v),
                    'k': sum(n % 2 for n in v),
                    'bound': bound,
                    'witnesses': [
                        {
                            'y': n,
                            'cost': rho[n][0],
                            'x': rho[n][1],
                            'z': rho[n][2],
                            'a': rho[n][3],
                            'c': rho[n][4],
                        }
                        for n in v
                    ],
                }
            )
        increases = []
        for y, witness in sorted(rho.items()):
            yp = step(s, y)
            if yp in rho and rho[yp][0] > witness[0]:
                increases.append(
                    {
                        'y': y,
                        'successor': yp,
                        'cost': witness[0],
                        'next_cost': rho[yp][0],
                    }
                )
        variants.append(
            {
                'matched': matched,
                'represented': len(rho),
                'heavy_outputs': certificates,
                'first_cost_increases': increases[:8],
            }
        )
    return {
        's': s,
        'source_min': min(source),
        'source_max': maximum,
        'cap': cap,
        'variants': variants,
    }


def transport_tests() -> dict[str, object]:
    """Check general gap transport and its exact integer branch-switch criterion."""
    count = 0
    switched = 0
    native_noninteger = None
    for s, labels in [
        (1, list(range(1, 100))),
        (5, orbit(5, 19)),
        (71, orbit(71, 3985)),
        (2617, orbit(2617, 10339)),
    ]:
        for x in labels:
            for z in labels:
                for a in range(3):
                    for c in range(-3, 4):
                        y = x - 3**a * z + c * s
                        if y <= 0:
                            continue
                        e, r, q = (y % 2, x % 2, z % 2)
                        ap = a + e - q
                        if ap < 0:
                            continue
                        cp = (
                            Fraction((1 + 2 * e) * c + 3**ap * q + e - r, 1)
                            + Fraction(2 * (e - r) * x, s)
                        ) / 2
                        require(
                            step(s, y) == step(s, x) - 3**ap * step(s, z) + cp * s,
                            'general exact correction transport',
                        )
                        require(
                            (cp.denominator == 1) == (e == r or x % s == 0),
                            'integer branch-switch criterion',
                        )
                        count += 1
                        if e != r:
                            switched += 1
                            if (
                                s > 1
                                and cp.denominator != 1
                                and (native_noninteger is None)
                            ):
                                native_noninteger = {
                                    's': s,
                                    'x': x,
                                    'z': z,
                                    'a': a,
                                    'c': c,
                                    'y': y,
                                    'ap': ap,
                                    'cp': str(cp),
                                    'yp': step(s, y),
                                }
    return {
        'checks': count,
        'switched': switched,
        'native_noninteger': native_noninteger,
    }


def unit_path_cost_test() -> dict[str, object]:
    """Verify optimal correction increases on explicit finite unit paths."""
    source = []
    x = 27
    while x not in source:
        source.append(x)
        x = step(1, x)
    require(
        x == 2 and len(source) == 71, 'declared finite unit path ending at terminal'
    )
    result = []
    for matched, y in [(False, 489), (True, 200)]:
        rho = costs(1, source, 64, matched)
        yp = step(1, y)
        require(
            (rho[y][0], rho[yp][0]) == (0, 1), 'optimal cost can increase on unit rows'
        )
        result.append(
            {
                'matched': matched,
                'y': y,
                'successor': yp,
                'witness': rho[y],
                'successor_witness': rho[yp],
            }
        )
    return {'start': 27, 'labels': source, 'maximum': max(source), 'witnesses': result}
