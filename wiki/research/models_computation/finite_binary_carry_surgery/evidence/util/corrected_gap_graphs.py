"""First tests of source gap states with their unit correction retained."""

from __future__ import annotations

from .selection_probe import orbit, require


def graph_cycles(s: int, values: set[int]) -> list[list[int]]:
    """Extract all literal cycles in the specified finite set of integer labels."""
    done = set()
    found = []
    for start in sorted(values):
        if start in done:
            continue
        x = start
        path = []
        index = {}
        while x in values and x not in done and (x not in index):
            index[x] = len(path)
            path.append(x)
            x = (3 * x + s) // 2 if x % 2 else x // 2
        if x in index:
            cycle = path[index[x] :]
            j = cycle.index(min(cycle))
            cycle = cycle[j:] + cycle[:j]
            found.append(cycle)
        done.update(path)
    return sorted(found)


def test() -> dict[str, object]:
    """Check corrected gap graphs and the uncorrected transport failure."""
    result = []
    transition_checks = 0
    for s, start in [
        (5, 19),
        (5, 23),
        (13, 131),
        (119, 125),
        (283, 821),
        (71, 3985),
        (2617, 10339),
    ]:
        source = orbit(s, start)
        M = max(source)
        for bound in (0, 1, 2, 4, 8, 16, 32):
            values = set()
            for x in source:
                for z in source:
                    power = 1
                    while power * z < x + bound * s:
                        for c in range(-bound, bound + 1):
                            y = x - power * z + c * s
                            if 0 < y < M:
                                values.add(y)
                        power *= 3
            cyc = graph_cycles(s, values)
            heavy = [v for v in cyc if 2 * sum(n % 2 for n in v) > len(v)]
            result.append(
                {
                    's': s,
                    'start': start,
                    'correction_bound': bound,
                    'states': len(values),
                    'heavy': [
                        {
                            'min': min(v),
                            'max': max(v),
                            'p': len(v),
                            'k': sum(n % 2 for n in v),
                        }
                        for v in heavy
                    ],
                }
            )
        for x in source:
            for z in source:
                power = 1
                a = 0
                while power * z < x + 8 * s:
                    for c in range(-8, 9):
                        y = x - power * z + c * s
                        if not 0 < y < M or y % 2 != x % 2:
                            continue
                        e = y % 2
                        q = z % 2
                        ap = a + e - q
                        if ap < 0:
                            continue
                        cp_num = (1 + 2 * e) * c + 3**ap * q
                        require(cp_num % 2 == 0, 'integer correction transport')
                        xp = (3 * x + s) // 2 if x % 2 else x // 2
                        zp = (3 * z + s) // 2 if z % 2 else z // 2
                        yp = (3 * y + s) // 2 if y % 2 else y // 2
                        require(
                            yp == xp - 3**ap * zp + cp_num // 2 * s,
                            'exact corrected gap identity',
                        )
                        transition_checks += 1
                    power *= 3
                    a += 1
    x, z = (5, 2)
    y = x - z
    xp, zp = ((3 * x + 1) // 2, z // 2)
    require((3 * y + 1) // 2 == xp - 3 * zp == 5, 'first literal gap step')
    xpp, zpp = (xp // 2, (3 * zp + 1) // 2)
    naive = 3 * xpp - 3 * zpp
    actual = (3 * 5 + 1) // 2
    require((naive, actual) == (6, 8), 'next gap step loses two units')
    return {
        'gap_counterexample': {
            'x': x,
            'z': z,
            'y': y,
            'naive': naive,
            'actual': actual,
        },
        'transition_checks': transition_checks,
        'cases': result,
    }
