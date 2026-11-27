"""A source-dependent dual price for selected value and odd image content."""

from .checks import require as need
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from .words import stage, orbit_tape
from .return_structure import orbit, complete_phi, v2


def primitive(q):
    d = lcm(*(v.denominator for v in q))
    ints = [int(d * v) for v in q]
    g = gcd(*ints)
    return [x // g for x in ints] if g else ints


def selected_norm(R, E, rho):
    """Complete extreme rays for ker(R) intersected with a weighted l1 ball.

    A circuit has <=rank(R)+1 columns; zero columns and proportional pairs
    are included. An independent matching dual validates every reported max.
    """
    N = len(E)
    candidates = []
    for i in range(N):
        if R[0][i] == R[1][i] == 0:
            q = [0] * N
            q[i] = 1
            candidates.append(q)
    for i, j in combinations(range(N), 2):
        if R[0][i] * R[1][j] == R[0][j] * R[1][i]:
            row = R[0] if R[0][i] or R[0][j] else R[1]
            q = [F(0)] * N
            q[i] = row[j]
            q[j] = -row[i]
            if any(q):
                candidates.append(primitive(q))
    for i, j, k in combinations(range(N), 3):
        q = [F(0)] * N
        q[i] = R[0][j] * R[1][k] - R[0][k] * R[1][j]
        q[j] = R[0][k] * R[1][i] - R[0][i] * R[1][k]
        q[k] = R[0][i] * R[1][j] - R[0][j] * R[1][i]
        if any(q):
            candidates.append(primitive(q))
    if not candidates:
        return None
    beta = F(-1)
    chosen = None
    for q in candidates:
        need(
            all((sum((x * y for x, y in zip(row, q))) == 0 for row in R)),
            'all((sum((x * y for x, y in zip(row, q))) == 0 for row in R))',
        )
        val = sum((x * y for x, y in zip(E, q)))
        H = sum((w * abs(x) for w, x in zip(rho, q)))
        if abs(val) / H > beta:
            beta = abs(val) / H
            chosen = q
    for rownum in (0, 1):
        for i in range(N):
            if not R[rownum][i]:
                continue
            for si in (-1, 1):
                coeff = (E[i] - si * beta * rho[i]) / R[rownum][i]
                if all(
                    (
                        abs(e - coeff * u) <= beta * w
                        for e, u, w in zip(E, R[rownum], rho)
                    )
                ):
                    return (
                        beta,
                        chosen,
                        (coeff, F(0)) if rownum == 0 else (F(0), coeff),
                    )
    for i, j in combinations(range(N), 2):
        det = R[0][i] * R[1][j] - R[0][j] * R[1][i]
        if not det:
            continue
        for si, sj in product((-1, 1), repeat=2):
            vi = E[i] - si * beta * rho[i]
            vj = E[j] - sj * beta * rho[j]
            alpha = (vi * R[1][j] - vj * R[1][i]) / det
            gamma = (R[0][i] * vj - R[0][j] * vi) / det
            if all(
                (
                    abs(e - alpha * u - gamma * v) <= beta * w
                    for e, u, v, w in zip(E, R[0], R[1], rho)
                )
            ):
                return (beta, chosen, (alpha, gamma))
    raise ValueError('No matching exact dual; no approximate optimum accepted')


def bank(label, n, a, b, word, T, S, actual):
    x = F(n)
    xs = [x]
    p = 1
    dep = 0
    prefix = [((a - 2) * p, b * p + dep)]
    ps = [p]
    for t, bit in enumerate(word[: T + S + 2]):
        if actual:
            need(
                x.denominator == 1 and x.numerator % 2 == bit,
                'x.denominator == 1 and x.numerator % 2 == bit',
            )
        x = (a * x + b) / 2 if bit else x / 2
        p *= a**bit
        dep = a**bit * dep + b * (1 - bit) * 2**t
        xs.append(x)
        ps.append(p)
        prefix.append(((a - 2) * p, b * p + dep))
    zs = [(a - 2) * x + b for x in xs]
    R = [zs[T : T + S + 1], zs[T + 1 : T + S + 2]]
    E = zs[T + 2 : T + S + 3]
    rho = [2 ** (S - j) for j in range(S + 1)]
    result = selected_norm(R, E, rho)
    if result is None:
        return None
    beta, q, dual = result
    val = sum((e * x for e, x in zip(E, q)))
    H = sum((w * abs(x) for w, x in zip(rho, q)))
    raw = [
        sum((rho[j] * q[j] * prefix[T + j + 2][k] for j in range(S + 1)))
        for k in (0, 1)
    ]
    L = T + S + 2
    need(raw[0] * n + raw[1] == 2**L * val, 'raw[0] * n + raw[1] == 2 ** L * val')
    g = gcd(*raw)
    Q = None
    lower = None
    if val and g:
        aa, bb = [z // g for z in raw]
        mm = v2(aa * n + bb)
        Q = F(2**mm, abs(aa) + abs(bb))
        need(Q <= abs(n), 'Q <= abs(n)')
        oddg = g // 2 ** v2(g)
        if actual:
            need(
                val.denominator == 1 and val.numerator % oddg == 0,
                'val.denominator == 1 and val.numerator % oddg == 0',
            )
            lower = F(oddg, beta)
            need(H >= lower, 'H >= lower')
        else:
            need(val.numerator % oddg == 0, 'val.numerator % oddg == 0')
            lower = F(oddg, val.denominator * beta)
            need(H >= lower, 'H >= lower')
    return dict(
        label=label,
        n=n,
        a=a,
        b=b,
        T=T,
        S=S,
        actual=actual,
        beta=str(beta),
        q=q,
        dual=list(map(str, dual)),
        selected=str(val),
        price=H,
        raw_image=raw,
        full_content=g,
        quality=str(Q),
        odd_content_price_lower=str(lower),
        prefix_power=ps[T],
        full_prefix_content_price_lower=str(F(ps[T], beta)) if beta else None,
        normalized_beta=float(beta / abs(zs[T])) if zs[T] else None,
    )


def run():
    rows = []
    actual_cases = [
        (1, 3, 1),
        (3, 3, 1),
        (27, 3, 1),
        ((4**8 - 1) // 3, 3, 1),
        (2**30, 3, 1),
        (-5, 3, 1),
        (-17, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (7, 5, 1),
    ]
    for n, a, b in actual_cases:
        tape, xs = orbit_tape(n, 160, a, b)
        complete, cyc = orbit(n, a, b)
        Ts = [0, 6, 20]
        if a == 3 and b == 1 and (n > 0):
            phi = complete_phi(complete, cyc)
            anchors = [
                t
                for t, x in enumerate(complete)
                if phi[t] == 3 * v2(x + 1) and v2(x + 1) <= 2
            ]
            Ts = sorted(
                set([0] + [t for t in anchors if t < 65][:: max(1, len(anchors) // 3)])
            )[:5]
        for T in Ts:
            for S in [3, 6, 9, 12]:
                row = bank('actual', n, a, b, tape, T, S, True)
                if row:
                    rows.append(row)
    for family in ['L4901_k1', 'L4901_k2', 'L4902']:
        tape = []
        anchors = []
        for j in range(3):
            word = stage(j, family)
            if family == 'L4902':
                D = 8 + __import__('math').isqrt(j)
                head = 4 * D + 10
            else:
                D = j + 8
                head = (D + 1) * (1 if family.endswith('k1') else 2)
            anchors.append(len(tape) + head)
            tape.extend(word)
        for T in anchors[:2]:
            for S in [3, 6, 9, 12]:
                row = bank(family, 3, 3, 1, tape, T, S, False)
                if row:
                    rows.append(row)
    need(len(rows) == 152, 'complete selected-norm bank domain')
    return dict(banks=len(rows), rows=rows)
