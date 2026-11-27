"""Exact cell-coupling checks and adaptive flat-cell transport first tests.

The cells have odd spacing and dyadic length. Their parity words are complete.
All unresolved cell mass remains present as integer source mass.
"""

from collections import Counter

from .climbers import Reach, require
from .block_transport import SCALE, potential, root_floor


def admissible(a, M, b, H):
    W = a + M * ((1 << b) - 1)
    # r = 493/500 bounds the virtual quarter-power drift above the killed set.
    return (
        a >= 2
        and 493 ** (4 * b) * W <= 500 ** (4 * b) * a
        and 3**b * (W + 1) < (1 << b) * (H + 1)
    )


def cell_checks():
    require(3**5 < 2**8, 'log2(3) < 8/5')
    require(3**19 > 2**30, 'square-root envelope tilt exceeds one')
    require(9 * 16**5 < 25**5 and 41**8 < 2**43, 'second-block exponent below 11/8')
    require(2 * 493**16 > 500**16, 'cell block length fits own-log length')
    require(2 * 841**4 > 1000**4 and 8 * 113**4 > 13 * 100**4, 'rational quarter drift')
    counts = {}
    for q, c in ((3, 1), (3, -1)):
        graph = Reach(1 << 24, q, c)
        count, strong = 0, 0
        for a in range(2, 1025, 7):
            for M in (1, 3, 9, 27, 81):
                for b in range(1, 5):
                    points = [a + M * j for j in range(1 << b)]
                    total_upper = 0
                    words = set()
                    for v in points:
                        x, _, _, _, kind = graph.block(v, b)
                        t = 0 if kind == 'cycle' else min(x, graph.H)
                        total_upper += root_floor(t, 4) + 1
                        x, word = v, 0
                        for i in range(b):
                            bit = x & 1
                            word |= bit << i
                            x = (q * x + c) // 2 if bit else x // 2
                        words.add(word)
                    require(len(words) == 1 << b, 'all words once on odd-spaced cell')
                    W = points[-1]
                    require(
                        total_upper <= (1 << b) * root_floor(W, 4),
                        'capped cell coupling',
                    )
                    if admissible(a, M, b, graph.H):
                        require(
                            total_upper <= sum(root_floor(v, 4) for v in points),
                            'admissible cell contracts actual potential',
                        )
                        strong += 1
                    count += 1
        counts[str((q, c))] = dict(cells=count, admissible=strong)
    graph = Reach(1 << 24, 5, 1)
    points = [100, 101]
    initial = sum(root_floor(n, 4) + 1 for n in points)
    endpoint = [graph.block(n, 1)[0] for n in points]
    final = sum(root_floor(n, 4) for n in endpoint)
    require(final > initial, 'literal quinary contrast')
    counts['quinary_witness'] = dict(
        points=points, endpoint=endpoint, ratio=final / initial
    )
    return counts


def greedy_partition(mass, H, B):
    remainder = mass.copy()
    cells = []
    # Long cells first. All possible offsets in the current support are tested.
    # Each selection subtracts the minimum integer source mass exactly once.
    for b in (4, 3, 2, 1):
        for a in sorted(remainder):
            if a <= B or not remainder[a]:
                continue
            M = 1
            while admissible(a, M, b, H):
                points = [a + M * j for j in range(1 << b)]
                weight = min(remainder[v] for v in points)
                if weight:
                    cells.append((a, M, b, weight))
                    for v in points:
                        remainder[v] -= weight
                M *= 3
    return cells, +remainder


def transport(k, q=3, c=1):
    R, H, B = 1 << k, 1 << (3 * k), 1 << (k // 4)
    graph = Reach(H, q, c)
    mass = Counter({n: 1 for n in range(1, R)})
    escaped = killed = 0
    initial = potential(mass, 0, H, 4)
    previous = initial
    U, residual_positive, high_residual_positive = [0, 0], [0, 0], [0, 0]
    charge_by_height = Counter()
    first_positive_residual = None
    rows = []
    j = 0
    while mass:
        cells, residual = greedy_partition(mass, H, B) if j else ([], mass.copy())
        new = Counter()
        covered_potential = 0
        before_high = sum(w * root_floor(v, 4) for v, w in mass.items() if v > B)
        stage_high_charge = 0
        for a, M, b, w in cells:
            for v in range(a, a + M * (1 << b), M):
                covered_potential += w * root_floor(v, 4)
                x, _, _, _, kind = graph.block(v, b)
                require(kind != 'exit', 'admissible cells cannot exit')
                if kind == 'cycle':
                    killed += w
                else:
                    new[x] += w
        for v, w in residual.items():
            length = k if j == 0 else max(1, v.bit_length() - 1)
            x, _, _, _, kind = graph.block(v, length)
            if kind == 'exit':
                escaped += w
                terminal = H
            elif kind == 'cycle':
                killed += w
                terminal = 0
            else:
                new[x] += w
                terminal = x
            if j:
                d = w * (root_floor(terminal, 4) - root_floor(v, 4))
                if v > B:
                    stage_high_charge += max(0, d + w)
                    charge_by_height[v.bit_length() - 1] += max(0, d + w)
                    if d - w > 0 and first_positive_residual is None:
                        first_positive_residual = dict(
                            stage=j + 1,
                            v=v,
                            mass=w,
                            endpoint=terminal,
                            length=length,
                            kind=kind,
                        )
                for dest in (
                    [residual_positive, high_residual_positive]
                    if v > B
                    else [residual_positive]
                ):
                    dest[0] += max(0, d - w)
                    dest[1] += max(0, d + w)
        mass = new
        require(sum(mass.values()) + escaped + killed == R - 1, 'source conservation')
        current = potential(mass, escaped, H, 4)
        U[0] += max(0, current[0] - previous[1])
        U[1] += max(0, current[1] - previous[0])
        rows.append(
            dict(
                stage=j + 1,
                live=sum(mass.values()),
                states=len(mass),
                cells=len(cells),
                residual_sources=sum(residual.values()),
                covered_high_potential_fraction=covered_potential / before_high
                if before_high
                else 0,
                high_residual_charge_over_initial=stage_high_charge / initial[0],
                potential_ratio=current[1] / initial[0],
            )
        )
        previous = current
        j += 1
        require(j <= H, 'complete stopping')
    return dict(
        map=[q, c],
        k=k,
        R=R,
        H=H,
        B=B,
        blocks=rows,
        exits=escaped,
        killed=killed,
        U_over_initial=[x / initial[0] for x in U],
        residual_positive_over_initial=[x / initial[0] for x in residual_positive],
        high_residual_positive_over_initial=[
            x / initial[0] for x in high_residual_positive
        ],
        exact_U=U,
        exact_residual_positive=residual_positive,
        exact_high_residual_positive=high_residual_positive,
        scale=SCALE,
        high_charge_by_dyadic_height=dict(charge_by_height),
        first_positive_residual=first_positive_residual,
    )
