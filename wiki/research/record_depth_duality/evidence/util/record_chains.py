"""Small exact first test of the proposed ascent-chain decomposition."""

from __future__ import annotations

from util.native import require


def T(x, a, c):
    return (a * x + c) // 2 if x % 2 else x // 2


def depth(y, a, c):
    queue = [(y, 0)]
    seen = {y}
    best = (0, y)
    while queue:
        z, d = queue.pop()
        best = max(best, (d, z))
        parents = [2 * z]
        if (2 * z - c) % a == 0:
            x = (2 * z - c) // a
            if x % 2:
                parents.append(x)
        for x in parents:
            if 0 < x < y:
                require(x not in seen, 'x not in seen')
                require(T(x, a, c) == z, 'T(x, a, c) == z')
                seen.add(x)
                queue.append((x, d + 1))
    x = best[1]
    states = [x]
    while x != y:
        x = T(x, a, c)
        states.append(x)
    require(len(states) == best[0] + 1, 'len(states) == best[0] + 1')
    record = states[0]
    last = 0
    gaps = []
    for i, x in enumerate(states[1:], 1):
        if x > record:
            gaps.append(i - last)
            record, last = (x, i)
    require(sum(gaps) == best[0], 'sum(gaps) == best[0]')
    return dict(
        endpoint=y,
        start=best[1],
        depth=best[0],
        records=len(gaps),
        largest_excursion=max(gaps, default=0),
        excursions=gaps,
    )


def brute(y, a, c):
    result = 0
    for start in range(1, y):
        seen = set()
        x = start
        while x < y and x not in seen:
            seen.add(x)
            x = T(x, a, c)
        if x == y:
            result = max(result, len(seen))
    return result


def run():
    report = []
    for a, c, cap in [(3, 1, 4096), (3, -1, 1024), (5, 1, 1024)]:
        rows = [depth(y, a, c) for y in range(1, cap + 1)]
        for y in range(1, 129):
            require(
                rows[y - 1]['depth'] == brute(y, a, c),
                "rows[y - 1]['depth'] == brute(y, a, c)",
            )
        longest = max(rows, key=lambda x: x['depth'])
        many = max(rows, key=lambda x: x['records'])
        report.append(
            dict(
                a=a,
                c=c,
                cap=cap,
                longest=longest,
                most_records=many,
                scope='finite maximum paths only; no asymptotic inference',
            )
        )
    start = 2**15 - 10
    x = start
    peaks = [x]
    states = [x]
    for j in range(5):
        prior = x
        for b in (0, 1, 1):
            require(x % 2 == b, 'x % 2 == b')
            x = T(x, 3, 1)
            states.append(x)
        require(max(states[-3:-1]) < prior < x, 'max(states[-3:-1]) < prior < x')
        peaks.append(x)
    require(
        x == 59039 and 2 * start > x and (start % 3 != 2),
        'x == 59039 and 2 * start > x and (start % 3 != 2)',
    )
    result = dict(
        complete_census=report,
        five_excursion_leaf=dict(
            start=start,
            end=x,
            depth=15,
            peaks=peaks,
            all_before_end_below_end=True,
            no_subrecord_predecessor_of_start=True,
        ),
    )
    return result
