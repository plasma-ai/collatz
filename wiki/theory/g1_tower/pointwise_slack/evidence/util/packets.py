"""Fully charged greedy packet rules and exact polynomial controls.

Floating scores select a tree; every selected tree's identities are exact.
No claim that either greedy rule finds an optimal tree is made.
"""

from __future__ import annotations

import gmpy2
from gmpy2 import mpq, mpz

from .model import (IntegerPath, gain_ratio, log2, replay_tree,
                    require, subtotal_node)


def scale_diagnostics(checker, path, cap):
    """Dyadic clock thresholds, consecutive packets, full arity gcd credit."""
    xs = path.leaves(checker)
    units = [(i, i, x) for i, x in enumerate(xs)]
    nodes, level = [], 0

    def clock(unit):
        lo, hi, _ = unit
        return path.B[hi] - (path.B[lo - 1] if lo > 0 else 0)

    while len(units) > 1:
        level += 1
        groups, current = [], []
        for unit in units:
            current.append(unit)
            if sum(clock(u) for u in current) * path.n >= path.N * 2**level or len(current) == cap:
                groups.append(current)
                current = []
        if current:
            groups.append(current)
        if len(groups) == len(units):
            groups = [units[i:i + 2] for i in range(0, len(units), 2)]
        next_units = []
        for group in groups:
            if len(group) == 1:
                next_units.append(group[0])
            else:
                node = subtotal_node(checker, [u[2] for u in group])
                nodes.append(node)
                next_units.append((group[0][0], group[-1][1], node["total"]))
        units = next_units
    replay_tree(checker, path, nodes)
    proper = sum(log2(row["outside"]) for row in nodes[:-1])
    credit = sum((row["arity"] + .01) * log2(row["gcd"]) for row in nodes)
    return dict(edges=path.n, cap=cap, levels=level, internal_nodes=len(nodes),
                proper_out_bits=proper, gcd_credit_bits=credit,
                complete_price_without_constants=.01 * path.logX + 1.01 * proper - credit)


def subset_diagnostics(checker, path):
    """Enumerate all binary source chains; floating optimization, exact replay."""
    xs = path.leaves(checker)
    size = 1 << len(xs)
    sums = [mpz(0)] * size
    for mask in range(1, size):
        bit = mask & -mask
        sums[mask] = sums[mask ^ bit] + xs[bit.bit_length() - 1]
    best, choices, tested = [0.0] * size, {}, 0
    largest_gcd = largest_profitable_gcd = 0.0
    for mask in range(3, size, 2):
        tolls = mask ^ 1
        branch = tolls
        while branch:
            source = mask ^ branch
            node = subtotal_node(checker, [sums[source], sums[branch]])
            surplus = max(node["surplus"], 0.0)
            value = best[source] + surplus
            largest_gcd = max(largest_gcd, log2(node["gcd"]))
            if surplus > 1e-8:
                largest_profitable_gcd = max(largest_profitable_gcd, log2(node["gcd"]))
            if mask not in choices or value > best[mask]:
                best[mask] = value
                choices[mask] = source, branch
            tested += 1
            branch = (branch - 1) & tolls
    nodes = []

    def build(mask):
        if mask & (mask - 1) == 0:
            return sums[mask]
        if mask & 1:
            left, right = choices[mask]
        else:
            left = mask & -mask
            right = mask ^ left
        node = subtotal_node(checker, [build(left), build(right)])
        nodes.append(node)
        return node["total"]

    require(checker, "subset tree: full root", build(size - 1) == path.X)
    replay_tree(checker, path, nodes)
    selected = mpq(1)
    for node in nodes:
        selected *= gain_ratio(node)
    gain = float(gmpy2.log2(selected) / 100)
    require(checker, "subset tree: numerical selector agrees with exact chosen product",
            abs(gain - best[-1]) < 1e-8)
    return dict(edges=path.n, partitions=tested, selected_gain=gain,
                largest_gcd_bits=largest_gcd,
                largest_profitable_gcd_bits=largest_profitable_gcd)


def packet_diagnostics(checker, path, rule):
    xs = path.leaves(checker)
    remaining = set(range(1, len(xs)))
    source, source_max = xs[0], 0
    nodes, packets = [], []
    backfill_product = mpq(1)
    backfill_surplus = gain = gain_gcd_bits = 0.0
    record_nodes = backfill_nodes = nonconsecutive = 0
    while remaining:
        first = min(remaining)
        best = None
        for extra in [None] + sorted(remaining - {first}):
            indices = (first,) if extra is None else (first, extra)
            branch = sum((xs[i] for i in indices), mpz(0))
            branch_node = None if extra is None else subtotal_node(checker, [xs[first], xs[extra]])
            row = subtotal_node(checker, [source, branch])
            increment = -2.01 * log2(row["gcd"])
            if len(indices) < len(remaining):
                increment += 1.01 * log2(row["outside"])
            if branch_node is not None:
                increment += 1.01 * log2(branch_node["outside"]) - 2.01 * log2(branch_node["gcd"])
            key = row["surplus"] if rule == "surplus" else -increment
            if best is None or key > best[0]:
                best = key, indices, branch_node, row, increment
        require(checker, "packet rule has a legal choice", best is not None)
        _, indices, branch_node, row, increment = best
        if branch_node is not None:
            require(checker, "packet subtree: nonpositive functional",
                    branch_node["numerator"] <= branch_node["denominator"])
            nodes.append(branch_node)
        is_backfill = source_max > max(indices)
        if is_backfill:
            require(checker, "packet backfill: exact bound",
                    row["numerator"] * source <= row["denominator"] * row["total"])
            backfill_product *= max(mpq(row["numerator"], row["denominator"]), mpq(1))
            backfill_surplus += max(row["surplus"], 0)
            backfill_nodes += 1
        else:
            record_nodes += 1
        if len(indices) == 2 and indices[1] != first + 1:
            nonconsecutive += 1
        gain += max(row["surplus"], 0)
        if row["surplus"] > 0:
            gain_gcd_bits += log2(row["gcd"])
        packets.append(dict(indices=indices, kind="backfill" if is_backfill else "record",
                            surplus=row["surplus"], gcd_bits=log2(row["gcd"]),
                            complete_increment=increment))
        nodes.append(row)
        source = row["total"]
        source_max = max(source_max, *indices)
        remaining.difference_update(indices)
    require(checker, "packet tree: all leaves used", source == sum(xs))
    require(checker, "packet tree: whole backfill bound", backfill_product <= mpq(source, xs[0]))
    replay_tree(checker, path, nodes)
    proper = sum(log2(row["outside"]) for row in nodes[:-1])
    credit = sum(2.01 * log2(row["gcd"]) for row in nodes)
    carry = float(gmpy2.log1p(mpq(source - xs[0], xs[0])) / gmpy2.log(2))
    return dict(rule=rule, edges=path.n, N=path.N, Lambda=path.Lambda,
                target_margin=path.Lambda - .01 * path.logX,
                proper_out_bits=proper, gcd_credit_bits=credit,
                complete_price_without_constants=.01 * path.logX + 1.01 * proper - credit,
                selective_gain=gain, selective_residual=path.Lambda - gain,
                positive_gain_gcd_bits=gain_gcd_bits, real_growth_bits=carry,
                backfill_gain=backfill_surplus, record_nodes=record_nodes,
                backfill_nodes=backfill_nodes, nonconsecutive_packets=nonconsecutive,
                packets=packets)


def polynomial_controls(checker):
    paths = []
    for k in (24, 186, 348):
        z = mpz(1) << k
        require(checker, "inverse family: ternary residue", z % 243 == 10)
        bank = (z * z - z - 9) // 81
        seq = [(2, 4, 16 * bank - 9), (2, k, 1), (2, k, 1)]
        path = IntegerPath(checker, 1, seq, f"inverse_k{k}")
        failures = path.floor_failures()
        require(checker, "inverse family: exact floor failure index", failures == [0])
        require(checker, "inverse family: source-one return", path.m[-1] == 1)
        paths.append(path)
    for s in (2, 3, 4):
        for bump in (1, 2):
            d = 1 + bump * (1 << (2 * s - 1))
            bank, seq = mpz(1), []
            for _ in range(s):
                seq.append((d, 2, 1))
                numerator = mpz(3)**d * bank + 1
                require(checker, "forward family: integral forward bank", numerator % 4 == 0)
                bank = numerator // 4
            k = (9 * bank).bit_length()
            seq.append((2, k, (mpz(1) << k) - 9 * bank))
            path = IntegerPath(checker, 1, seq, f"forward_s{s}_b{bump}")
            failures = path.floor_failures()
            expected = [] if (s, bump) == (2, 1) else [s]
            require(checker, "forward family: exact floor failure index", failures == expected)
            require(checker, "forward family: source-one return", path.m[-1] == 1)
            paths.append(path)
    result = []
    for path in paths:
        c = path.least_integer_envelope()
        path.check_envelope(checker, c)
        result.append((path, dict(name=path.name, floor_failures=path.floor_failures(),
                                 exact_integer_envelope_constant=c,
                                 sequence=[dict(D=d, K=k, C=str(toll)) for d, k, toll in path.seq])))
    return result
