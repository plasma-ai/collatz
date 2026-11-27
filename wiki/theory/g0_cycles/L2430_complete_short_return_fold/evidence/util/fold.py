"""Complete finite candidate supersets for the residue-dependent integer fold."""

from __future__ import annotations

from fractions import Fraction as Fr

from util.checks import require
from util.rows import first_return, hole, names

UP_C = {'P': 0, 'A': 10, 'B': -10}
DOWN_C = {'Q': 11, 'Dp': 12, 'R': 14}


def universe(H: int) -> dict[int, tuple[str, int | None]]:
    """Build the complete finite candidate universe at one height."""
    b = 1 << H
    lo = -(-(4 * b - 1) // 3)
    V = {}
    for h in range(lo, 2 * b):
        if not hole(h, b):
            continue
        r = first_return(h, H)
        if r is None or r[0] not in names:
            continue
        t = names[r[0]]
        U = (h + 5) // 4
        Un = (r[1][-1] + 5) // 4
        if t == 'V':
            a = (9 * U + 10) // 8
            require(
                (9 * U + 10) % 8 == 0 and 9 * a - 10 == 8 * Un,
                '(9 * U + 10) % 8 == 0 and 9 * a - 10 == 8 * Un',
            )
            require(a not in V, 'a not in V')
            V[U] = ('A', a)
            V[a] = ('B', Un)
        else:
            require(U not in V, 'U not in V')
            V[U] = (t, Un)
    bad = [x for x, v in V.items() if v[1] not in V]
    for x in bad:
        V[x] = (V[x][0], None)
    return V


def check(
    V: dict[int, tuple[str, int | None]],
    z: int,
    delta: dict[str, int],
    theta: Fr | None = None,
) -> str | None:
    """Check integral distinctness and both rank-rotation group orders.

    Return a precise failure or None for the sub-universe below z.
    """
    allowed = {
        x: v
        for x, v in V.items()
        if v[1] is not None
        and x <= z
        and (v[1] <= z)
        and (V[v[1]][1] is not None)
        and (V[v[1]][1] <= z)
    }
    if theta is None:
        theta = Fr(8 * z + 10, 9)
    new = {}
    for x, (t, _s) in allowed.items():
        if x > theta:
            if t not in DOWN_C:
                return f'high non-down vertex {x} type {t}'
            num = 3 * x + delta[t]
            if num % 4:
                return f'fractional fold {x} {t}'
            new[x] = num // 4
        else:
            new[x] = x
    vals = list(new.values())
    if len(set(vals)) != len(vals):
        return 'collision'
    ups, downs = ([], [])
    for x, (t, s) in allowed.items():
        nx = new[x]
        if s in new:
            ns = new[s]
        elif s <= theta:
            ns = s
        else:
            ts = V[s][0]
            if ts not in DOWN_C or (3 * s + delta[ts]) % 4:
                return f'bad high successor {s} {ts}'
            ns = (3 * s + delta[ts]) // 4
        if ns > nx:
            ups.append((nx, ns, x, t))
        else:
            downs.append((nx, ns, x, t))
    if ups and downs:
        mu = max(u[0] for u in ups)
        md = min(d[0] for d in downs)
        if not mu < md:
            return f'S1 fail max up in {mu} >= min down in {md}'
        Mdo = max(d[1] for d in downs)
        muo = min(u[1] for u in ups)
        if not Mdo < muo:
            return f'S2 fail max down out {Mdo} >= min up out {muo}'
    for grp, nm in ((ups, 'up'), (downs, 'down')):
        grp.sort()
        for i in range(len(grp) - 1):
            if not grp[i][1] < grp[i + 1][1]:
                return f'{nm} order fail {grp[i]} {grp[i + 1]}'
    return None
