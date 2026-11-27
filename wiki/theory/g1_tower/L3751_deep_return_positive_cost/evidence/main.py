"""Exact nine-anchor orbit and fourth-moment certificate; writes nothing.

Default and --quick run the same checks; standard library and tools only.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from tools import Checker, evidence_parser


def depth(x):
    value = x + 1
    return (value & -value).bit_length() - 1


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    data = json.loads((Path(__file__).parent / 'assets/source.json').read_text())
    n = int(data['n'])
    states, seen = [], {}
    x = n
    while x not in seen and len(states) < 100000:
        seen[x] = len(states)
        states.append(x)
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
    repeated = x in seen
    check.check('finite orbit closure', repeated)
    if not repeated:
        return check.finish()
    preperiod, period = seen[x], len(states) - seen[x]
    check.check('retained preperiod', preperiod == data['preperiod'] == 1864)
    check.check('retained period', period == data['period'] == 2)
    check.check('positive integer states', all(y > 0 for y in states))
    check.check('source bit length', n.bit_length() == 225)
    tape = [bit for d in range(8, 41, 4) for bit in [1] * d + [0]]
    check.check('entire prescribed word', [y % 2 for y in states[:225]] == tape)
    scores = [3 * depth(y) - 2 * t for t, y in enumerate(states)]
    for j, anchor in enumerate(data['anchors']):
        t, d = anchor['time'], anchor['depth']
        check.check(f'anchor {j} state', states[t] == int(anchor['state']))
        check.check(f'anchor {j} depth', depth(states[t]) == d == 8 + 4 * j)
        check.check(f'anchor {j} global pd', scores[t] == max(scores[t:]))
        if j:
            old = data['anchors'][j - 1]
            check.check(f'gap {j}', t - old['time'] - old['depth'] == 1)
    for row in data['cuts']:
        N = row['N']
        pairs = Counter(
            (t + r, states[t] + states[r]) for t in range(N) for r in range(N)
        )
        fourth = sum(count * count for count in pairs.values())
        check.check(
            f'fourth moment at {N}', fourth == row['fourth_moment'] == 2 * N * N - N
        )
    check.check('strict logarithmic bound', 20**10 > 4**19)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
