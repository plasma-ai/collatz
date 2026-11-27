"""Exact two-ended lift recursion and finite-state closure tests."""

from util.common import need
from dataclasses import dataclass

P, Q, D = (243, 128, 115)


@dataclass(frozen=True, slots=True)
class Cell:
    center: int
    left: int
    right: int
    word: str


def children(cell, n):
    modulus = D * (P * Q) ** n
    dl, dr = (D * Q ** (2 * n), D * P ** (2 * n))
    il, ir = (pow(dl, -1, P), pow(dr, -1, Q))
    ip = pow(P, -1, Q)
    for s in (0, 1):
        kp = (s - cell.left) * il % P
        for t in (0, 1):
            kq = (t - cell.right) * ir % Q
            k = kp + P * ((kq - kp) * ip % Q)
            l, r = (cell.left + dl * k, cell.right + dr * k)
            need(l % P == s and r % Q == t, 'l % P == s and r % Q == t')
            child = Cell(
                cell.center + modulus * k,
                (Q * l + D * s) // P,
                (P * r - D * t) // Q,
                str(s) + cell.word + str(t),
            )
            need(
                child.center % D == child.left % D == child.right % D,
                'child.center % D == child.left % D == child.right % D',
            )
            need(child.center < modulus * P * Q, 'child.center < modulus * P * Q')
            yield (k, child)


def state(cell, n):
    pn, mn = (P**n, (P * Q) ** n)
    return (
        cell.left % (P * Q),
        cell.right % (P * Q),
        cell.center // mn,
        (cell.center % (D * pn) - cell.center % pn) // pn,
    )


def run(target, last):
    cells = [Cell(target, target, target, '')]
    out, failure = ([], None)
    old_min = None
    for n in range(last + 1):
        minimum = min((c.center for c in cells))
        seen, collision = ({}, None)
        for c in cells:
            st = state(c, n)
            if st in seen:
                other = seen[st]
                a, b = (list(children(other, n)), list(children(c, n)))
                need(
                    [k for k, _ in a] == [k for k, _ in b],
                    '[k for k, _ in a] == [k for k, _ in b]',
                )
                if any(
                    (state(u, n + 1) != state(v, n + 1) for (_, u), (_, v) in zip(a, b))
                ):
                    collision = dict(
                        n=n,
                        state=st,
                        first=dict(
                            center=other.center,
                            left=other.left,
                            right=other.right,
                            word=other.word,
                        ),
                        second=dict(
                            center=c.center, left=c.left, right=c.right, word=c.word
                        ),
                        successors=[
                            dict(
                                lift=k,
                                first_state=state(u, n + 1),
                                second_state=state(v, n + 1),
                            )
                            for (k, u), (_, v) in zip(a, b)
                        ],
                    )
                    break
            seen[st] = c
        if collision and failure is None:
            failure = collision
        small = [c for c in cells if c.center < P * minimum]
        zero = [c for c in small if c.left % P in (0, 1) and c.right % Q in (0, 1)]
        out.append(
            dict(
                n=n,
                count=len(cells),
                minimum=minimum,
                G=old_min is None or minimum >= P * old_min,
                ratio_to_modulus=[P * minimum, D * (P * Q) ** n],
                short_cells=len(small),
                short_zero_lifts=len(zero),
                short_left_extend=sum((c.left % P in (0, 1) for c in small)),
                short_right_extend=sum((c.right % Q in (0, 1) for c in small)),
            )
        )
        old_min = minimum
        if n < last:
            cells = [v for c in cells for _, v in children(c, n)]
    return dict(target=target, rows=out, state_failure=failure)
