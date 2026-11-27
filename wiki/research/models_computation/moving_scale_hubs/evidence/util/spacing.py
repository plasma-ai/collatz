"""Finite-arm integer spacing and complete-mask first-dip packets.

All graph labels are complete first exits or internal cycles. No word law,
independent branches, or capped future is substituted for that label.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from util.finite_forks import component_paths, measure
from util.graph import boundary_graph, step
from util.pairs import odd_path


def packet_moment(packets, H, q, c, K):
    """Keep distinct actual first-dip integers, their masses and original ages."""
    ps = {}
    labels = {}
    for u in packets:
        ps[u], _, labels[u] = odd_path(u, H, q, c)
    units, weighted = Fraction(), Fraction()
    P = max(map(len, packets.values()), default=0)
    local_failure = None
    roots = list(packets)
    for i, u in enumerate(roots):
        p = ps[u]
        pos = {v: j for j, v in enumerate(p)}
        for z in roots[i + 1 :]:
            if labels[u] != labels[z]:
                continue
            qpath = ps[z]
            common = next(
                ((pos[v], k, v) for k, v in enumerate(qpath) if v in pos), None
            )
            if common is None:
                continue
            j, k, v = common
            if not (j and k and max(j, k) <= K):
                continue
            mu = sum(age + j <= K for _, age, _ in packets[u])
            mz = sum(age + k <= K for _, age, _ in packets[z])
            term = Fraction(2, 1 << (v.bit_length() - 1))
            units += term
            weighted += term * mu * mz
            if mu * mz > P and local_failure is None:
                local_failure = dict(
                    low_roots=[u, z],
                    meeting=v,
                    masses=[mu, mz],
                    maximum_packet=P,
                    odd_distances=[j, k],
                    exit=labels[u],
                )
    return dict(
        unit_fork=str(units),
        weighted_fork=str(weighted),
        amplification=str(weighted / units) if units else None,
        maximum_packet=P,
        linear_majorant=str(P * units),
        linear_bound_holds=weighted <= P * units,
        local_failure=local_failure,
    )


def prefixes(b, H, q, c, K):
    n, j, S, correction = b, 0, 0, Fraction(1)
    path = []
    seen = set()
    while n < H:
        if n in seen:
            raise ValueError('a complete exit label contains a cycle')
        seen.add(n)
        if n % 2:
            if j <= K:
                if q**j * b * correction != (1 << S) * n:
                    raise ValueError('literal affine product identity')
                path.append((n, j, S, correction))
            correction *= Fraction(q * n + c, q * n)
            j += 1
        n = step(n, q, c)
        S += 1
    return path, n


def run(A, q, c, selected, extra_Rs=None):
    H = 2 * A
    K = 32 * (A.bit_length() - 1) + 7
    ann, _ = boundary_graph(A // 2, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    starts = [
        n
        for n in range(A + 1 if selected else A // 2 + 1, H, 2)
        if not selected or ((q * n + c) % 4 == 0 and q * n + c < 4 * A)
    ]
    support = {ann[n] for n in starts if 0 < ann[n] < A // 2}
    # Ternary first dips lie in the factor-two source band used by the proof.
    # The native quinary lower band is [A/4,A/2) as well: ordinary first
    # lower exits are halving steps, regardless of the odd multiplier.
    if not all(A // 4 <= b < A // 2 for b in support):
        raise ValueError('ordinary first-dip source band')
    paths, labels = {}, {}
    for b in support:
        if full[b] >= H:
            paths[b], labels[b] = prefixes(b, H, q, c, K)
            if labels[b] != full[b]:
                raise ValueError('complete first-exit label')
    incoming = defaultdict(Counter)
    for b, p in paths.items():
        for i in range(1, len(p)):
            incoming[p[i][0]][p[i - 1][0]] += 1
    B = {
        v: sum(z.values()) ** 2 - sum(t * t for t in z.values())
        for v, z in incoming.items()
    }
    W = sum((Fraction(z, 1 << (v.bit_length() - 1)) for v, z in B.items()), Fraction())
    if A <= 4096:
        checked = measure(
            {b: [t[0] for t in p] for b, p in paths.items()}, labels, H, K, direct=True
        )
        if Fraction(checked['W']) != W:
            raise ValueError('direct first-meeting check')
    low = 1 << (4 * K - 1).bit_length()
    Rs = []
    while low <= A // 4:
        Rs.append(low)
        low *= 2
    if extra_Rs is not None:
        Rs = sorted(set(Rs).union(r for r in extra_Rs if 4 * K <= r <= A // 4))
    rows = []
    for R in Rs:
        eta = Fraction(K, R)
        if not eta <= Fraction(1, 4):
            raise ValueError('spacing regime')
        good = defaultdict(Counter)
        packets = defaultdict(list)
        fixed_exponents = defaultdict(Counter)
        near_root = defaultdict(set)
        good_origins = defaultdict(list)
        for b, p in paths.items():
            prior_good = True
            for i, (v, j, S, F) in enumerate(p):
                if prior_good:
                    if not 1 - eta <= F <= 1 / (1 - eta):
                        raise ValueError('correction interval')
                    fixed_exponents[v, j][S] += 1
                    near_root[v].add(b)
                    if v < R:
                        packets[v].append((b, j, p[i - 1][0] if i else None))
                prior_good = prior_good and v >= R
                if i and prior_good:
                    good[v][p[i - 1][0]] += 1
                    good_origins[v].append((b, p[i - 1][0]))
        for (v, j), counts in fixed_exponents.items():
            if len(counts) > 2:
                raise ValueError('more than two binary exponents at one odd depth')
            if max(counts.values()) > 1 + 2 * A * eta:
                raise ValueError('integer source interval width')
        h_bound = 2 * (K + 1) * (1 + 2 * A * eta)
        if any(len(bs) > h_bound for bs in near_root.values()):
            raise ValueError('finite-arm thin-prefix population bound')
        Bg = {
            v: sum(z.values()) ** 2 - sum(t * t for t in z.values())
            for v, z in good.items()
        }
        Wg = sum(
            (Fraction(z, 1 << (v.bit_length() - 1)) for v, z in Bg.items()), Fraction()
        )
        Qg = sum(Bg.values())
        N = len(paths)
        pair_bound = 3 * N * (2 * K + 1) * (1 + 2 * A * eta)
        mass_bound = Fraction(2, R) * pair_bound
        if not (0 <= Wg <= W and Qg <= pair_bound and Wg <= mass_bound):
            raise ValueError('good/bad partition or spacing bound')
        L = sum(map(len, packets.values()))
        dip_bound = mass_bound + L * (L - 1) + Fraction(4 * L * N, R)
        if dip_bound < W:
            raise ValueError('fork mass from the deep-escape first moment')
        boundary_fork = None
        for u, ps in packets.items():
            incoming_packet = defaultdict(list)
            for b, j, prev in ps:
                if prev is not None:
                    incoming_packet[prev].append((b, j))
            if len(incoming_packet) >= 2:
                children = sorted(incoming_packet)
                a, z = children[:2]
                boundary_fork = dict(
                    root=u,
                    children=[a, z],
                    sources=[incoming_packet[a][0], incoming_packet[z][0]],
                    packet_mass=len(ps),
                    exit=full[u],
                )
                break
        rows.append(
            dict(
                R=R,
                eta=str(eta),
                W_good=str(Wg),
                W_bad=str(W - Wg),
                good_pairs=Qg,
                good_pair_bound=str(pair_bound),
                good_mass_bound=str(mass_bound),
                low_packets=len(packets),
                low_sources=sum(map(len, packets.values())),
                max_packet=max(map(len, packets.values()), default=0),
                boundary_fork=boundary_fork,
                deep_first_moment_upper=str(dip_bound),
                packet_moment=packet_moment(packets, H, q, c, K),
            )
        )
    return dict(
        A=A,
        map=[q, c],
        selected=selected,
        K=K,
        sources=len(paths),
        W=str(W),
        tests=rows,
    )


def sparse_tests():
    asset = Path(__file__).resolve().parents[1] / 'assets/narrow_components.json'
    rows = []
    for record in json.loads(asset.read_text()):
        modulus = 3 ** record['depth']
        residue = int(record['residue'])
        if residue % 2 == 0:
            residue += modulus
        H = 1 << (2 * modulus.bit_length() + 30)
        root = residue + ((4 * H // 5 - residue) // (2 * modulus)) * (2 * modulus)
        old_paths, labels = component_paths(root, H)
        A = H // 2
        K = 32 * (A.bit_length() - 1) + 7
        R = H // record['den']
        eta = Fraction(K, R)
        fixed = defaultdict(Counter)
        for b in old_paths:
            path, a = prefixes(b, H, 3, 1, K)
            if a != labels[b] or [z[0] for z in path] != old_paths[b]:
                raise ValueError('complete sparse path or cutoff changed')
            if any(v < R for v, _, _, _ in path):
                raise ValueError('sparse tree escaped its certified thin band')
            for v, j, S, F in path:
                if not 1 - eta <= F <= 1 / (1 - eta):
                    raise ValueError('sparse product correction interval')
                fixed[v, j][S] += 1
        for counts in fixed.values():
            if len(counts) > 2 or max(counts.values()) > 1 + 2 * A * eta:
                raise ValueError('sparse integer spacing')
        measured = measure(old_paths, labels, H, K, direct=True)
        bound = Fraction(6 * len(old_paths), R) * (2 * K + 1) * (1 + 2 * A * eta)
        if Fraction(measured['W']) > bound:
            raise ValueError('sparse finite-arm upper bound')
        rows.append(
            dict(
                depth=record['depth'],
                den=record['den'],
                H_exponent=H.bit_length() - 1,
                sources=len(old_paths),
                W=measured['W'],
                bound=str(bound),
            )
        )
    return rows
