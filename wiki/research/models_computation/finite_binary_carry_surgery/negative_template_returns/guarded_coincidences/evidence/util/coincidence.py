"""Exact changed-ratio chart graph, with unrestricted nonnegative clocks.

Only actual source/output cycle rows are used. Source-dependent zero-clock
chart changes are distinguished from affine identity transports.
"""

from __future__ import annotations

from fractions import Fraction as F

from .audit import bounded, cycle
from .common import require

PHASES = [1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]


def split(n: int) -> tuple[int, int, int]:
    """Split a positive integer into its prime-to-six core and valuations."""
    a = b = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    while n % 3 == 0:
        n //= 3
        b += 1
    return (n, a, b)


def slopes(r: F) -> tuple[F, int, int]:
    """Split a positive rational slope into core and two prime exponents."""
    c, a, b = split(r.numerator)
    d, h, j = split(r.denominator)
    return (F(c, d), a - h, b - j)


def affine(q: int, x: int, n: int) -> tuple[F, F, int]:
    """Compute both affine coefficients along the literal native input."""
    A = C = 1
    C = 0
    D = 1
    row = x
    for _ in range(n):
        bit = row % 2
        if bit:
            A *= 3
            C = 3 * C + q * D
        D *= 2
        row = (3 * row + q) // 2 if bit else row // 2
    return (F(A, D), F(C, D), row)


def graph(
    q: int, X: list[int], Y: list[int], mode: str, nonnegative_credit: bool = False
) -> dict[str, object]:
    """Construct the exact unequal-ratio graph and test both positive clocks."""
    N = len(X)
    K = sum(x % 2 for x in X)
    P = len(Y)
    H = sum(y % 2 for y in Y)
    det = N * H - P * K
    require(det != 0, 'det != 0')
    D = abs(2**N - 3**K)
    states = []
    at = {}
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            for a in PHASES:
                v = -q * a
                rho = F(y - v, x - v)
                c, u, t = slopes(rho)
                if mode == 'smooth' and c != 1:
                    continue
                if mode == 'numerator_divides_D' and (
                    not (c.denominator == 1 and D % c.numerator == 0)
                ):
                    continue
                idx = len(states)
                states.append(
                    {'i': i, 'j': j, 'v': v, 'rho': rho, 'c': c, 'u': u, 't': t}
                )
                at.setdefault((i, j), []).append(idx)
    edges = [[] for _ in states]
    switches = 0
    transports = 0
    max_clock = 0
    for ids in at.values():
        for a in ids:
            for b in ids:
                if a != b:
                    credit = -2 * (states[b]['t'] - states[a]['t']) - (
                        states[b]['u'] - states[a]['u']
                    )
                    if nonnegative_credit and credit < 0:
                        continue
                    edges[a].append((b, 0, 0, 'switch'))
                    switches += 1
    for a, s in enumerate(states):
        for b, t in enumerate(states):
            if s['c'] != t['c']:
                continue
            ni = (t['i'] - s['i']) % N
            no = (t['j'] - s['j']) % P
            ki = sum(X[(s['i'] + h) % N] % 2 for h in range(ni))
            ko = sum(Y[(s['j'] + h) % P] % 2 for h in range(no))
            v2 = t['u'] - s['u'] - ni + no
            v3 = t['t'] - s['t'] - ko + ki
            rn = H * v2 + P * v3
            sn = K * v2 + N * v3
            if rn % det or sn % det:
                continue
            r = rn // det
            z = sn // det
            if r < 0 or z < 0:
                continue
            alpha = ni + r * N
            beta = no + z * P
            if alpha == 0 and beta == 0:
                continue
            ai, bi, xe = affine(q, X[s['i']], alpha)
            ao, bo, ye = affine(q, Y[s['j']], beta)
            require(
                xe == X[t['i']] and ye == Y[t['j']],
                "xe == X[t['i']] and ye == Y[t['j']]",
            )
            require(ao * s['rho'] == t['rho'] * ai, "ao * s['rho'] == t['rho'] * ai")
            require(
                ao * (1 - s['rho']) * s['v'] + bo
                == t['rho'] * bi + (1 - t['rho']) * t['v'],
                "ao * (1 - s['rho']) * s['v'] + bo == t['rho'] * bi + (1 - t['rho']) * t['v']",
            )
            edges[a].append((b, alpha, beta, 'transport'))
            transports += 1
            max_clock = max(max_clock, alpha, beta)
    witness = None
    for a, ee in enumerate(edges):
        for edge in ee:
            b, alpha, beta, kind = edge
            if kind != 'transport':
                continue
            initial = (b, (1 if alpha else 0) | (2 if beta else 0))
            goal = (a, 3)
            queue = [initial]
            prev = {initial: None}
            pe = {}
            for node, mask in queue:
                if (node, mask) == goal:
                    break
                for nxt, aa, bb, kk in edges[node]:
                    state = (nxt, mask | (1 if aa else 0) | (2 if bb else 0))
                    if state not in prev:
                        prev[state] = (node, mask)
                        pe[state] = (nxt, aa, bb, kk)
                        queue.append(state)
            if goal not in prev:
                continue
            path = []
            cursor = goal
            while cursor != initial:
                path.append((prev[cursor][0], pe[cursor]))
                cursor = prev[cursor]
            path.reverse()
            path = [(a, edge), *path]
            ia = sum((e[1] for _, e in path))
            ob = sum((e[2] for _, e in path))
            if ia <= 0 or ob <= 0:
                continue
            require(ia % N == 0 and ob % P == 0, 'ia % N == 0 and ob % P == 0')
            credit = sum(
                (
                    -2 * (states[e[0]]['t'] - states[z]['t'])
                    - (states[e[0]]['u'] - states[z]['u'])
                    for z, e in path
                    if e[3] == 'switch'
                )
            )
            require(
                ob // P * (2 * H - P) - ia // N * (2 * K - N) == credit,
                'ob // P * (2 * H - P) - ia // N * (2 * K - N) == credit',
            )
            if nonnegative_credit:
                require(credit >= 0, 'credit >= 0')
            witness = {
                'source_clocks': ia,
                'output_clocks': ob,
                'excess_credit': credit,
                'path': [
                    {
                        'source_state': z,
                        'target_state': e[0],
                        'input': e[1],
                        'output': e[2],
                        'kind': e[3],
                    }
                    for z, e in path
                ],
            }
            break
        if witness:
            break

    def enc(s: dict[str, int | F]) -> dict[str, int | str]:
        """Encode exact chart-state values without rounding."""
        return {k: str(v) if isinstance(v, F) else v for k, v in s.items()}

    return {
        'q': q,
        'source': X,
        'output': Y,
        'mode': mode,
        'nonnegative_credit': nonnegative_credit,
        'states': list(map(enc, states)),
        'switches': switches,
        'transports': transports,
        'max_clock': max_clock,
        'witness': witness,
    }


def run() -> list[dict[str, object]]:
    """Check all smaller unequal-ratio cycles in both declared catalogues."""
    results = []
    for q, x in [(5, 187), (71, 3985), (149, 667), (1753, 6431)]:
        X = cycle(q, x)
        for Y in bounded(q, max(X)):
            if sum(y % 2 for y in Y) * len(X) == sum(z % 2 for z in X) * len(Y):
                continue
            for mode in ['smooth', 'numerator_divides_D']:
                result = graph(q, X, Y, mode)
                results.append(result)
    return results
