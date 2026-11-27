"""Exact tests of smooth normalization and a shared-boundary quotient.

All acceptance comparisons use integers. Logs display sizes only.
This helper is run by the owning evidence/main.py.
"""

from __future__ import annotations

import itertools
import math
import random

import gmpy2
from flint import fmpq, fmpq_mat

from util.model import IntegerPath, log2, outside, product
from util.relations import kernel_basis


def prefix_data(checker, path, s):
    """Primitive positive prefix vector, independent of the later horizon."""
    p = IntegerPath(checker, path.M, path.seq[:s], path.name + "-prefix")
    xs = p.leaves(checker)
    d = gmpy2.gcd(*xs)
    u = [x // d for x in xs]
    Q = sum(x * x for x in u)
    A = sum(u)
    checker.check("primitive prefix gcd", gmpy2.gcd(*u) == 1)
    checker.check("prefix sum retains the bank", A == (p.m[-1] << p.N) // d)
    checker.check("positive boundary height", A <= Q <= A * A)
    if s:
        checker.check("norm valuation at two", Q % 8 == 2)
        checker.check("norm valuation at three", Q % 3 == 1)
    return d, u, Q, A


def lift_denominators(checker, path):
    rows = []
    for j in range(1, path.n + 1):
        d0, u, Q, A = prefix_data(checker, path, j - 1)
        D, K, C = path.seq[j - 1]
        d1 = gmpy2.gcd(d0, C)
        q = gmpy2.mpz(3) ** D * (d0 // d1)
        t = (C << path.B[j - 1]) // d1
        checker.check("coprime quotient data", gmpy2.gcd(q, t) == 1)
        b = gmpy2.gcd(Q, t)
        den = Q // b
        # The projected lift is (-t*u/Q, q); this is its primitive
        # integral representative, so it also gives its projective height.
        nums = [-(t // b) * z for z in u] + [q * den]
        checker.check("primitive projected lift", gmpy2.gcd(*nums) == 1)
        p = IntegerPath(checker, path.M, path.seq[:j], path.name + "-lift")
        xs = p.leaves(checker)
        checker.check("projected lift is still a relation", sum(a * x for a, x in zip(nums, xs)) == 0)
        if j >= 2:
            checker.check("projection denominator outside six", gmpy2.gcd(den, 6) == 1)
            checker.check("exact denominator lower bound", den * 2 * (C // d1) >= Q)
            checker.check("source-term denominator lower bound", den * 2 * (C // d1) >= u[0] ** 2)
        rows.append({"j": j, "D": D, "K": K, "q": str(q),
                     "norm_bits": log2(Q), "denominator_bits": log2(den),
                     "projective_height_bits": log2(max(map(abs, nums))),
                     "denominator": str(den) if j in (1, 2, 3, path.n) else None})
    return rows


def block_frame(checker, path, s, t):
    """One projective height for all quotient ratios AND the joining form.

    The identity-pivot quotient relation frame is [-W u^T/(g_s Q) | I].
    Its old-prefix all-ones joining coefficient is A/Q. Include 1 when
    taking the affine/projective height; clear the one common denominator.
    """
    d, u, Q, A = prefix_data(checker, path, s)
    p = IntegerPath(checker, path.M, path.seq[:t], path.name + "-block")
    xs = p.leaves(checker)
    smooth = gmpy2.mpz(3) ** (path.E[t] - path.E[s])
    gs = smooth * d
    checker.check("old prefix factor", all(x == gs * z for x, z in zip(xs[:s + 1], u)))
    W = xs[s + 1:]
    denom = gs * Q
    common = gmpy2.gcd(denom, gs * A, *W)
    largest = max(denom, gs * A, max(W) * max(u))
    H = largest // common
    checker.check("complete coefficient height integral", largest % common == 0)
    checker.check("joint denominator retains full ternary clock", (denom // common) % smooth == 0)
    checker.check("joint height dominates ternary clock", H >= smooth)
    # The boundary projector has one shared denominator Q. Its full
    # matrix height is Q: the gcd of all products u_i*u_j is one.
    checker.check("projector numerator primitive", gmpy2.gcd(*(z * z for z in u)) == 1)
    # If the actual projection map is part of the construction, include
    # its coefficients too. They remove any extra cancellation in Q.
    dt = gmpy2.gcd(*xs)
    checker.check("orthogonal map and frame common gcd", gmpy2.gcd(denom, gs * A, *W,
                *(gs * z * z for z in u)) == dt)
    H_map = largest // dt
    # A second, oblique projection uses the constant old-prefix vector.
    # It fixes the joining all-ones form, avoiding an extra joining factor.
    source_sum = gs * A
    flat_gcd = gmpy2.gcd(source_sum, *W)
    gamma = gmpy2.gcd(path.m[s], *(c for _, _, c in path.seq[s:t]))
    checker.check("constant-prefix full gcd", flat_gcd == (gamma << path.B[s]))
    flat_den = source_sum // flat_gcd
    flat_H = max(source_sum, max(W)) // flat_gcd
    checker.check("constant-prefix map and frame common gcd",
                gmpy2.gcd(source_sum, *W, *(gs * z for z in u)) == dt)
    flat_map_H = max(source_sum, max(W)) // dt
    checker.check("constant-prefix exact denominator", flat_den == smooth * (path.m[s] // gamma))
    checker.check("constant-prefix full height", flat_H >= smooth)
    # All source coefficients are equal, so the integer relation's first
    # change is the block boundary s, even for nonadjacent new coordinates.
    for pos, w in enumerate(W):
        g = gmpy2.gcd(source_sum, w)
        plateau = -(w // g)
        pivot = source_sum // g
        next_coefficient = pivot if pos == 0 else 0
        checker.check("constant-prefix first change retained",
                    (next_coefficient - plateau) % (gmpy2.mpz(1) << path.seq[s][1]) == 0)
    # Bound the full height after EXPLICITLY separating its 3-adic factor.
    # This is an algebraic height estimate, not a bound for Lambda.
    checker.check("flat residual paid by source and carry",
                flat_H * gamma * source_sum <= smooth * path.m[s] * p.X)
    checker.check("full map residual paid by boundary clock bank and carry",
                flat_map_H * dt * source_sum <= smooth * (path.m[s] << path.B[s]) * p.X)
    return {"start": s, "end": t, "N": path.B[t] - path.B[s],
            "D": path.E[t] - path.E[s], "boundary_norm_bits": log2(Q),
            "joining_height_bits": log2(Q // gmpy2.gcd(Q, A)),
            "frame_only_height_bits": log2(H),
            "joint_height_bits": log2(H_map), "height": H_map,
            "boundary_norm": Q,
            "plateau_frame_only_height_bits": log2(flat_H),
            "plateau_height": flat_map_H, "plateau_height_bits": log2(flat_map_H),
            "plateau_residual_bits": log2(flat_map_H) - log2(smooth),
            "boundary_bank_bits": log2(path.m[s]), "gamma_bits": log2(gamma)}


def geometric_cuts(path, lam):
    """Backward cuts ensure every completed block has the chosen ratio."""
    cuts = [path.n]
    while cuts[-1]:
        end = cuts[-1]
        start = max(j for j in range(end) if lam * path.B[j] <= path.B[end])
        cuts.append(start)
    return sorted(cuts)


def block_tests(checker, path):
    rows = []
    for lam in (4, 60, 100, 1000):
        cuts = geometric_cuts(path, lam)
        blocks = [block_frame(checker, path, s, t) for s, t in zip(cuts, cuts[1:])]
        boundary_clock = sum(path.B[s] for s in cuts[:-1])
        checker.check("geometric complete boundary clock", (lam - 1) * boundary_clock <= path.N)
        Hprod = product(b["height"] for b in blocks)
        flat_product = product(b["plateau_height"] for b in blocks)
        source_price = product((path.m[s] << path.B[s]) // gmpy2.gcd(path.M, *(c for _, _, c in path.seq[:t]))
                               for s, t in zip(cuts, cuts[1:]))
        checker.check("complete source and telescoped carry", flat_product * path.M <= source_price * path.X)
        checker.check("full block clock price", Hprod >= gmpy2.mpz(3) ** path.Etot)
        checker.check("flat full block clock price", flat_product >= gmpy2.mpz(3) ** path.Etot)
        # Compare with delta log X + eps N exactly, no deciding log.
        exceeds = Hprod ** 100 > path.X * (gmpy2.mpz(1) << (2 * path.N))
        flat_residual = gmpy2.mpq(flat_product, gmpy2.mpz(3) ** path.Etot)
        residual_bits = log2(flat_residual.numerator) - log2(flat_residual.denominator)
        log_clock_budget = sum(1 + math.log2(k + 1) for _, k, _ in path.seq)
        remaining_deficit = gmpy2.mpq(gmpy2.mpz(1) << path.N,
                                      path.M * product(c for _, _, c in path.seq)) / flat_residual
        naive_conversion_fails = remaining_deficit.numerator ** 100 > \
            remaining_deficit.denominator ** 100 * path.X * (gmpy2.mpz(1) << (2 * path.N))
        if path.name == "slow_256" and lam in (60, 100):
            checker.check("slow path full orthogonal price exceeds allowance", exceeds)
            checker.check("slow path full constant-prefix price exceeds allowance",
                          flat_product ** 100 > path.X * (gmpy2.mpz(1) << (2 * path.N)))
            checker.check("slow path refutes the constant-free conversion", naive_conversion_fails)
        rows.append({"lambda": lam, "cuts": cuts,
                     "boundary_norm_price": sum(b["boundary_norm_bits"] for b in blocks),
                     "joining_price": sum(b["joining_height_bits"] for b in blocks),
                     "joint_complete_price": log2(Hprod),
                     "plateau_complete_price": log2(flat_product),
                     "plateau_residual_price": residual_bits,
                     "log_clock_budget": log_clock_budget,
                     "conversion_A_needed_with_B_zero": max(0, (path.Lambda - .01 * path.logX - residual_bits) / log_clock_budget),
                     "naive_conversion_without_constant_fails_exactly": naive_conversion_fails,
                     "complete_boundary_bank_price": sum(b["boundary_bank_bits"] for b in blocks),
                     "complete_boundary_clock_price": boundary_clock,
                     "allowance": .01 * path.logX + .02 * path.N,
                     "exceeds_allowance_exactly": exceeds,
                     "plateau_exceeds_allowance_exactly": flat_product ** 100 > path.X * (gmpy2.mpz(1) << (2 * path.N)),
                     "blocks": [{k: v for k, v in b.items() if k not in ("height", "boundary_norm", "plateau_height")} for b in blocks]})
    return rows


def wedge_tests(checker, path):
    rows = []
    for s, r in ((1, 2), (2, 3), (4, 4)):
        if s + r > path.n:
            continue
        p = IntegerPath(checker, path.M, path.seq[:s + r], path.name + "-wedge")
        xs = p.leaves(checker)
        basis, _ = kernel_basis(checker, xs)
        _, u, Q, _ = prefix_data(checker, path, s)
        projected = []
        for index in range(s, s + r):
            row = [int(basis[index, j]) for j in range(s + r + 1)]
            dot = sum(a * z for a, z in zip(row[:s + 1], u))
            rational = [gmpy2.mpq(dot * z, Q) for z in u] + list(map(gmpy2.mpq, row[s + 1:]))
            checker.check("block projected exact relation", sum(a * x for a, x in zip(rational, xs)) == 0)
            projected.append([fmpq(int(a.numerator), int(a.denominator)) for a in rational])
        common_den = 1
        nonzero = 0
        for columns in itertools.combinations(range(s + r + 1), r):
            determinant = fmpq_mat([[row[j] for j in columns] for row in projected]).det()
            den = int(determinant.denominator)
            checker.check("wedge denominator occurs once", int(Q) % den == 0)
            if sum(j <= s for j in columns) >= 2:
                checker.check("old block is rank one", determinant == 0)
            if determinant:
                nonzero += 1
                common_den = math.lcm(common_den, den)
        checker.check("projected quotient independent", nonzero > 0)
        rows.append({"start": s, "new_rank": r, "norm_bits": log2(Q),
                     "wedge_denominator_bits": log2(common_den),
                     "nonzero_maximal_minors": nonzero})
    return rows


def packet_tests(checker, path, rng):
    xs = path.leaves(checker)
    floor_ok = not path.floor_failures()
    samples = []
    for trial in range(12):
        ids = list(range(path.n))
        rng.shuffle(ids)
        width = min(path.n, 2 + trial % 7)
        packets = [sorted(ids[j:j + width]) for j in range(0, len(ids), width)]
        raw_ratio = gmpy2.mpq(1)
        packet_outs, tip_cores = [], []
        tip = 0
        holes = 0
        selected_nonfinal = 0
        for ids in packets:
            lo, hi = min(ids), max(ids)
            P = outside(sum(xs[i + 1] for i in ids))
            cores = product(path.seq[i][2] for i in ids)
            hole_clock = sum(path.seq[i][1] for i in range(lo, hi) if i not in ids)
            selected_clock = sum(path.seq[i][1] for i in ids[:-1])
            # First bound does not need the floors; second does.
            exact_lower = (path.seq[hi][2] << (path.B[hi] - path.B[lo]))
            checker.check("arbitrary packet last leaf", P >= exact_lower)
            if floor_ok:
                power = 49 * selected_clock + 1000 * hole_clock
                if 1000 * (P.bit_length() - 1) >= 1000 * cores.bit_length() + power:
                    tax_holds = True
                else:
                    tax_holds = P ** 1000 >= cores ** 1000 * (gmpy2.mpz(1) << power)
                checker.check("full packet floor tax", tax_holds)
            packet_outs.append(P)
            tip_cores.append(path.seq[hi][2])
            raw_ratio *= gmpy2.mpq(P, cores)
            tip += path.seq[hi][1]
            holes += hole_clock
            selected_nonfinal += selected_clock
        checker.check("partition clock account", selected_nonfinal + tip == path.N)
        checker.check("collapsed deficit with all holes",
                      product(packet_outs) >= product(tip_cores) << (path.N - tip + holes))
        if trial in (0, 11):
            samples.append({"packets": len(packets), "tip_clock": tip,
                            "hole_clock": holes,
                            "proved_floor_tax": .049 * selected_nonfinal + holes,
                            "actual_packet_price": log2(raw_ratio.numerator) - log2(raw_ratio.denominator)})
    return samples



def normalization_tests(checker, fixtures, controls, quick=False):
    """Complete map/frame, quotient, wedge and packet checks on exact paths."""
    results = {"fixtures": [], "polynomial_controls": []}
    rng = random.Random(383)
    for name in ("source_one", "source_113", "slow_256", "clock_120", "clock_160"):
        path = fixtures[name]
        results["fixtures"].append({
            "name": name, "N": path.N, "E": path.Etot,
            "lifts": lift_denominators(checker, path),
            "blocks": block_tests(checker, path),
            "wedges": wedge_tests(checker, path),
            "packets": packet_tests(checker, path, rng)})
    for path, row in controls:
        results["polynomial_controls"].append({
            "name": row["name"], "floor_failures": path.floor_failures(),
            "blocks": block_tests(checker, path),
            "lifts": lift_denominators(checker, path),
            "packets": packet_tests(checker, path, rng)})
    minus_u = [9, -1]
    checker.check("native minus exact equation", 9 * 5 - 5 == 8 * 5)
    checker.check("native minus fails positive norm bound",
                  sum(z*z for z in minus_u) > sum(minus_u)**2)
    five_u = [25, 7]
    checker.check("native five exact equation", sum(five_u) == 32)
    checker.check("native five primitive norm",
                  sum(z*z for z in five_u) % 8 == 2 and sum(z*z for z in five_u) % 5 != 0)
    return results
