"""Exhaust the short interval needed for G, not the next minimum census."""

from util.common import need
from bisect import bisect_left
from util.binary_successors import check
from util.binary_carries import Cell, children, state

P, Q, D = (243, 128, 115)


def run(n, mu):
    a, b = (P**n, Q**n)
    modulus = D * a * b
    bound = P * mu
    need(bound < modulus, 'bound < modulus')
    step = D * a
    inv, ainv = (pow(step, -1, b), pow(a, -1, D))
    future = [0]
    for i in range(n):
        coefficient = D * Q**i * pow(P, -i - 1, b) * inv % b
        length = len(future)
        future.extend(((future[j] + coefficient) % b for j in range(length)))
    future.sort()
    coeff = [-D * P**i * pow(Q, -i - 1, a) % a for i in range(n)]
    left, gray = (0, 0)
    short = []
    for ix in range(1 << n):
        if ix:
            bit = (ix & -ix).bit_length() - 1
            gray ^= 1 << bit
            left = (left + (coeff[bit] if gray & 1 << bit else -coeff[bit])) % a
        loc = left + a * ((107 - left) * ainv % D)
        cut = loc * inv % b
        index = bisect_left(future, cut)
        if index == len(future):
            index = 0
        first = index
        while True:
            center = loc + step * ((future[index] - cut) % b)
            if center >= bound:
                break
            source, past = check(center, n, False)
            terminal, ahead = check(center, n, True)
            word = ''.join(map(str, list(reversed(past)) + ahead))
            cell = Cell(center, source, terminal, word)
            successors = list(children(cell, n))
            minlift, minchild = min(successors, key=lambda row: row[0])
            short.append(
                dict(
                    center=center,
                    source=source,
                    terminal=terminal,
                    word=word,
                    state=state(cell, n),
                    minimum_lift=minlift,
                    minimum_child=minchild.center,
                    left_residue=source % P,
                    right_residue=terminal % Q,
                )
            )
            index = (index + 1) % len(future)
            if index == first:
                break
    need(
        min((r['center'] for r in short)) == mu,
        "min((r['center'] for r in short)) == mu",
    )
    bad = [r for r in short if r['minimum_lift'] == 0]
    states = {}
    collisions = []
    for row in short:
        st = tuple(row['state'])
        if st in states:
            collisions.append([states[st], row['center']])
        states[st] = row['center']
    return dict(
        n=n,
        mu=mu,
        threshold=bound,
        modulus=modulus,
        count=len(short),
        left_extend=sum((r['left_residue'] in (0, 1) for r in short)),
        right_extend=sum((r['right_residue'] in (0, 1) for r in short)),
        zero_lifts=bad,
        state_collisions=collisions,
        cells=short,
    )
