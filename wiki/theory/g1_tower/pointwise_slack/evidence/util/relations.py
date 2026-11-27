"""Exact finite tests of integral relation flags and complete packet collapse.

LLL supplies candidate relations only. Every row and the unimodular transform
are certified exactly; no shortest-vector or global-optimum claim is made.
"""

from __future__ import annotations

import random
from fractions import Fraction

import gmpy2
from flint import fmpz_mat

from util.model import (IntegerPath, log2, outside, product, replay_tree,
                        subtotal_node)


def kernel_basis(checker, x):
    """Unimodular gcd elimination: a saturated Z-kernel, not pairwise rows."""
    size = len(x)
    bez = [1] + [0] * (size - 1)
    common = int(x[0])
    basis = []
    for j in range(1, size):
        new, u, v = map(int, gmpy2.gcdext(common, int(x[j])))
        row = [-(int(x[j]) // new) * b for b in bez]
        row[j] += common // new
        basis.append(row)
        bez = [u * b for b in bez]
        bez[j] += v
        common = new
    checker.check("Bezout gcd", sum(b * int(z) for b, z in zip(bez, x)) == common)
    checker.check("kernel", all(sum(b * int(z) for b, z in zip(row, x)) == 0 for row in basis))
    return fmpz_mat(basis), common


def full_tree(checker, path, rng):
    xs = path.leaves(checker)
    nodes = []
    def rec(ids):
        if len(ids) == 1:
            return xs[ids[0]], bool(ids[0] == 0), [ids[0]], []
        rng.shuffle(ids)
        r = rng.randint(2, min(5, len(ids)))
        cuts = [0] + sorted(rng.sample(range(1, len(ids)), r - 1)) + [len(ids)]
        kids = [rec(ids[a:b]) for a, b in zip(cuts, cuts[1:])]
        node = subtotal_node(checker, [v[0] for v in kids])
        nodes.append(node)
        source = 0 in ids
        if not source:
            checker.check("toll node has no smooth excess", node["smooth"] == 1)
        # A packet is a maximal source-free child of a source-containing node.
        packets = sum((v[3] for v in kids), [])
        if source:
            packets.extend(v[2] for v in kids if not v[1])
        return node["total"], source, list(ids), packets
    _, _, _, packets = rec(list(range(path.n + 1)))
    replay_tree(checker, path, nodes)
    packet_ratio = Fraction(1)
    packet_outs = []
    for ids in packets:
        P = outside(sum(xs[i] for i in ids))
        cores = product(path.seq[i - 1][2] for i in ids)
        packet_ratio *= Fraction(int(P), int(cores))
        packet_outs.append(P)
        lo, hi = min(ids) - 1, max(ids) - 1
        checker.check("packet exact last-term bound", P >= (path.seq[hi][2] << (path.B[hi] - path.B[lo])))
        checker.check("packet charge positive on floors", P >= cores)
    original = Fraction(1 << path.N, int(path.M * product(c for _, _, c in path.seq)))
    collapsed = Fraction(1 << path.N, int(path.M * product(packet_outs)))
    checker.check("full collapsed packet price", original == collapsed * packet_ratio)


def relation_tests(checker, fixtures, quick=False):
    results = {"trees": [], "blocking": [], "lattice": [], "quotient": [], "matching_controls": []}
    rng = random.Random(208)
    for name in ("source_one", "source_113", "slow_256", "clock_120", "clock_160"):
        path = fixtures[name]
        for _ in range(2 if quick else 8):
            full_tree(checker, path, rng)
        results["trees"].append({"name": name, "edges": path.n, "trees": 2 if quick else 8})
        for lam in (2, 4, 60):
            cuts = [1]
            while True:
                nxt = next((j for j in range(cuts[-1] + 1, path.n + 1)
                            if path.B[j] >= lam * path.B[cuts[-1]]), None)
                if nxt is None:
                    break
                cuts.append(nxt)
            if len(cuts) < 2:
                continue
            N = path.B[cuts[-1]]
            sum_start = sum(path.B[j] for j in cuts[:-1])
            sum_end = sum(path.B[j] for j in cuts[1:])
            checker.check("geometric source clocks", (lam - 1) * sum_start <= N)
            checker.check("geometric end clocks", (lam - 1) * sum_end <= lam * N)
            results["blocking"].append({"name": name, "lambda": lam, "cuts": cuts,
                "N": N, "start_clock_sum": sum_start, "end_clock_sum": sum_end,
                "source_bank_price": sum(log2(path.m[j]) for j in cuts[:-1]),
                "endpoint_bank_price": .01 * sum(log2(path.m[j]) for j in cuts[1:]),
                "whole_toll_price": sum(log2(path.seq[i][2]) for i in range(cuts[0], cuts[-1]))})
        # Saturated kernels and exact relation certification after LLL.
        for length in sorted(set(min(path.n, n) for n in (4, 8, 16, 32))):
            p = IntegerPath(checker, path.M, path.seq[:length], name)
            xs = p.leaves(checker)
            basis, common = kernel_basis(checker, xs)
            reduced, transform = basis.lll(transform=True)
            checker.check("LLL unimodular transform", abs(int(transform.det())) == 1 and transform * basis == reduced)
            short = None
            full_sup_price = 0
            full_euclidean_price = 0
            for r in range(reduced.nrows()):
                coeff = [int(reduced[r, j]) for j in range(reduced.ncols())]
                checker.check("reduced exact relation", sum(a * x for a, x in zip(coeff, xs)) == 0)
                first = next(j for j in range(length) if coeff[j + 1] != coeff[0])
                checker.check("first-change rigidity", (coeff[first + 1] - coeff[0]) % (1 << p.seq[first][1]) == 0)
                size = max(abs(a) for a in coeff)
                full_sup_price += log2(size)
                full_euclidean_price += .5 * log2(sum(a * a for a in coeff))
                row = {"height_bits": log2(size), "first_change": first,
                       "first_K": p.seq[first][1], "coefficients": list(map(str, coeff))}
                if short is None or row["height_bits"] < short["height_bits"]:
                    short = row
            results["lattice"].append({"name": name, "edges": length,
                "log_H_over_dimension": log2(max(xs) // common) / length,
                "full_sup_price": full_sup_price,
                "full_euclidean_price": full_euclidean_price,
                "exact_covolume_log": .5 * log2(sum(x * x for x in xs)) - log2(common),
                "one_percent_height": .01 * p.logX,
                "N": p.N,
                "shortest_found": short})
        # Prefix quotient generators, whose exact projection norms are rational squares.
        xs = path.leaves(checker)
        prefix_gcd = xs[0]
        norm_square = xs[0] ** 2
        dprev = path.M
        for j in range(1, path.n + 1):
            d = gmpy2.gcd(dprev, path.seq[j - 1][2])
            new_gcd = gmpy2.gcd(prefix_gcd, xs[j])
            q = prefix_gcd // new_gcd
            checker.check("prefix quotient index", q == 3 ** path.seq[j - 1][0] * (dprev // d))
            new_norm = norm_square + xs[j] ** 2
            square = Fraction(int(q * q * new_norm), int(norm_square))
            # Check a possible but unjustified transfer of dyadic rigidity to projections.
            if square < 1 << (2 * (path.seq[j - 1][1] - 1)):
                results["quotient"].append({"name": name, "j": j,
                    "D": path.seq[j - 1][0], "K": path.seq[j - 1][1],
                    "q": str(q), "projected_log_norm": log2(q) + .5 * (log2(new_norm) - log2(norm_square)),
                    "dyadic_log_bound": path.seq[j - 1][1] - 1})
            norm_square, prefix_gcd, dprev = new_norm, new_gcd, d
        if path.M == 1 and path.n >= 32:
            # Same clocks and source; every floor fails, but the quotient-index flag
            # is identical. The bank-envelope check is made with the original c.
            bank = path.M
            seq = []
            for d, k, _ in path.seq:
                y = gmpy2.mpz(3) ** d * bank
                unit = gmpy2.mpz(1) << (k + 1)
                c = ((gmpy2.mpz(1) << k) - y) % unit
                if c % 3 == 0:
                    c += unit
                c += 3 * unit
                bank = (y + c) >> k
                seq.append((d, k, c))
            control = IntegerPath(checker, 1, seq, "same-clock-large-toll")
            checker.check("control all floors fail", len(control.floor_failures()) == control.n)
            control.check_envelope(checker, 20)
            control_x = control.leaves(checker)
            running = control_x[0]
            for j in range(1, control.n + 1):
                new = gmpy2.gcd(running, control_x[j])
                checker.check("matching quotient-index flag", running // new == 3 ** control.seq[j - 1][0])
                running = new
            results["matching_controls"].append({"name": name, "edges": path.n,
                "source": 1, "envelope_constant": 20, "N": path.N,
                "E": path.Etot, "good_Lambda": path.Lambda,
                "control_Lambda": control.Lambda,
                "good_covolume_log": .5 * log2(sum(x * x for x in xs)),
                "control_covolume_log": .5 * log2(sum(x * x for x in control_x)),
                "good_log_X": path.logX, "control_log_X": control.logX,
                "sequence": [{"D": d, "K": k, "C": str(c)} for d, k, c in seq]})
    theta_upper = Fraction(179, 306)
    coefficient = Fraction(1, 100) + Fraction(1, 50) + theta_upper * Fraction(8, 5 * 59)
    checker.check("exact geometric margin", coefficient < Fraction(49, 1000))
    results["blocking_coefficient"] = str(coefficient)
    results["blocking_margin"] = str(Fraction(49, 1000) - coefficient)
    return results


def fixed_relation_controls(checker, fixtures):
    """Reconstruct finite refutations from their exact mathematical recipes."""
    rows = []
    d, k = 41, 65
    c = (gmpy2.mpz(1) << k) - gmpy2.mpz(3)**d
    checker.check("source-one loop toll", c == 420491770248316829)
    checker.check("source-one loop unit toll", c > 0 and gmpy2.gcd(c, 6) == 1)
    checker.check("source-one loop floor", c**1000 <= gmpy2.mpz(1) << (951*k))
    checker.check("source-one loop strict segment excess", c**100 < gmpy2.mpz(1) << (97*k))
    checker.check("geometric rational bound on log three", gmpy2.mpz(3)**306 < gmpy2.mpz(1) << 485)
    rows.append({"kind": "loop", "D": d, "K": k, "C": str(c)})

    p = fixtures["source_113"]
    xs = p.leaves(checker)
    root = subtotal_node(checker, xs)
    checker.check("nonpositive Psi still has smooth excess", root["smooth"] == 128)
    checker.check("nonpositive Psi exact ratio",
                  Fraction(int(root["numerator"]), int(root["denominator"])) == Fraction(128, 565))
    for h in (2, 4, 8, 16):
        mod = 1 << (2*h+1)
        source = (((1 << (2*h)) - 3**h - (1 << h)) * pow(3**(2*h), -1, mod)) % mod
        if source % 3 == 0:
            source += mod
        relation_height = 3**h * source
        for t in (0, 1, 2):
            d = h+t*(1 << (h-1))
            p = IntegerPath(checker, source, [(h, h, 1), (d, h, 1)], "persistent-family")
            xs = p.leaves(checker)
            checker.check("persistent-family floors", not p.floor_failures())
            checker.check("persistent-family fixed relation", xs[0] == relation_height*xs[1])
            rows.append({"kind": "persistent-family", "h": h, "t": t,
                         "source": str(source), "last_D": d,
                         "log_H_over_two": log2(max(xs))/2,
                         "log_relation_height": log2(relation_height),
                         "envelope_constant": p.least_integer_envelope()})

    path = fixtures["slow_256"]
    checker.check("retained slow path clock coverage",
                  path.n == 256 and path.M == 1 and path.N == 10769 and path.Etot == 10715)
    p = IntegerPath(checker, path.M, path.seq[:2], "projected-rigidity-counterexample")
    xs = p.leaves(checker)
    q = gmpy2.gcd(*xs[:2]) // gmpy2.gcd(*xs)
    checker.check("second-edge quotient index and binary clock", q == 9 and p.seq[1][1] == 25)
    checker.check("orthogonal projection violates transferred dyadic bound",
                  q*q*sum(z*z for z in xs) < (gmpy2.mpz(1) << 48)*sum(z*z for z in xs[:2]))
    for n in (4, 8, 16, 32):
        p = IntegerPath(checker, path.M, path.seq[:n], "persistent-explicit")
        xs = p.leaves(checker)
        checker.check("explicit persistent row", -71*xs[0]+23068601*xs[1]+5620446*xs[2] == 0)
    ranks = []
    for n in (8, 16, 32, 64, 128, 256):
        p = IntegerPath(checker, path.M, path.seq[:n], "rank-price")
        ceil_log_dimension = n.bit_length()
        smallest = sorted(d for d, _, _ in p.seq)
        for r in sorted({n//2, 3*n//4, n-1, n}):
            lower_twice = 3*sum(smallest[:r])-r*ceil_log_dimension
            budget_100 = p.X.bit_length()+2*p.N
            ranks.append({"n": n, "r": r, "lower_twice": lower_twice,
                          "budget_100": budget_100,
                          "exceeds": 50*lower_twice > budget_100})
            if (n, r) in ((32, 16), (32, 24), (256, 128), (256, 192)):
                checker.check("displayed rank-price obstruction", 50*lower_twice > budget_100)
    return {"controls": rows, "rank_prices": ranks}
