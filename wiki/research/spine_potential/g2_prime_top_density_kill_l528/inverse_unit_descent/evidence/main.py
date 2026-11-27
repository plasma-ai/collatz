"""Replay complete-forest counterexamples to inverse endpoint policies.

Checks three retained endpoint pairs, literal and greedy branch loss, scanning
and side-root repairs, two exact minimum connecting heights, whole-depth-two
and deep-excursion endpoint controls, signed/quinary guards, and a finite
5x+1 trace. This proves no divergent-orbit exclusion or probabilistic law.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.inverse import (
    block,
    check_capped_example,
    depth,
    forest,
    greedy_next,
    literal_next,
    orbit,
    pd_indices,
    policy_trace,
    prefix,
    replay,
    replay_block,
    search_under_ceiling,
    side_root,
    step,
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    for n, y, expected in ((59, 67, 39), (2043, 2299, None), (7163, 7651, 3183)):
        lower, _ = forest(n)
        capped, _ = forest(n, cap=2)
        check.check(
            f'{n},{y}: complete ordinary and capped forests',
            lower.get(y) == expected and y not in capped,
        )
        if expected is not None:
            path = prefix(expected, y)
            check.check(
                f'{n},{y}: exact positive smaller-start replay',
                replay(path)
                and path[0] < n
                and max(map(depth, path)) == (3 if n == 59 else 4),
            )

    lower15, _ = forest(15)
    check.check(
        'literal grammar loss: n=15, y=20',
        orbit(15)[6] == 20
        and lower15.get(20) == 7
        and literal_next(20, 15) == 40
        and 40 not in lower15
        and max(lower15) == 26,
    )

    lower159, longest = forest(159)
    path159 = orbit(159)
    check.check(
        'n=159: complete smaller forest',
        (len(lower159), max(lower159), longest) == (255, 4616, 78),
    )
    literal_witness = prefix(27, 2308)
    check.check(
        'literal unit loss within the even-final grammar',
        path159[12] == 2308
        and literal_next(2308, 159) == 607
        and 607 % 3 != 0
        and 607 not in lower159
        and replay(literal_witness)
        and literal_witness[-2] % 2 == 0,
    )
    check.check(
        'full greedy loss at the first arrival',
        path159[7] == 911
        and greedy_next(911, 159) == 607
        and next(k for k, x in enumerate(path159) if x in lower159) == 7,
    )
    sigma = next(k for k, x in enumerate(path159) if x < 159)
    traces = [policy_trace(path159[k], 159, lower159) for k in range(7, sigma)]
    check.check(
        'all available endpoints before descent lose the greedy branch',
        sigma == 21
        and all(path159[k] in lower159 for k in range(7, 21))
        and all(outcome == 'permanent_loss' for outcome, _ in traces)
        and [trace[-1] for _, trace in traces] == [607] * 6 + [769] * 8,
    )
    check.check(
        'nine true shallow pd endpoints also lose the greedy branch',
        [k for k in pd_indices(path159, sigma) if depth(path159[k]) <= 2]
        == [9, 10, 11, 12, 14, 16, 18, 19, 20],
    )
    root = side_root(path159[6], 911)
    result, trace = policy_trace(root, 159, lower159)
    check.check(
        'side-aware repair succeeds on 159',
        root == 1822 and result == 'success' and trace[-1] == 111,
    )

    for n, k, root_expected, lost in ((511, 1, 1534, 1363), (807, 5, 4090, 1435)):
        lower, _ = forest(n)
        path = orbit(n)
        root = side_root(path[k - 1], path[k])
        outcome, trace = policy_trace(root, n, lower)
        check.check(
            f'{n}: side-aware choice loses an available branch',
            lower.get(path[k]) == 447
            and root == root_expected
            and outcome == 'permanent_loss'
            and trace[-1] == lost,
        )
        if n == 807:
            check.check(
                '807: all side roots from first arrival to descent fail',
                next(i for i, x in enumerate(path) if x in lower) == 5
                and next(i for i, x in enumerate(path) if x < n) == 8
                and side_root(path[5], path[6]) == 6136
                and 6136 not in lower
                and side_root(path[6], path[7]) is None,
            )

    fixtures = json.loads((Path(__file__).parent / 'assets' / 'paths.json').read_text())
    for row in fixtures:
        path = row['path']
        n, y, peak = row['n'], row['y'], row['peak']
        check.check(
            f'{n},{y}: retained positive witness reaches the endpoint',
            path[0] < n
            and path[-1] == y
            and replay(path)
            and max(path) == peak
            and y in orbit(n),
        )
        check.check(
            f'{n},{y}: smaller connecting height is impossible',
            search_under_ceiling(y, n, peak - 1) is None,
        )
        found = search_under_ceiling(y, n, peak)
        check.check(
            f'{n},{y}: backtracking succeeds at the exact peak',
            found is not None and max(found) == peak,
        )
    lower54399, _ = forest(54399)
    counts = []
    for m in range(1, 54399):
        path = orbit(m)
        if 81599 in path:
            counts.append(max(path[: path.index(81599) + 1]))
    check.check(
        '54399: all smaller starts confirm the minimum height',
        lower54399.get(81599) == 17647 and len(counts) == 12 and min(counts) == 5501708,
    )
    check.check(
        'a fixed 64y ceiling misses an available smaller ancestor',
        64 * 81599 == 5222336
        and search_under_ceiling(81599, 54399, 64 * 81599) is None,
    )

    check_capped_example(check)
    for n, sigma, pds, maxdepth, dwell in (
        (27, 59, 20, 6, 34),
        (183067, 92, 33, 7, 87),
        (106239, 97, 40, 9, 35),
    ):
        lower, _ = forest(n)
        path = orbit(n)
        check.check(
            f'{n}: first arrival equals first descent despite shallow pd times',
            next(k for k, x in enumerate(path) if x in lower) == sigma
            and next(k for k, x in enumerate(path) if x < n) == sigma
            and sum(depth(path[k]) <= 2 for k in pd_indices(path, sigma)) == pds
            and max(map(depth, path)) == maxdepth
            and sum(x <= 16 * n for x in path[:sigma]) == dwell,
        )
        if n == 27:
            high = next(k for k, x in enumerate(path) if x > max(lower))
            back = next(k for k in range(high + 1, len(path)) if path[k] <= max(lower))
            check.check(
                'height-window reentry is not arrival',
                (max(lower), high, path[high], back, path[back]) == (80, 6, 107, 56, 61)
                and path[back] not in lower,
            )

    guard_count, guard_ok = 0, True
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for y in range(1, 501):
            for j in range(1, 7):
                if (2 * (q - 2) * y + c) % q**j == 0:
                    x = block(y, j, q, c)
                    guard_ok &= replay_block(x, j, y, q, c)
                    guard_count += 1
    check.check(
        'signed and quinary guards replay exact positive parity blocks',
        guard_ok and guard_count == 627,
    )
    lower_minus, _ = forest(5, q=3, c=-1)
    check.check(
        '3x-1 cycle has no ancestor below its least seed',
        [step(x, 3, -1) for x in (5, 7, 10)] == [7, 10, 5]
        and set(lower_minus) == {1, 2, 3, 4},
    )
    lower5, _ = forest(7, q=5)
    x, lastlow, avoids = 7, 0, True
    for k in range(1, 20001):
        x = step(x, 5)
        avoids &= x not in lower5
        if x <= max(lower5):
            lastlow = k
    check.check(
        '5x+1 avoids the smaller forest for 20000 steps only',
        len(lower5) == 14
        and max(lower5) == 208
        and avoids
        and lastlow == 7
        and x.bit_length() == 3107,
    )

    replenished = True
    for r in range(1, 5):
        modulus = 3 ** (2 * r + 1)
        j = next(
            j
            for j in range(1, 2 * modulus // 3 + 1)
            if pow(2, j, modulus) == (-5) % modulus
        )
        n = 4 * 8**r * ((2**j + 5) // modulus) - 7
        path = [n]
        endpoints = []
        for parity in '10' + '110' * r:
            replenished &= path[-1] % 2 == int(parity)
            path.append(step(path[-1]))
            if parity == '0':
                endpoints.append(path[-1])
        replenished &= path[-1] == 2**j and endpoints[0] < n
        for cap in (2, None):
            for y in endpoints:
                for _ in range(200):
                    if y < n:
                        break
                    y = literal_next(y, n, cap)
                replenished &= y < n
    check.check(
        'four replenishment controls replay and descend in both policy modes',
        replenished,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
