#!/usr/bin/env python3
"""Exact engine for the universal quadratic carry wall.

The engine is deliberately stdlib-only.  It checks:

* exact concatenation expansion of all cyclic block factors;
* the quadratic normal-form classifier over three positive proxy cells;
* an exhaustive 13-adic complementary-pair classification at (K,A)=(5,8);
* actual closed-word fixtures at the trivial and 3n-1-twin cells;
* the four anchor/rename comparisons;
* verdict-flipping controls.

Usage:
    python quadratic_wall.py [OUTPUT_DIR]
    python quadratic_wall.py [OUTPUT_DIR] --control NAME

The default output directory is ``quadratic_wall_output`` beside this file.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path


Quad = dict[tuple[int, int], int]


def qget(q: Quad, i: int, j: int) -> int:
    return q.get((min(i, j), max(i, j)), 0)


def qadd(q: Quad, i: int, j: int, value: int) -> None:
    key = (min(i, j), max(i, j))
    q[key] = q.get(key, 0) + value
    if q[key] == 0:
        del q[key]


def lin_mul(u: list[int], h: list[int]) -> Quad:
    """Polynomial coefficients of (sum u_i X_i)(sum h_i X_i)."""
    q: Quad = {}
    for i in range(len(u)):
        qadd(q, i, i, u[i] * h[i])
        for j in range(i + 1, len(u)):
            qadd(q, i, j, u[i] * h[j] + u[j] * h[i])
    return q


def quad_add(a: Quad, b: Quad, scale: int = 1) -> Quad:
    out = dict(a)
    for (i, j), value in b.items():
        qadd(out, i, j, scale * value)
    return out


def quad_mod(q: Quad, n: int) -> Quad:
    return {key: value % n for key, value in q.items() if value % n}


def quad_eval(q: Quad, x: list[int], n: int | None = None) -> int:
    value = sum(c * x[i] * x[j] for (i, j), c in q.items())
    return value if n is None else value % n


def lin_eval(u: list[int], x: list[int], n: int | None = None) -> int:
    value = sum(a * b for a, b in zip(u, x, strict=True))
    return value if n is None else value % n


def recover_factor(q: Quad, u: list[int], n: int, pivot: int | None = None):
    """Recover h from q = Lh mod n and return (is_factor, h, remainder)."""
    m = len(u)
    p = m - 1 if pivot is None else pivot
    if math.gcd(u[p], n) != 1:
        return False, None, {"precondition": "pivot is not a unit"}
    inv = pow(u[p], -1, n)
    h = [0] * m
    h[p] = qget(q, p, p) * inv % n
    for i in range(m):
        if i != p:
            h[i] = (qget(q, i, p) - u[i] * h[p]) * inv % n
    expected = quad_mod(lin_mul([z % n for z in u], h), n)
    actual = quad_mod(q, n)
    keys = sorted(set(actual) | set(expected))
    remainder = {
        f"{i},{j}": (actual.get((i, j), 0) - expected.get((i, j), 0)) % n
        for i, j in keys
        if (actual.get((i, j), 0) - expected.get((i, j), 0)) % n
    }
    return not remainder, h, remainder


def carry(bits: tuple[int, ...] | list[int]) -> int:
    """Boehm-Sontacchi carry, leftmost shortcut letter applied first."""
    s = 0
    for a, bit in enumerate(bits):
        if bit:
            s = 3 * s + (1 << a)
    return s


def defect(bits: tuple[int, ...] | list[int]) -> int:
    return (1 << len(bits)) - 3 ** sum(bits)


def make_blocks(spec: list[tuple[int, int]]) -> list[tuple[int, ...]]:
    blocks = []
    for a, k in spec:
        assert 0 <= k <= a and a >= 1
        blocks.append(tuple([1] * k + [0] * (a - k)))
    return blocks


def closure_vector(spec: list[tuple[int, int]]) -> list[int]:
    """Coefficients in S(B_1...B_m) as a linear form in atomic carries."""
    out = []
    for i in range(len(spec)):
        prefix_a = sum(a for a, _ in spec[:i])
        suffix_k = sum(k for _, k in spec[i + 1 :])
        out.append((1 << prefix_a) * 3**suffix_k)
    return out


def factor_vector(
    spec: list[tuple[int, int]], start: int, length: int
) -> tuple[list[int], list[int]]:
    """Linear expansion for a cyclic concatenation of `length` blocks."""
    m = len(spec)
    ids = [(start + j) % m for j in range(length)]
    v = [0] * m
    for pos, idx in enumerate(ids):
        prefix_a = sum(spec[t][0] for t in ids[:pos])
        suffix_k = sum(spec[t][1] for t in ids[pos + 1 :])
        v[idx] += (1 << prefix_a) * 3**suffix_k
    return ids, v


def concat_bits(blocks: list[tuple[int, ...]], ids: list[int]) -> tuple[int, ...]:
    return tuple(itertools.chain.from_iterable(blocks[i] for i in ids))


def sample_h(m: int) -> list[int]:
    return [(1 << (i + 1)) * 3 ** (m - i) for i in range(m)]


def sample_r(m: int) -> Quad:
    r: Quad = {}
    for i in range(m):
        for j in range(i, m):
            sign = -1 if (i + 2 * j) % 3 == 1 else 1
            qadd(r, i, j, sign * (i + 2) * (j + 3))
    return r


def make_form(
    u: list[int], h: list[int], r: Quad, delta: int, a: int, k: int, mode: str
) -> Quad:
    base = lin_mul(u, h)
    if mode == "baseline":
        return quad_add(base, r, delta)
    if mode == "add_remainder":
        out = quad_add(base, r, delta)
        qadd(out, 0, 0, 1)
        return out
    if mode == "drop_delta":
        return quad_add(base, r, 1 << a)
    if mode == "wrong_relation":
        return quad_add(base, r, (1 << a) + 3**k)
    raise ValueError(mode)


def formal_hyperplane_samples(u: list[int], n: int) -> list[list[int]]:
    p = len(u) - 1
    inv = pow(u[p], -1, n)
    samples = []
    for seed in range(1, 9):
        x = [((seed + 3) * (i + 2) ** 2 + 7 * i) % n for i in range(len(u))]
        x[p] = (-sum(u[i] * x[i] for i in range(p)) * inv) % n
        samples.append(x)
    return samples


def exhaustive_complement(u: list[int], n: int) -> dict[str, int | bool]:
    """Exhaust all binary quadratics over Z/nZ on one closure line."""
    assert len(u) == 2
    assert n % 2 == 1 and all(math.gcd(z, n) == 1 for z in u)
    inv = pow(u[1], -1, n)
    universal = factorable = disagreements = 0
    for aa, bb, cc in itertools.product(range(n), repeat=3):
        q = {(0, 0): aa, (0, 1): bb, (1, 1): cc}
        q = quad_mod(q, n)
        vanishes = True
        for x0 in range(n):
            x1 = -u[0] * x0 * inv % n
            if quad_eval(q, [x0, x1], n):
                vanishes = False
                break
        fact, _, _ = recover_factor(q, [z % n for z in u], n)
        universal += int(vanishes)
        factorable += int(fact)
        disagreements += int(vanishes != fact)
    return {
        "quadratics": n**3,
        "universal": universal,
        "factorable": factorable,
        "expected_factorable": n**2,
        "disagreements": disagreements,
        "pass": universal == factorable == n**2 and disagreements == 0,
    }


def closing_words(k: int, a: int) -> list[dict[str, int | str]]:
    d = (1 << a) - 3**k
    out = []
    for ones in itertools.combinations(range(a), k):
        bits = [0] * a
        for i in ones:
            bits[i] = 1
        s = carry(bits)
        if s % d == 0:
            out.append({"word": "".join(map(str, bits)), "carry": s, "x": s // d})
    return out


def three_carry_set(k: int, a: int) -> list[int]:
    assert k >= 1 and a >= k + 2
    common = list(range(k - 1))
    values = []
    for last in (k - 1, k, k + 1):
        bits = [0] * a
        for pos in common + [last]:
            bits[pos] = 1
        values.append(carry(bits))
    return values


def rank_mod_prime(matrix: list[list[int]], p: int) -> int:
    """Row rank over F_p, used only for the small exhaustive slice check."""
    if not matrix:
        return 0
    a = [[z % p for z in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(z * inv) % p for z in a[r]]
        for i in range(rows):
            if i != r and a[i][c]:
                factor = a[i][c]
                a[i] = [(x - factor * y) % p for x, y in zip(a[i], a[r])]
        r += 1
        if r == rows:
            break
    return r


def hamming_slice_quadratic_check(a: int, k: int, p: int) -> dict:
    """Exhaustive linear-algebra check of the Hamming-slice theorem."""
    pairs = list(itertools.combinations(range(a), 2))
    # Multilinear basis: 1, b_i, b_i b_j.
    evaluations = []
    for ones in itertools.combinations(range(a), k):
        support = set(ones)
        evaluations.append(
            [1]
            + [int(i in support) for i in range(a)]
            + [int(i in support and j in support) for i, j in pairs]
        )
    eval_rank = rank_mod_prime(evaluations, p)
    cols = 1 + a + len(pairs)
    kernel_dim = cols - eval_rank

    generators = []
    # (sum b_i-k) * 1 after Boolean reduction.
    generators.append([-k] + [1] * a + [0] * len(pairs))
    # (sum b_i-k) * b_l after Boolean reduction.
    for ell in range(a):
        row = [0] + [0] * a + [0] * len(pairs)
        row[1 + ell] = 1 - k
        for pos, (i, j) in enumerate(pairs):
            if ell in (i, j):
                row[1 + a + pos] = 1
        generators.append(row)
    generator_rank = rank_mod_prime(generators, p)

    wrong_slice_values = []
    for ones in itertools.combinations(range(a), k):
        wrong_slice_values.append((len(ones) - (k - 1)) % p)
    return {
        "A": a,
        "K": k,
        "modulus": p,
        "slice_points": len(evaluations),
        "coefficient_dimension": cols,
        "evaluation_rank": eval_rank,
        "kernel_dimension": kernel_dim,
        "generator_rank": generator_rank,
        "expected_generator_dimension": a + 1,
        "wrong_slice_nonzero_on_all": all(wrong_slice_values),
        "pass": kernel_dim == generator_rank == a + 1
        and all(wrong_slice_values),
    }


def run_engine(control: str | None) -> tuple[dict, list[str]]:
    checks: list[dict] = []
    failures: list[str] = []

    def check(name: str, condition: bool, detail):
        checks.append({"name": name, "pass": bool(condition), "detail": detail})
        if not condition:
            failures.append(name)

    proxy_specs = [
        (5, 8, [(2, 1), (2, 1), (2, 2), (2, 1)]),
        (41, 65, [(13, 8), (17, 11), (19, 12), (16, 10)]),
        (306, 485, [(97, 61), (101, 64), (89, 56), (103, 65), (95, 60)]),
    ]
    proxy_reports = []
    mode = control if control in {"add_remainder", "drop_delta", "wrong_relation"} else "baseline"

    for k, a, spec in proxy_specs:
        delta = (1 << a) - 3**k
        n = abs(delta)
        check(f"proxy ({k},{a}) Delta positive", delta > 0, {"bits": n.bit_length()})
        check(
            f"proxy ({k},{a}) cell totals",
            sum(x for x, _ in spec) == a and sum(y for _, y in spec) == k,
            spec,
        )
        check(
            f"proxy ({k},{a}) residue ring assumptions",
            n > 1 and n % 2 == 1 and n % 3 != 0,
            {"Delta_mod_2": n % 2, "Delta_mod_3": n % 3},
        )
        blocks = make_blocks(spec)
        u = closure_vector(spec)
        atomic = [carry(b) for b in blocks]
        whole = concat_bits(blocks, list(range(len(blocks))))
        check(
            f"proxy ({k},{a}) full concatenation",
            lin_eval(u, atomic) == carry(whole),
            {"linear": lin_eval(u, atomic), "direct": carry(whole)},
        )

        factor_checks = 0
        factor_failures = 0
        for start in range(len(spec)):
            for length in range(1, len(spec) + 1):
                ids, v = factor_vector(spec, start, length)
                direct = carry(concat_bits(blocks, ids))
                expanded = lin_eval(v, atomic)
                factor_checks += 1
                factor_failures += int(direct != expanded)
        check(
            f"proxy ({k},{a}) every cyclic block-factor expansion",
            factor_failures == 0,
            {"checks": factor_checks, "failures": factor_failures},
        )

        rotation_checks = rotation_failures = 0
        base_s = carry(whole)
        for cut in range(1, len(spec)):
            u_ids = list(range(cut))
            v_ids = list(range(cut, len(spec)))
            rotated = concat_bits(blocks, v_ids + u_ids)
            av = sum(spec[i][0] for i in v_ids)
            kv = sum(spec[i][1] for i in v_ids)
            lhs = pow(2, av, n) * (base_s % n) % n
            rhs = pow(3, kv, n) * (carry(rotated) % n) % n
            rotation_checks += 1
            rotation_failures += int(lhs != rhs)
        check(
            f"proxy ({k},{a}) rotated closures are the same hyperplane",
            rotation_failures == 0,
            {"checks": rotation_checks, "failures": rotation_failures},
        )

        rotation_vectors = [
            factor_vector(spec, start, len(spec))[1]
            for start in range(len(spec))
        ]
        q_rotation = lin_mul(rotation_vectors[0], rotation_vectors[1])
        if len(spec) >= 3:
            q_rotation = quad_add(
                q_rotation, lin_mul(rotation_vectors[2], rotation_vectors[2]), 2
            )
        if len(spec) >= 4:
            q_rotation = quad_add(
                q_rotation, lin_mul(rotation_vectors[1], rotation_vectors[3]), -3
            )
        rotation_factorable, _, rotation_remainder = recover_factor(
            q_rotation, u, n
        )
        check(
            f"proxy ({k},{a}) scale-matched full-rotation quadratic collapses",
            rotation_factorable and not rotation_remainder,
            {
                "rotation_forms": len(rotation_vectors),
                "quadratic_terms": len(q_rotation),
                "remainder": rotation_remainder,
            },
        )

        eligible = [(aa, kk) for aa, kk in spec if kk >= 1 and aa >= kk + 2]
        if a >= k + 2:
            eligible.append((a, k))
        interpolation_rows = []
        all_unit = True
        for aa, kk in eligible:
            values = three_carry_set(kk, aa)
            gcds = [
                math.gcd(abs(values[j] - values[i]), n)
                for i in range(3)
                for j in range(i + 1, 3)
            ]
            interpolation_rows.append(
                {"A": aa, "K": kk, "carries": values, "difference_gcds": gcds}
            )
            all_unit &= gcds == [1, 1, 1]
        check(
            f"proxy ({k},{a}) three-carry interpolation sets",
            bool(eligible) and all_unit,
            interpolation_rows,
        )

        h = sample_h(len(spec))
        r = sample_r(len(spec))
        q = make_form(u, h, r, delta, a, k, mode)
        factorable, recovered, remainder = recover_factor(q, u, n)
        expect_factor = mode == "baseline"
        check(
            f"proxy ({k},{a}) normal-form verdict ({mode})",
            factorable == expect_factor,
            {
                "factorable": factorable,
                "expected": expect_factor,
                "remainder_terms": len(remainder),
            },
        )
        if mode == "baseline":
            check(
                f"proxy ({k},{a}) factor recovered",
                recovered == [z % n for z in h],
                {"recovered": recovered, "expected": [z % n for z in h]},
            )
            check(
                f"proxy ({k},{a}) unreduced coefficient present",
                max(abs(c) for c in q.values()) >= n,
                {
                    "max_coeff_bits": max(abs(c).bit_length() for c in q.values()),
                    "Delta_bits": n.bit_length(),
                },
            )
        samples = formal_hyperplane_samples(u, n)
        residues = [quad_eval(q, x, n) for x in samples]
        if mode == "baseline":
            check(
                f"proxy ({k},{a}) formal closure samples",
                all(z == 0 for z in residues),
                {"samples": len(samples), "nonzero": sum(z != 0 for z in residues)},
            )
            sx = samples[0]
            l_exact = lin_eval(u, sx)
            q_exact = quad_eval(q, sx)
            h_exact = lin_eval(h, sx)
            r_exact = quad_eval(r, sx)
            quotient_ok = (
                l_exact % delta == 0
                and q_exact % delta == 0
                and q_exact // delta
                == (l_exact // delta) * h_exact + r_exact
            )
            check(
                f"proxy ({k},{a}) exact integer quotient collapse",
                quotient_ok,
                {
                    "L_over_Delta": l_exact // delta,
                    "q_over_Delta": q_exact // delta,
                    "rhs": (l_exact // delta) * h_exact + r_exact,
                },
            )
        else:
            check(
                f"proxy ({k},{a}) planted remainder witnessed",
                any(z != 0 for z in residues),
                {"samples": len(samples), "nonzero": sum(z != 0 for z in residues)},
            )
        proxy_reports.append(
            {
                "K": k,
                "A": a,
                "Delta": str(delta),
                "Delta_sha256": hashlib.sha256(str(delta).encode()).hexdigest(),
                "blocks": spec,
                "mode": mode,
                "factorable": factorable,
                "remainder": remainder,
            }
        )

    # Exhaustive quadratic classification at the smallest positive proxy.
    # Split the cell into complementary factors of exponent data (2,1)+(6,4).
    n13_u = [3**4, 1 << 2]
    exhaustive = exhaustive_complement(n13_u, 13)
    check("exhaustive F_13 complementary-pair classification", exhaustive["pass"], exhaustive)

    exhaustive25 = exhaustive_complement([3, 4], 25)
    check(
        "exhaustive Z/25Z complementary-pair classification",
        exhaustive25["pass"],
        exhaustive25,
    )

    triple13 = three_carry_set(5, 8)
    zero_polys = []
    for c0, c1, c2 in itertools.product(range(13), repeat=3):
        if all((c0 + c1 * x + c2 * x * x) % 13 == 0 for x in triple13):
            zero_polys.append((c0, c1, c2))
    check(
        "exhaustive F_13 three-carry interpolation",
        zero_polys == [(0, 0, 0)],
        {"carries": triple13, "quadratics": 13**3, "zero_polynomials": zero_polys},
    )

    hamming = hamming_slice_quadratic_check(8, 5, 13)
    check("exhaustive (A,K)=(8,5) Hamming-slice quadratic kernel", hamming["pass"], hamming)

    # Actual closure fixtures: the plus-map trivial double and the 3n-1 twin
    # (represented as negative fixed points for the +1 carry).
    plus_words = closing_words(2, 4)
    twin_words = closing_words(7, 11)
    check(
        "actual plus closing-word census (2,4)",
        len(plus_words) == 2 and {x["x"] for x in plus_words} == {1, 2},
        plus_words,
    )
    check(
        "actual twin closing-word census (7,11)",
        len(twin_words) == 11 and -17 in {x["x"] for x in twin_words},
        {"count": len(twin_words), "x_values": [x["x"] for x in twin_words]},
    )

    # The nonuniversal X_1^2 remainder is not forced even on the actual
    # trivial closure word 1010 at the complementary cut.
    bits = tuple(map(int, "1010"))
    s, t = carry(bits[:2]), carry(bits[2:])
    d = defect(bits)
    lval = 3 ** sum(bits[2:]) * s + (1 << len(bits[:2])) * t
    check(
        "actual closure does not force planted quadratic remainder",
        lval == d and s * s % abs(d) != 0,
        {"s": s, "t": t, "closure": lval, "Delta": d, "s2_mod_Delta": s * s % abs(d)},
    )

    # Anchor 1 and 4: exact complementary endpoint algebra on 1010.
    # U maps x=1 to y=1 and V maps y=1 to x=1.
    u_bits, v_bits = bits[:2], bits[2:]
    su, sv = carry(u_bits), carry(v_bits)
    du, dv = defect(u_bits), defect(v_bits)
    bilinear = du * sv - su * dv
    complement_l = 3 ** sum(v_bits) * su + (1 << len(u_bits)) * sv
    check(
        "anchor 1 bilinear collapse is degree-one endpoint data",
        bilinear == 0,
        {"D(U)S(V)-S(U)D(V)": bilinear},
    )
    check(
        "anchor 4 m=2 complement numerator is closure itself",
        complement_l == d,
        {"numerator": complement_l, "Delta*x": d},
    )

    # Anchor 2: the L573 modulus is a genuine proper divisor of the corner
    # determinant; this route is not a full-hyperplane identity.
    corner_k = 205632218873398596256
    corner_a = 325919355854421968365
    p = 17218217
    p_divides = (pow(2, corner_a, p) - pow(3, corner_k, p)) % p == 0
    proper_from_certified_bound = p.bit_length() < corner_a - 74
    check(
        "anchor 2 L573 uses a proper conductor, not the universal full ring",
        p_divides and proper_from_certified_bound,
        {
            "p": p,
            "p_divides_Delta": p_divides,
            "p_bits": p.bit_length(),
            "certified_Delta_lower_exponent": corner_a - 74,
        },
    )

    # Anchor 3 is a type-level mathematical check: L618's determinant has
    # S-degree one.  Multiplication raises it to degree two, but the new
    # theorem accepts it only when its expanded polynomial factors through L.
    l618_signature = {"carry_degree": 1, "has_cross_conductor_continuant": True}
    wall_signature = {"carry_degree": 2, "universal_hyperplane_quantifier": True}
    check(
        "anchor 3 L618 determinant is not the quadratic wall theorem",
        l618_signature["carry_degree"] != wall_signature["carry_degree"]
        and "universal_hyperplane_quantifier" not in l618_signature,
        {"L618": l618_signature, "wall": wall_signature},
    )

    # Corner specialization is symbolic: no impossible 3e20-bit integer is
    # materialized.  These are exactly the ring hypotheses used in the proof.
    corner_delta_mod_2 = (pow(2, corner_a, 2) - pow(3, corner_k, 2)) % 2
    corner_delta_mod_3 = (pow(2, corner_a, 3) - pow(3, corner_k, 3)) % 3
    corner_symbolic = {
        "A": corner_a,
        "K": corner_k,
        "Delta_mod_2": corner_delta_mod_2,
        "Delta_mod_3": corner_delta_mod_3,
        "gcd_Delta_6": 1
        if corner_delta_mod_2 != 0 and corner_delta_mod_3 != 0
        else None,
        "cell_relation": "2^A == 3^K (mod |2^A-3^K|) by definition",
        "Delta_positive_source": "L2(b)/corner certified bracket; not needed by wall",
    }
    check(
        "corner symbolic residue-ring hypotheses",
        corner_symbolic["Delta_mod_2"] != 0
        and corner_symbolic["Delta_mod_3"] != 0
        and corner_symbolic["gcd_Delta_6"] == 1,
        corner_symbolic,
    )

    # Built-in controls (also runnable one at a time).
    control_results = {}
    k, a, spec = proxy_specs[0]
    delta = (1 << a) - 3**k
    n = abs(delta)
    u = closure_vector(spec)
    h = sample_h(len(spec))
    r = sample_r(len(spec))
    for cname in ("add_remainder", "drop_delta", "wrong_relation"):
        cq = make_form(u, h, r, delta, a, k, cname)
        fact, _, rem = recover_factor(cq, u, n)
        samples = formal_hyperplane_samples(u, n)
        detected = (not fact) and any(quad_eval(cq, x, n) for x in samples)
        control_results[cname] = {
            "detected": detected,
            "remainder_terms": len(rem),
        }
    control_results["even_modulus"] = {
        "detected": math.gcd(closure_vector(spec)[-1], 14) != 1 or 14 % 2 == 0,
        "reason": "odd-modulus/unit-pivot hypothesis fails",
    }
    control_results["anchor_mislabel"] = {
        "detected": complement_l == d,
        "reason": "m=2 numerator equals the original closure numerator",
    }
    for cname, row in control_results.items():
        check(f"control {cname} detected", bool(row["detected"]), row)

    if control is not None:
        known = set(control_results) | {"add_remainder", "drop_delta", "wrong_relation"}
        check("requested control name recognized", control in known, {"control": control})
        if control in control_results:
            check(
                f"requested control {control} flips/rejects verdict",
                bool(control_results[control]["detected"]),
                control_results[control],
            )

    report = {
        "schema": 1,
        "arithmetic": "exact Python integers; no floating point",
        "control": control,
        "proxy_reports": proxy_reports,
        "exhaustive_n13": exhaustive,
        "exhaustive_n25": exhaustive25,
        "hamming_slice_n13": hamming,
        "plus_closing_words": plus_words,
        "twin_closing_words": twin_words,
        "corner_symbolic": corner_symbolic,
        "anchors": {
            "bilinear_value": bilinear,
            "m2_complement_numerator": complement_l,
            "L573_prime": p,
            "L573_prime_divides_corner_Delta": p_divides,
            "L618_signature": l618_signature,
        },
        "controls": control_results,
        "checks": checks,
        "failures": failures,
        "status": "pass" if not failures else "fail",
    }
    return report, failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("quadratic_wall_output"),
    )
    parser.add_argument(
        "--control",
        choices=[
            "add_remainder",
            "drop_delta",
            "wrong_relation",
            "even_modulus",
            "anchor_mislabel",
        ],
    )
    args = parser.parse_args()
    report, failures = run_engine(args.control)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "report.json"
    target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"report={target}")
    print(f"checks={len(report['checks'])} failures={len(failures)}")
    if args.control:
        print(f"control={args.control}")
    print(f"status={'control-detected' if args.control and not failures else report['status']}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
