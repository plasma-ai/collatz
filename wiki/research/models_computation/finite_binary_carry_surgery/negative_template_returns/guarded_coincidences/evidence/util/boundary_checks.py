"""Exact boundary-chart and same-type tests, with no new source premise."""

from __future__ import annotations

from fractions import Fraction as F

from .coincidence import PHASES as P, affine, bounded, cycle, slopes
from .common import require


def charts(
    q: int, x: int, y: int, D: int = 1, mixed: bool = True
) -> list[tuple[int, int, F, F, int, int]]:
    """Enumerate exactly the permitted charts at one actual pair."""
    ans = []
    for a in P:
        for b in P if mixed else [a]:
            rho = F(y + b * q, x + a * q)
            c, u, v = slopes(rho)
            if c.denominator == 1 and D % c.numerator == 0:
                ans.append((a, b, rho, c, u, v))
    return ans


def boundary_coverage() -> dict[str, object]:
    """Count chart availability on the native offset-five control."""
    X = cycle(5, 187)
    Y = cycle(5, 19)
    D = 2 ** len(X) - 3 ** sum(x % 2 for x in X)
    rows = []
    for x in X:
        cs = [(y, len(charts(5, x, y, D))) for y in Y]
        rows.append({'x': x, 'chart_counts': cs})
    missing = [r['x'] for r in rows if not any((c for _, c in r['chart_counts']))]
    return {
        'D': D,
        'source': X,
        'output': Y,
        'missing_source_rows': missing,
        'counts': rows,
    }


def terminal_prefix(mixed: bool = True) -> dict[str, object] | None:
    """Find and verify the stated unit block with unrepresented interior rows."""
    X = [27]
    while X[-1] != 1:
        x = X[-1]
        X.append((3 * x + 1) // 2 if x % 2 else x // 2)
    C = {(i, y): charts(1, x, y, mixed=mixed) for i, x in enumerate(X) for y in (1, 2)}
    holes = [i for i, x in enumerate(X) if not C[i, 1] and (not C[i, 2])]
    for i in range(len(X)):
        for j in range(i + 2, len(X)):
            bad = [h for h in holes if i < h < j]
            if not bad:
                continue
            n = j - i
            k = sum(x % 2 for x in X[i:j])
            for y in (1, 2):
                for z in (1, 2):
                    m0 = int(y != z)
                    h0 = int(y == 1 and m0 == 1)
                    for A in C[i, y]:
                        for B in C[j, z]:
                            u = B[4] - A[4]
                            v = B[5] - A[5]
                            r = v - h0 + k
                            if r < 0 or u != n - m0 - 2 * r:
                                continue
                            m = m0 + 2 * r
                            if not m:
                                continue
                            ai, bi, endx = affine(1, X[i], n)
                            ao, bo, endz = affine(1, y, m)
                            require(
                                (endx, endz) == (X[j], z), '(endx, endz) == (X[j], z)'
                            )
                            ra, rb = (A[2], B[2])
                            ca = ra * A[0] - A[1]
                            cb = rb * B[0] - B[1]
                            require(
                                ao * ra == rb * ai and ao * ca + bo == rb * bi + cb,
                                'ao * ra == rb * ai and ao * ca + bo == rb * bi + cb',
                            )
                            return {
                                'source_path': X[i : j + 1],
                                'source_word': ''.join(str(x % 2) for x in X[i:j]),
                                'output_start': y,
                                'output_end': z,
                                'input_clocks': n,
                                'output_clocks': m,
                                'old_chart': A,
                                'new_chart': B,
                                'holes': [X[h] for h in bad],
                            }
    return None


def closed_coverage() -> dict[str, object]:
    """Check the closed offset counterexample to row propagation."""
    X = cycle(13, 131)
    Y = cycle(13, 211)
    D = 2**24 - 3**15
    a = 37
    rho = F(2)
    const = 13 * a * (rho - 1)
    z = F(rho * 131 + const)
    require(z == 743 and z in Y, 'z == 743 and z in Y')
    ai, bi, xe = affine(13, 131, 24)
    ao, bo, ye = affine(13, int(z), 24)
    require(
        xe == 131 and ye == z and (ai == ao), 'xe == 131 and ye == z and (ai == ao)'
    )
    require(
        ao * rho == rho * ai and ao * const + bo == rho * bi + const,
        'ao * rho == rho * ai and ao * const + bo == rho * bi + const',
    )
    holes = [x for x in X if not any(charts(13, x, y, D, True) for y in Y)]
    require(holes == [1048, 524], 'holes == [1048, 524]')
    return {
        'q': 13,
        'source': X,
        'output': Y,
        'source_determinant': D,
        'anchor': a,
        'slope': rho,
        'source_start': 131,
        'output_start': z,
        'input_clocks': 24,
        'output_clocks': 24,
        'no_mixed_chart_rows': holes,
    }


def same_ratio() -> list[dict[str, object]]:
    """Check the complete bounded same-ratio output controls."""
    out = []
    for q, x in [(5, 187), (13, 131), (13, 211), (13, 227), (71, 3985)]:
        X = cycle(q, x)
        N = len(X)
        K = sum(t % 2 for t in X)
        D = 2**N - 3**K
        YY = [Y for Y in bounded(q, max(X)) if len(Y) * K == sum(y % 2 for y in Y) * N]
        item = {'q': q, 'source': X, 'type': [N, K], 'outputs': []}
        for Y in YY:
            cs = [
                (i, j, A)
                for i, t in enumerate(X)
                for j, y in enumerate(Y)
                for A in charts(q, t, y, D, False)
            ]
            entry = {'cycle': Y, 'chart_count': len(cs)}
            if cs:
                from math import gcd

                i, j, A = cs[0]
                a, b, rho, _c, _u, _v = A
                r = len(Y) // gcd(N, len(Y))
                s = N // gcd(N, len(Y))
                ai, bi, ex = affine(q, X[i], r * N)
                ao, bo, ey = affine(q, Y[j], s * len(Y))
                c0 = q * (rho * a - b)
                require(
                    ai == ao and ao * c0 + bo == rho * bi + c0,
                    'ai == ao and ao * c0 + bo == rho * bi + c0',
                )
                require(ex == X[i] and ey == Y[j], 'ex == X[i] and ey == Y[j]')
                entry['one_chart_witness'] = {
                    'source_row': X[i],
                    'output_row': Y[j],
                    'chart': A,
                    'windings': [r, s],
                }
            item['outputs'].append(entry)
        out.append(item)
    return out


def source_only_same_ratio(q: int, start: int) -> dict[str, object]:
    """Generate periodic same-ratio seeds from only the native source."""
    X = cycle(q, start)
    M = max(X)
    N = len(X)
    K = sum(x % 2 for x in X)
    seeds = {}
    for x in X:
        for a in P:
            from .coincidence import split

            c = split(x + a * q)[0]
            s = c
            while s < M + a * q:
                t = s
                while t < M + a * q:
                    z = t - a * q
                    if 0 < z < M:
                        seeds.setdefault(z, (x, a, F(z + a * q, x + a * q)))
                    t *= 3
                s *= 2
    seen = {}
    found = {}
    for seed in sorted(seeds):
        path = []
        where = {}
        z = seed
        while 0 < z < M and z not in seen and (z not in where):
            where[z] = len(path)
            path.append(z)
            z = (3 * z + q) // 2 if z % 2 else z // 2
        outcome = None
        if z in where:
            Y = path[where[z] :]
            j = Y.index(min(Y))
            Y = Y[j:] + Y[:j]
            outcome = min(Y)
            found[outcome] = Y
        elif z in seen:
            outcome = seen[z]
        for t in path:
            seen[t] = outcome
    certificates = []
    from math import gcd

    for Y in found.values():
        if sum(y % 2 for y in Y) * N != K * len(Y):
            continue
        available = [y for y in Y if y in seeds]
        if not available:
            continue
        y = available[0]
        x, a, rho = seeds[y]
        r = len(Y) // gcd(N, len(Y))
        s = N // gcd(N, len(Y))
        ai, bi, ex = affine(q, x, r * N)
        ao, bo, ey = affine(q, y, s * len(Y))
        const = q * a * (rho - 1)
        require(
            ex == x and ey == y and (ao * rho == rho * ai),
            'ex == x and ey == y and (ao * rho == rho * ai)',
        )
        require(
            ao * const + bo == rho * bi + const, 'ao * const + bo == rho * bi + const'
        )
        certificates.append(
            {
                'source_row': x,
                'output_row': y,
                'anchor': a,
                'slope': rho,
                'source_windings': r,
                'output_windings': s,
                'output': Y,
            }
        )
    return {
        'q': q,
        'source_start': start,
        'seeds': len(seeds),
        'same_ratio_certificates': certificates,
    }


def run() -> dict[str, object]:
    """Run all boundary and same-ratio controls."""
    return {
        'boundary_coverage': boundary_coverage(),
        'terminal_prefix': terminal_prefix(),
        'equal_anchor_terminal_prefix': terminal_prefix(False),
        'closed_coverage_counterexample': closed_coverage(),
        'same_ratio': same_ratio(),
        'source_only_same_ratio': [
            source_only_same_ratio(q, x) for q, x in [(13, 131), (5, 187), (71, 3985)]
        ],
    }
