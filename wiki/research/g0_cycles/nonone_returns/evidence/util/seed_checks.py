"""Exact crossing-seed witnesses, inverse reductions and finite face checks.

The optional extended census reproduces the full finite seed and terminal-gap
domains. A guard raises rather than treating a partial component as closed.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Sequence
from fractions import Fraction as F
from itertools import product

from tools import Checker

from .order_grammar import GO, edges

State = tuple[int, int, int, int]


def native(
    x: int, word: Sequence[int], check: Checker, multiplier: int = 3, forcing: int = 1
) -> int:
    """Replay one literal integer word with its exact native valuations."""
    for a in word:
        n = multiplier * x + forcing
        valuation = (abs(n) & -abs(n)).bit_length() - 1
        check.check('literal native valuation', valuation == a)
        if valuation != a:
            raise ValueError('non-native witness')
        x = n // 2**a
    return x


def component(
    start: State,
    reverse: bool = False,
    allow_zero: bool = False,
    stop: State | None = None,
    crossing: bool = False,
) -> set[State]:
    """Exhaust every native edge, stopping only at declared boundary states."""
    seen = {start}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        if s == stop or (s[0] == 0 and s != start):
            continue
        for new, _, _ in edges(s, reverse, allow_zero):
            if crossing and s == start and new[1] >= 0:
                continue
            if new not in seen:
                seen.add(new)
                queue.append(new)
            if len(seen) > 200000:
                raise RuntimeError(f'incomplete component at {start}')
    return seen


def ordinary_families(check: Checker) -> None:
    """Check all-length family formulas, a completed switch and cycle controls."""
    for r in range(1, 129):
        d = 8 * r + 1
        x = (-73 * pow(17, -1, 2 ** (6 * r + 1))) % 2 ** (6 * r + 1)
        y = 2**d * x + 1
        xx = native(x, (1, 1, 2, 2) * r, check)
        yy = native(y, (2,) * (4 * r), check)
        dd = 6 * r + 1
        carry = 1 - 146 * (81**r - 64**r) // 17
        sigma = F(73, 17) * (F(81, 64) ** r - 1)
        check.check(
            'native unbounded drop and suffix saturation',
            x > 0
            and y > 0
            and carry < 0
            and yy - 2**dd * xx == carry
            and F(-carry, 2**dd) == sigma - F(1, 2**dd),
        )

    x, y = 12281345, 25755847648875
    left = (2,) * 4 + (1, 1, 2, 2) * 3
    right = (1, 2, 2) * 4 + (1, 1, 2, 2)
    xx, yy = native(x, left, check), native(y, right, check)
    check.check(
        'complete ordinary mixed switch',
        y == 2**21 * x + 419435
        and (xx, yy) == (7877827, 16520988760291)
        and yy - 2**21 * xx == -11888413,
    )
    xxx, yyy = native(xx, (1,), check), native(yy, (1,), check)
    check.check(
        'mixed switch has an actual continuation', yyy - 2**21 * xxx == -18881195
    )

    for d in range(6, 1001):
        for c in (23, 37, 29):
            for j in range(-1, 3):
                z = j * 2**d + c
                if z % 5 == 0 and z // 5 > 0 and 3 * (z // 5) + 1 < 2**d:
                    check.check('R1 seed interval forces shadow index one', j == 1)
    check.check('R1 shadow excludes a binary second row', (-pow(5, -1, 16)) % 16 == 3)
    for x, m, c, word in (
        (5, 3, -1, (1, 2)),
        (17, 3, -1, (1, 1, 1, 2, 1, 1, 4)),
        (-5, 3, 1, (1, 2)),
        (-17, 3, 1, (1, 1, 1, 2, 1, 1, 4)),
        (13, 5, 1, (1, 1, 5)),
        (17, 5, 1, (1, 3, 3)),
    ):
        check.check(
            'required signed and multiplier cycle control',
            native(x, word, check, m, c) == x,
        )


def strip3(n: int) -> int:
    """Remove the power of three from a nonzero integer's absolute value."""
    n = abs(n)
    while n and n % 3 == 0:
        n //= 3
    return n


def forms(m: int, c: int) -> tuple[int, int, int]:
    """Return the three fixed-mode affine forms."""
    return (m - c, 5 * m - 23 * c, 17 * m + 73 * c)


def common(start: State, word: Sequence[int]) -> State:
    """Follow a prescribed common native word in the paired carry graph."""
    s = start
    for a in word:
        rows = [t for t, e, f in edges(s) if (e, f) == (a, a)]
        if len(rows) != 1:
            raise ValueError('common word not native')
        s = rows[0]
    return s


def inverse_reduction(check: Checker) -> None:
    """Check every edge of the parametric inverse stage and its family."""
    path = common((5, -793, 0, 0), (1, 1, 2, 2))
    check.check('local cone counterexample', path == (5, -1039, 0, 0))
    check.check(
        'ordinary local cone lift',
        native(71, (1, 1, 2, 2), check) == 91
        and native(1479, (1, 1, 2, 2), check) == 1873,
    )
    for m, size in ((793, 2), (1039, 17)):
        states = component((5, -m, 0, 0), reverse=True)
        check.check(
            'local cone example is not seed-reachable',
            len(states) == size and all(s[1] < 0 for s in states),
        )

    macros = 0
    for d in range(2, 51, 2):
        c = 2**d - 1
        if c % 9 == 0:
            continue
        for u in range(5, 21):
            residue = (73 * c * pow(3**u, -1, 17)) % 17
            for extra in (100, 102):
                q = residue + 17 * (extra * c + residue % 2)
                m = (q * 3**u - 73 * c) // 17
                m2 = (16 * q * 3 ** (u - 2) - 143 * c) // 17
                m3 = (32 * q * 3 ** (u - 3) - 101 * c) // 17
                m4 = (64 * q * 3 ** (u - 4) - 73 * c) // 17
                stop = (d, -m4, 0, 0)
                states = component((d, -m, 0, 0), reverse=True, stop=stop)
                check.check(
                    'complete parametric inverse stage',
                    q % 2 == 0
                    and 17 * m + 73 * c == q * 3**u
                    and m2 % 9 == m3 % 9 == (-c) % 9
                    and stop in states
                    and len(states) == 18
                    and all(s[0] == d and s[1] < 0 for s in states),
                )
                macros += 1
    check.check('full macro test domain', macros == 544)

    for r in range(33):
        t = 9 + 16 * r
        z = 3**t
        m = (128 * z - 1095) // 17
        mid = common((4, -m, 0, 0), (1, 1, 2, 2))
        end = common(mid, (2, 2))
        before = [strip3(v) for v in forms(-mid[1], 15)]
        after = [strip3(v) for v in forms(-end[1], 15)]
        check.check(
            'unbounded native switch of stripped rank',
            min(before) == 2
            and min(after) == (3 * z - 25) // 136
            and after
            == [(3 * z - 25) // 136, (135 * z - 2485) // 136, (459 * z + 2975) // 136],
        )
        for q, u in ((128, t), (2, t + 4)):
            m = (q * 3**u - 1095) // 17
            count = (u - 1) // 4
            final_q = q * 64**count
            terminal = (3 * final_q - 1095) // 17
            states = component((4, -m, 0, 0), reverse=True)
            check.check(
                'complete inverse switch-family component',
                final_q == 2 ** (19 + 24 * r)
                and terminal % 9 == 0
                and terminal >= 92457
                and (4, -terminal, 0, 0) in states
                and len(states) == 17 * count + 2
                and all(s[0] == 4 and s[1] < 0 for s in states),
            )
    check.check(
        'ordinary stripped-rank switch lift',
        native(10695, (1, 1, 2, 2, 2, 2), check) == 7615
        and native(22983, (1, 1, 2, 2, 2, 2), check) == 16363,
    )


def cone_faces(check: Checker) -> None:
    """Exhaust the stated low-debt inverse cone-face domain."""
    count = biggest = 0
    for d in (1, 2, 3):
        for m in range(4**d + 1, 2001, 2):
            for p, q in product(range(4), repeat=2):
                states = component((d, -m, p, q), reverse=True)
                check.check(
                    'exhausted inverse cone face has no seed',
                    all(s[1] < 0 for s in states),
                )
                count += 1
                biggest = max(biggest, len(states))
    check.check('complete low-debt cone-face domain', count == 47328 and biggest == 100)


def rho(word: Sequence[int]) -> tuple[int, int]:
    """Return a word's exact affine numerator and division sum."""
    r = a = 0
    for e in word:
        r = 3 * r + 2**a
        a += e
    return r, a


def suffix_table(length: int) -> list[F]:
    """Compute the maximum suffix forcing at each length exactly."""
    best = {(q, 0): F(0) for q in range(4)}
    result = [F(0)]
    for m in range(1, length + 1):
        following = {}
        for (q, a), value in best.items():
            for (p, e), qq in GO.items():
                if qq == q:
                    v = value + F(3 ** (m - 1), 2 ** (a + e))
                    key = p, a + e
                    following[key] = max(following.get(key, F(0)), v)
        best = following
        result.append(max(best.values()))
    return result


def periodic_shadows(check: Checker) -> None:
    """Check grammar escape on the complete stated periodic-shadow domain."""
    cycles = []
    for length in range(1, 7):
        for labels in product(range(3), repeat=length):
            word = tuple(e for s in labels for e in (1,) * s + (2, 2))
            r, a = rho(word)
            delta = 2**a - 3 ** len(word)
            if delta > 0:
                y = F(r, delta)
                if y.denominator <= 3000:
                    cycles.append((y, word))
    tested = longest = 0
    witness = None
    for y, _word in cycles:
        q = y.denominator
        for j in range(1, q // 3 + 1, 2):
            if 3 * j >= q:
                continue
            tested += 1
            n = -j
            phases = set(range(4))
            accepted = []
            for _ in range(2000):
                numerator = 3 * n + q
                if numerator == 0:
                    break
                a = (abs(numerator) & -abs(numerator)).bit_length() - 1
                n = numerator // 2**a
                phases = {GO[p, a] for p in phases if (p, a) in GO}
                if not phases:
                    break
                accepted.append(a)
            else:
                raise RuntimeError('unresolved periodic shadow')
            if len(accepted) > longest:
                longest = len(accepted)
                witness = y, j, tuple(accepted)
    check.check(
        'complete periodic shadow domain and witness',
        len(cycles) == 28
        and tested == 1504
        and longest == 11
        and witness == (F(10105, 1753), 167, (2, 2, 2, 1, 1, 2, 2, 2, 2, 1, 2)),
    )


def pinch(check: Checker) -> None:
    """Compare the two-gap criterion with native cylinders and suffix bounds."""
    paths = {(p, ()) for p in range(4)}
    count = 0
    for k in range(1, 13):
        paths = {(GO[p, e], (*w, e)) for p, w in paths for e in (1, 2) if (p, e) in GO}
        if k < 2:
            continue
        by_counts = {}
        for w in {w for _, w in paths}:
            r, a = rho(w)
            if k < a <= 2 * k:
                modulus = 2 ** (a + 1)
                x = ((2**a - r) * pow(3, -k, modulus)) % modulus
                by_counts.setdefault(a, []).append((w, r, x))
        for a, words in by_counts.items():
            modulus = 2 ** (a + 1)
            for wa, ra, xa in words:
                for wb, rb, xb in words:
                    if wa == wb:
                        continue
                    u = (xb - xa) % modulus or modulus
                    fx = (3**k * xa + ra) // 2**a
                    fy = (3**k * (xa + u) + rb) // 2**a
                    numerator = ra - rb - 3**k * u
                    check.check(
                        'ordinary two-gap pinch equivalence',
                        (fx > fy) == (numerator > 0 and numerator % modulus == 0),
                    )
                    count += 1
    check.check('complete pinch pair domain', count == 19242)
    values = suffix_table(210)
    check.check(
        'suffix threshold for a million terminal half-gaps',
        max(values[:210]) <= 2000002 < values[210],
    )


def extended(check: Checker) -> None:
    """Complete finite components; no conclusion is drawn from a guard."""
    count = biggest = max_debt = 0
    for n in range(1, 1000001):
        for p in (1, 2):
            for q in (0, 3):
                states = component((0, -2 * n, p, q), reverse=True, allow_zero=True)
                check.check(
                    'terminal-gap component has no positive boundary',
                    not any(s[0] == 0 and s[1] > 0 for s in states),
                )
                count += 1
                biggest = max(biggest, len(states))
                max_debt = max(max_debt, max(s[0] for s in states))
        if n % 100000 == 0:
            print(f'completed terminal half-gaps through {n}', flush=True)
    check.check(
        'complete million-gap domain',
        count == 4000000 and biggest == 210 and max_debt == 8,
    )
    count = biggest = 0
    for d in range(3, 19):
        for carry in range(1, (2**d + 1) // 3, 2):
            if 3 * carry + 1 >= 2**d:
                continue
            for p, q in product(range(4), repeat=2):
                seed = (d, carry, p, q)
                back = component(seed, reverse=True, allow_zero=True)
                forward = component(seed, allow_zero=True, crossing=True)
                check.check(
                    'complete two-sided finite seed exclusion',
                    not any(s[0] == 0 for s in back | forward),
                )
                biggest = max(biggest, len(back), len(forward))
                if d <= 14:
                    check.check(
                        'seeded cone in the declared finite domain',
                        all(s[1] >= 0 or -s[1] < 4 ** s[0] for s in forward),
                    )
                count += 1
        print(f'completed crossing seeds through debt {d}', flush=True)
    check.check(
        'complete seed domain',
        count == 1397952 and biggest == 838,
        f'seeds={count}, largest={biggest}',
    )


def run(check: Checker, exhaustive: bool = False) -> None:
    """Run the retained finite checks, optionally including the large censuses."""
    ordinary_families(check)
    inverse_reduction(check)
    cone_faces(check)
    pinch(check)
    periodic_shadows(check)
    if exhaustive:
        extended(check)
