"""Exact finite algorithms; failures remain active under Python -O."""

from math import gcd


def classify(D, cap=20000, bitscap=512):
    known = {}
    cycles = {}
    incomplete = []
    exceptional = [
        m
        for m in range(1, 6 * D + 1, 2)
        if gcd(m, D) == 1 and 3 * m > D and (8 * m * m > (3 * m - D) ** 2)
    ]
    for start in exceptional:
        m = start
        path = []
        positions = {}
        while m > 0 and m not in known and (m not in positions):
            if len(path) >= cap or m.bit_length() >= bitscap:
                incomplete.append(start)
                break
            positions[m] = len(path)
            path.append(m)
            m = (3 * m - D) // 2 if m & 1 else m // 2
        else:
            if m <= 0:
                label = 'exit'
            elif m in known:
                label = known[m]
            else:
                cyc = path[positions[m] :]
                j = cyc.index(min(cyc))
                cyc = cyc[j:] + cyc[:j]
                label = str(cyc[0])
                H = sum((x & 1 for x in cyc))
                n = len(cyc)
                cycles[label] = dict(
                    values=cyc, odds=H, length=n, faster_than_input=3 * H > 2 * n
                )
                for x, y in zip(cyc, cyc[1:] + cyc[:1]):
                    if not ((3 * x - D) // 2 if x & 1 else x // 2) == y:
                        raise ArithmeticError(
                            '((3 * x - D) // 2 if x & 1 else x // 2) == y'
                        )
            for v in path:
                known[v] = label
    return dict(
        D=D,
        exceptional_vertices=len(exceptional),
        classified_vertices=len(known),
        incomplete=incomplete,
        cycles=list(cycles.values()),
    )
