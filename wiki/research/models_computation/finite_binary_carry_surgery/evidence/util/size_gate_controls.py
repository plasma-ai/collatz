"""Reconstruct complete bounded cycles for the decisive native controls."""

from __future__ import annotations

from math import gcd

from .selection_probe import data, orbit, require


def cycles(s: int, maximum: int) -> list[list[int]]:
    """Exhaust the entire bounded positive integer functional graph."""
    done = bytearray(maximum + 1)
    result = []
    for start in range(1, maximum + 1):
        if done[start]:
            continue
        x = start
        seen = {}
        path = []
        while 0 < x <= maximum and (not done[x]) and (x not in seen):
            seen[x] = len(path)
            path.append(x)
            x = (3 * x + s) // 2 if x % 2 else x // 2
        if x in seen:
            c = path[seen[x] :]
            j = c.index(min(c))
            c = c[j:] + c[:j]
            result.append(c)
        for n in path:
            done[n] = 1
    return sorted(result)


def run_checks() -> list[dict[str, object]]:
    """Verify both native size-gate fixtures and the small unit-start bound."""
    out = []
    for s, start, counts in [(71, 3985, (27, 17)), (2617, 10339, (15, 9))]:
        source = orbit(s, start)
        M = max(source)
        require((len(source), sum(n % 2 for n in source)) == counts, 'source type')
        all_cycles = cycles(s, M)
        heavy = [c for c in all_cycles if 2 * sum(n % 2 for n in c) > len(c)]
        require(heavy == [source], 'unique heavy cycle up to source maximum')
        if s == 71:
            require(min(source) > 25 * s, 'refutes the fixed 25s gate')
            require(len(all_cycles) == 4, 'exact smaller cycle count at 71')
            a, n, q = data(tuple(x % 2 for x in source))
            require(
                (q - a, n, gcd(n, q - a)) == (5077565, 284987275, 71515),
                'exact whole-word 71 conductor',
            )
        else:
            require(all_cycles == [[2617, 5234], source], 'perfect native control')
        out.append({'s': s, 'maximum': M, 'source': source, 'cycles': all_cycles})
    for n in range(1, 57):
        x = n
        seen = set()
        while x != 1:
            require(x not in seen, 'finite unit minimum verification')
            seen.add(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    out.append({'unit_starts_checked': [1, 56]})
    return out
