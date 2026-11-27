"""Complete first-meeting decompositions; no finite trace stands for divergence."""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction

from .annulus import integer_log
from .graph import boundary_graph


def require(value, message):
    if not value:
        raise ValueError(message)


def odd_path(n, H, q, c):
    path, exponents = [], []
    while n % 2 == 0:
        n //= 2
    seen = set()
    while n < H:
        require(n not in seen, ('cycle in exiting path', n, H, q, c))
        seen.add(n)
        path.append(n)
        raw = q * n + c
        if raw // 2 >= H:
            return path, exponents, raw // 2
        e = 0
        while raw % 2 == 0:
            raw //= 2
            e += 1
        exponents.append(e)
        n = raw
    raise ValueError('odd path exited unexpectedly')


def analyse(A, q, c, selected=True):
    H, D = 2 * A, A // 2
    ann, _ = boundary_graph(D, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    sources = [
        n
        for n in range(A + 1 if selected else D + 1, H, 2)
        if not selected or ((q * n + c) % 4 == 0 and q * n + c < 4 * A)
    ]
    support = sorted({ann[n] for n in sources if 0 < ann[n] < D})
    groups = defaultdict(list)
    paths = {}
    for b in support:
        if full[b] < H:
            continue
        p, es, label = odd_path(b, H, q, c)
        require(label == full[b], ('odd compression mask', A, q, c, b))
        paths[b] = (p, es, {v: i for i, v in enumerate(p)})
        groups[label].append(b)
    masses = Counter({a: len(bs) for a, bs in groups.items()})
    J = sum(g * g for g in masses.values())
    visit = Counter(v for p, _, _ in paths.values() for v in p)
    edge_numerator = sum(
        2 * hv * (masses[full[v]] - hv) * (H // (1 << (v.bit_length() - 1)))
        for v, hv in visit.items()
    )
    Z = Fraction(edge_numerator, H)
    shell_numerators = Counter()
    for v, hv in visit.items():
        shell_numerators[v.bit_length() - 1] += 2 * hv * (masses[full[v]] - hv)
    # Local first-meeting identity, checked independently of the cut formula.
    length_to = Counter()
    source_odd = set()
    children = defaultdict(set)
    for p, _, _ in paths.values():
        source_odd.add(p[0])
        distance = 0
        for i, v in enumerate(p):
            length_to[v] += distance
            if i + 1 < len(p):
                children[p[i + 1]].add(v)
                distance += H // (1 << (v.bit_length() - 1))
    require(
        len(source_odd) == len(paths), 'distinct top endpoints have distinct odd parts'
    )
    local_numerator = 0
    for v, hv in visit.items():
        require(
            hv == int(v in source_odd) + sum(visit[u] for u in children[v]),
            'complete incoming source mass',
        )
        for u in children[v]:
            incoming_length = length_to[u] + visit[u] * (
                H // (1 << (u.bit_length() - 1))
            )
            local_numerator += 2 * (hv - visit[u]) * incoming_length
    require(local_numerator == edge_numerator, 'local first-meeting distance identity')
    if (A, q, c, selected) == (128, 3, 1, True):
        require(
            visit[55] == visit[83] == 1 and masses[full[55]] == 3,
            'positive remote cut mass at an unbranched edge',
        )
        require(
            children[83] == {55} and 83 not in source_odd,
            'there is no immediate sibling or source at 83',
        )
        require(Fraction(5, 8) == Z, 'complete small weighted-distance witness')
    h = integer_log(H, q)
    out = Counter(
        dict.fromkeys(
            [
                "unordered_pairs",
                "ancestor",
                "branch",
                "max_arm",
                "max_stem",
                "beyond_root_modulus",
                "both_beyond_root_modulus",
                "below_A_over_8",
            ],
            0,
        )
    )
    depth = Counter()
    levels = Counter()
    witness = None
    distances = Counter()
    sum_pair_distance = 0
    for a, bs in groups.items():
        for ix, b in enumerate(bs):
            pb, eb, ib = paths[b]
            for d in bs[ix + 1 :]:
                pd, ed, id_ = paths[d]
                i = next(i for i, v in enumerate(pb) if v in id_)
                v = pb[i]
                j = id_[v]
                require(pb[i:] == pd[j:], 'unique common suffix')
                out['unordered_pairs'] += 1
                distance_numerator = sum(
                    H // (1 << (w.bit_length() - 1)) for w in pb[:i] + pd[:j]
                )
                sum_pair_distance += 2 * distance_numerator
                distances[distance_numerator] += 2
                out['ancestor' if min(i, j) == 0 else 'branch'] += 1
                depth[max(i, j)] += 1
                levels[v.bit_length() - 1] += 1
                out['max_arm'] = max(out['max_arm'], i, j)
                out['max_stem'] = max(out['max_stem'], len(pb) - i - 1)
                if max(i, j) > h:
                    out['beyond_root_modulus'] += 1
                if min(i, j) > h:
                    out['both_beyond_root_modulus'] += 1
                if min(pb[: i + 1] + pd[: j + 1]) < A // 8:
                    out['below_A_over_8'] += 1
                if i and j:
                    require(eb[i - 1] != ed[j - 1], 'different first inverse exponents')
                    if witness is None or max(i, j) > witness['max_arm']:
                        witness = dict(
                            b=b,
                            d=d,
                            v=v,
                            label=a,
                            depths=[i, j],
                            max_arm=max(i, j),
                            inverse_words=[
                                list(reversed(eb[:i])),
                                list(reversed(ed[:j])),
                            ],
                        )
    count = sum(masses.values())
    require(count + 2 * out['unordered_pairs'] == J, 'pair partition')
    require(sum_pair_distance == edge_numerator, 'weighted tree-distance identity')
    # Every guard is exact.  The short-pair bound counts all integers in the
    # source band, so the (possibly sparse) actual source set needs no model.
    for t in [0, 1, 2, 3, 4, 6, 8]:
        eta = Fraction(2**t, 4 * A)
        if eta > Fraction(1, 4):
            continue
        balanced = count + sum(
            mult for dnum, mult in distances.items() if Fraction(dnum, H) <= eta
        )
        D = (2 * A * eta.numerator) // eta.denominator
        arithmetic_bound = Fraction(3 * A, 4) * (2 * D + 1) * (1 + 2 * A * eta)
        require(
            balanced <= arithmetic_bound, ('arithmetic short-pair bound', A, q, c, t)
        )
        require(
            arithmetic_bound + Z / eta >= J, ('complete distance split', A, q, c, t)
        )
    # J <= (25/4) A (1+Z)^(2/3), cubed to avoid roots or floating checks.
    require((4 * J) ** 3 <= (25 * A) ** 3 * (1 + Z) ** 2, 'optimized inequality')
    K = H.bit_length() - 1
    require(Fraction(K + 1, 2) * (J - count) >= Z, 'whole simple-path distance bound')
    return dict(
        A=A,
        map=[q, c],
        selected=selected,
        J=J,
        support=count,
        Z_numerator=Z.numerator,
        Z_denominator=Z.denominator,
        Z=float(Z),
        Z_power_three_eighths=Z**8 <= A**3,
        Z_power_163_over_128=Z**128 <= A**163,
        Z_le_A=Z <= A,
        shell_81_over_64=all(
            v**64 <= A**81 * (1 << (64 * r)) for r, v in shell_numerators.items()
        ),
        shell_cut_counts=dict(shell_numerators),
        root_modulus_depth=h,
        **out,
        depth_histogram=dict(depth),
        first_meeting_levels=dict(levels),
        deepest_branch=witness,
        unresolved=0,
    )
