#!/usr/bin/env python3
"""Independent exact SM/J/height checks.

Recurrence orders come from linear-system consistency, not Berlekamp–Massey.
Saturated kernels come from a certified HNF transformation of M.transpose(),
not the supplied column-reduction implementation. LLL only proposes vectors.
Inputs: the two JSON files in assets/. Run with python -I check_linear.py.
Requires the declared python-flint runtime. Expected time: under a minute.
"""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
import random
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() != Path.cwd()]
import flint

flint.ctx.threads = 1

EF_PATTERN = [1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, -1, 1, -1,
              -1, -1, 1, 1, -1, -1, -1, 1, -1, 1, -1, -1, 1, -1]
EF_W = [2438387, 3311675, -1048741, -1467509, 3680951, 2375357, -5177143,
        1830055, 5736101, -1212529, -1759603, 4020847, 2830619, -3756727,
        1562861, 5059357, -2215435, -2560063, 4584785, -1190777, -7168813,
        -1395709, 3635243, -4394483, -3084013, 5455793, 420395, -6075287]


def require(ok, name):
    if not ok:
        raise ArithmeticError(name)


def rank(rows, p=None):
    if not rows or not rows[0]:
        return 0
    if p is None:
        return flint.fmpz_mat(rows).rank()
    return flint.nmod_mat(rows, p).rank()


def recurrence_exists(seq, order, p=None):
    if order == 0:
        return all(x == 0 if p is None else x % p == 0 for x in seq)
    if order >= len(seq):
        return True
    equations = [[seq[j - i] for i in range(1, order + 1)]
                 for j in range(order, len(seq))]
    augmented = [row + [-seq[j]] for j, row in enumerate(equations, order)]
    return rank(equations, p) == rank(augmented, p)


def complexity(seq, p=None, lower=0):
    lo, hi = lower, len(seq)
    while lo < hi:
        middle = (lo + hi) // 2
        if recurrence_exists(seq, middle, p):
            hi = middle
        else:
            lo = middle + 1
    require(recurrence_exists(seq, lo, p), "recurrence feasibility")
    require(lo == 0 or not recurrence_exists(seq, lo - 1, p), "recurrence minimality")
    return lo


def profile(seq, p):
    out = []
    for size in range(1, len(seq) + 1):
        out.append(complexity(seq[:size], p, out[-1] if out else 0))
    return out


def matrix(a, r):
    # Reverse consecutive coefficient windows, independently of polynomial loops.
    return [list(reversed(a[j - 2 * r:j + 1])) for j in range(2 * r + 1, 3 * r + 1)]


def kernel(a, r):
    rows = matrix(a, r)
    m = flint.fmpz_mat(rows)
    h, transform = m.transpose().hnf(transform=True)
    dim_image = m.rank()
    require(h == transform * m.transpose(), "HNF product")
    require(abs(transform.det()) == 1, "HNF unimodularity")
    h_rows = h.tolist()
    require(all(any(row) for row in h_rows[:dim_image])
            and all(not any(row) for row in h_rows[dim_image:]), "HNF zero-row split")
    k = flint.fmpz_mat(transform.tolist()[dim_image:])
    require((k * m.transpose()).is_zero(), "HNF kernel membership")
    require(k.rank() == 2 * r + 1 - dim_image, "HNF kernel dimension")
    return rows, k


def certify_short(m, k, proposal):
    require(proposal.nrows() == k.nrows() and proposal.rank() == k.nrows(),
            "short kernel dimension")
    require((proposal * flint.fmpz_mat(m).transpose()).is_zero(), "short membership")
    require((proposal * proposal.transpose()).det() == (k * k.transpose()).det(),
            "short saturation determinant")
    return max(abs(int(x)) for row in proposal.tolist() for x in row)


def short_basis(m, k, bound=None):
    proposed = k.lll()
    height = certify_short(m, k, proposed)
    if bound is not None and height > bound:
        # Bounded deterministic proposal search. Every proposal is certified.
        for variant in range(12):
            rows = k.tolist()
            if variant == 0:
                rows.reverse()
            else:
                random.Random(8000 + variant).shuffle(rows)
            candidate = flint.fmpz_mat(rows).lll(delta=0.99, eta=0.501)
            candidate_height = certify_short(m, k, candidate)
            if candidate_height < height:
                proposed, height = candidate, candidate_height
            if height <= bound:
                break
        require(height <= bound, "bounded search did not reproduce the claimed upper bound")
    return proposed, height


def sources(length=120):
    def base_sign(j):
        t = math.isqrt(8 * j + 17)
        return 1 if t * t == 8 * j + 17 else -1

    def theta_floor(k):
        return (3 * k - math.isqrt(5 * k * k) - 1) // 2

    folding = [1]
    while len(folding) < length:
        folding = folding + [1] + [-x for x in reversed(folding)]
    rng = random.Random(0x5350)
    out = dict(
        pb4=[base_sign(j) for j in range(length + 1)],
        thue_morse=[1 - 2 * (j.bit_count() % 2) for j in range(length + 1)],
        pseudorandom=[rng.choice((-1, 1)) for _ in range(length + 1)],
        fibonacci=[1 - 2 * (theta_floor(j + 2) - theta_floor(j + 1))
                   for j in range(length + 1)],
        paperfolding=[1] + folding[:length],
    )
    ef = [1] + [EF_PATTERN[(j - 1) % 28] for j in range(1, 85)]
    ef[-1] *= -1
    out["ef28_tm_tail"] = ef + [1 - 2 * ((j - 85).bit_count() % 2)
                                    for j in range(85, length + 1)]
    return out


def hom_value(coefficients, degree):
    out = 0
    for j in range(degree, -1, -1):
        out = out * 128 + (coefficients[j] if j < len(coefficients) else 0) * 243 ** (degree - j)
    return out


def value2(a, bits):
    modulus = 1 << bits
    alpha = 128 * pow(243, -1, modulus) % modulus
    out = 0
    for coefficient in reversed(a[:(bits + 6) // 7]):
        out = (coefficient + alpha * out) % modulus
    return out


def product_prefix(q, a, degree):
    product = flint.fmpz_poly(q) * flint.fmpz_poly(a[:degree + 1])
    return [int(product[j]) for j in range(degree + 1)]


def validate_saved(row, a):
    r, p, q = row["r"], row["prime"], row["witness"]
    if p not in (5, 23) or len(q) != 2 * r + 1 or any(type(x) is not int for x in q):
        return False
    product = flint.fmpz_poly(q) * flint.fmpz_poly(a)
    return (all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1))
            and sum(q) % p != 0 and row["witness_height"] == max(map(abs, q)))


def main():
    table = json.loads((HERE / "assets/jump_height_table.json").read_text())
    declared = json.loads((HERE / "assets/defect_inputs.json").read_text())["cases"]
    a_by_name = sources()
    require(table["r_max"] == 40 and table["prefixes"] == a_by_name, "exact source inputs")
    expected_keys = []
    all_profiles = {}
    implications = 0
    for name, a in a_by_name.items():
        g = [a[j + 1] - a[j] for j in range(1, 120)]
        for p in (5, 23):
            prof = profile(g, p)
            all_profiles[(name, p)] = prof
            levels = sorted({(N + 2) // 2 for N in range(1, len(prof))
                             if prof[N] > prof[N - 1] and (N + 2) // 2 <= 40})
            expected_keys.extend((name, p, r) for r in levels)
            for r in range(1, 41):
                if name != "ef28_tm_tail":
                    implications += 1
                if all(prof[3 * r - 2 - t] >= r - t for t in range(r)):
                    m = matrix(a, r)
                    require(rank(m, p) == r and rank(m + [[1] * (2 * r + 1)], p) == r + 1,
                            "J1 implication")
    keys = [(row["source"], row["prime"], row["r"]) for row in table["rows"]]
    require(keys == expected_keys and len(keys) == len(set(keys)), "row coverage and uniqueness")
    require(sum(name != "ef28_tm_tail" for name, _, _ in keys) == 268
            and len(keys) == 311 and implications == 400, "level scope")
    cache = {}
    max_heights = {}
    for row in table["rows"]:
        name, p, r = row["source"], row["prime"], row["r"]
        a = a_by_name[name]
        require(validate_saved(row, a), "saved modular witness")
        require(row["witness_height"] <= (6 if name != "ef28_tm_tail" else 2 ** (5 * r)),
                "saved witness bound")
        if (name, r) not in cache:
            m, k = kernel(a, r)
            b, height = short_basis(m, k, row["spanning_height"])
            cache[(name, r)] = m, k, b, height
        m, k, b, height = cache[(name, r)]
        require(k.nrows() == r + 1 and rank(m, p) == r
                and rank(m + [[1] * (2 * r + 1)], p) == r + 1, "full and untrapped")
        require(height <= row["spanning_height"] <= (8 if name != "ef28_tm_tail" else 2 ** (5 * r)),
                "spanning table bound")
        max_heights[name] = max(max_heights.get(name, 0), height)
    mutation = dict(table["rows"][0])
    mutation["witness"] = mutation["witness"][:]
    mutation["witness"][0] += 1
    require(not validate_saved(mutation, a_by_name[mutation["source"]]), "bad witness accepted")
    first_m, first_k, first_b, _ = next(iter(cache.values()))
    corrupted = first_b.tolist()
    corrupted[0][0] += 1
    try:
        certify_short(first_m, first_k, flint.fmpz_mat(corrupted))
    except ArithmeticError:
        pass
    else:
        raise ArithmeticError("corrupted short basis accepted")
    require(keys[1:] != expected_keys and keys + keys[:1] != expected_keys, "coverage controls")
    require(complexity([0] * 7 + [1], 5) == 8
            and not recurrence_exists([0] * 7 + [1], 7, 5), "late pulse control")

    # Exhaustive small windows: a second enumeration order, row-space trap test,
    # certified HNF lattice, and direct recurrence feasibility.
    trapped_counts = {}
    for r in range(1, 5):
        trapped = 0
        for mask in range(1 << (3 * r)):
            a = [1] + [1 - 2 * ((mask >> j) & 1) for j in range(3 * r)]
            m, k = kernel(a, r)
            rational_trap = rank(m + [[1] * (2 * r + 1)]) == rank(m)
            gsum = math.gcd(*(sum(row) for row in k.tolist()))
            require(rational_trap == (gsum == 0), "trap/kernel duality")
            require(gsum == 0 or gsum % 115 != 0, "extra composite trap")
            if rational_trap:
                trapped += 1
                g = [a[j] - a[j - 1] for j in range(2, 3 * r + 1)]
                require(any(recurrence_exists(g[:3 * r - 1 - t], r - 1 - t)
                            for t in range(r)), "J1 leading-zero truncation")
        trapped_counts[r] = trapped
    require(trapped_counts == {1: 2, 2: 6, 3: 22, 4: 66}, "trapped census")

    # Universal modular relation on independent saturated kernel bases.
    order_checks = witnesses = bad_modulus = 0
    for name in list(a_by_name)[:5]:
        a = a_by_name[name]
        f2 = value2(a, 575)
        for r in range(1, 25):
            m, k = kernel(a, r)
            for q in k.tolist():
                pq = product_prefix(q, a, 2 * r)
                nq, np = hom_value(q, 2 * r), hom_value(pq, 2 * r)
                require((nq - 128 ** (2 * r) * sum(q)) % 115 == 0 and sum(q) % 2 == 0,
                        "SM2 and parity")
                modulus = 1 << (7 * (3 * r + 1))
                require((nq * f2 - np) % modulus == 0, "SM1 tail order")
                changed = q[:]
                changed[0] += 1
                pp = product_prefix(changed, a, 2 * r)
                require((hom_value(changed, 2 * r) * f2 - hom_value(pp, 2 * r)) % modulus != 0,
                        "corrupted order control")
                bad_modulus += int((nq - pow(128, 2 * r, 113) * sum(q)) % 113 != 0)
                order_checks += 1
                if sum(q) % 115:
                    # A(z) is constant modulo 115. This checks the residue
                    # obstruction for every integer z, not only z<4000.
                    require((-27 * 154 * nq - 230 * np) % 115 != 0, "forced relation residue")
                    witnesses += 1
    require(order_checks == 1620 and bad_modulus > 0 and witnesses > 0, "SM finite scope")
    for z in range(4, 100001, 4):
        A = -27 * (115 * z + 154)
        require(A % 4 == 2 and math.gcd(A // 2, 115) == 1
                and Fraction(A, 230) == -Fraction(27, 2) * (z + Fraction(154, 115)), "SM0")

    # Cofactor construction of the CM vectors, rather than RREF-derived values.
    cm_count = 0
    se_rows = []
    for name in list(a_by_name)[:5]:
        a = a_by_name[name]
        for r in (4, 8, 16, 24):
            m = matrix(a, r)
            reduced, rr = flint.fmpq_mat(m).rref()
            require(rr == r, "CM full rank")
            pivots = [next(j for j in range(2 * r + 1) if reduced[i, j]) for i in range(r)]
            square = [[row[j] for j in pivots] for row in m]
            determinant = int(flint.fmpz_mat(square).det())
            divisor = 1 << (r - 1)
            require(determinant % divisor == 0 and determinant != 0, "minor divisor")
            basis = []
            for free in range(2 * r + 1):
                if free in pivots:
                    continue
                q = [0] * (2 * r + 1)
                q[free] = determinant // divisor
                for i, column in enumerate(pivots):
                    replaced = [row[:] for row in square]
                    for j in range(r):
                        replaced[j][i] = m[j][free]
                    value = int(flint.fmpz_mat(replaced).det())
                    require(value % divisor == 0, "cofactor divisor")
                    q[column] = -value // divisor
                basis.append(q)
            height = max(abs(x) for q in basis for x in q)
            require(rank(basis) == r + 1
                    and all(sum(x * y for x, y in zip(row, q)) == 0 for row in m for q in basis)
                    and height ** 2 * 4 ** (r - 1) <= r ** r, "CM certificate")
            changed = basis[0][:]
            changed[0] += 1
            require(any(sum(x * y for x, y in zip(row, changed)) != 0 for row in m),
                    "CM corrupted cofactor control")
            _, k = kernel(a, r)
            reduced_basis, short_height = short_basis(m, k, 5)
            require(any(sum(q) % 115 for q in reduced_basis.tolist()), "SE selection")
            rhs = Fraction(2 ** (21 * r + 8),
                           (2 * r + 1) * (2 * r + 2) * short_height * 243 ** (2 * r))
            z_bound = math.ceil((rhs - 4388) / 3105)
            require(r < 16 or z_bound > 10 ** 6, "SE finite bound")
            se_rows.append((name, r, short_height, z_bound))
            cm_count += 1
    sh_rows = []
    for r, exponent in ((32, 100), (64, 182), (1800, 1310)):
        power, divisor = r ** r, 1 << (r - 1)
        lo, hi = 0, 1 << ((power.bit_length() + 1) // 2)
        while lo < hi:
            mid = (lo + hi) // 2
            if (mid * divisor) ** 2 >= power:
                hi = mid
            else:
                lo = mid + 1
        height = lo
        require(((height - 1) * divisor) ** 2 < power <= (height * divisor) ** 2,
                "SH ceiling")
        denominator = (2 * r + 1) * (2 * r + 2) * height * 243 ** (2 * r)
        require((3105 * 2 ** exponent + 4388) * denominator < 2 ** (21 * r + 8), "SH exact comparison")
        require(not (3105 * 2 ** (21 * r + 8) + 4388) * denominator < 2 ** (21 * r + 8),
                "SH overstated bound control")
        sh_rows.append((r, exponent))

    defect_rows = []
    cases = declared + [dict(r=28, kind="end", pattern=EF_PATTERN, claimed_g0=13306782)]
    for case in cases:
        r, pattern = case["r"], case["pattern"]
        if "seed" in case:
            rng = random.Random(case["seed"])
            require(pattern == [rng.choice((-1, 1)) for _ in range(r)], "defect input provenance")
        a = [1] + [pattern[(j - 1) % r] for j in range(1, 3 * r + 1)]
        a[3 * r if case["kind"] == "end" else 3 * r // 2] *= -1
        m, k = kernel(a, r)
        require(k.nrows() == r + 1 and any(sum(q) % 115 for q in k.tolist()), "defect full/untrapped")
        target = case["claimed_g0"] if case["kind"] == "end" else 1
        b, height = short_basis(m, k, target)
        require(height == target, "defect spanning height")
        if case["kind"] == "end":
            circulant = [[pattern[(i - j) % r] for j in range(r)] for i in range(r)]
            c = flint.fmpq_mat(circulant)
            delta = -2 * pattern[-1]
            rhs = flint.fmpq_mat([[0] for _ in range(r - 1)] + [[-delta]])
            inverse_column = c.inv() * rhs
            require(c * inverse_column == rhs, "inverse column")
            denominator = math.lcm(*(int(inverse_column[i, 0].denominator) for i in range(r)))
            require(denominator == target == math.gcd(*(q[0] for q in k.tolist())), "q0 lower bound")
            det = int(flint.fmpz_mat(circulant).det())
            require(det % (1 << (r - 1)) == 0
                    and abs(det) // (1 << (r - 1)) % target == 0, "determinant divisibility")
            for q in k.tolist():
                folded = [sum(q[j] for j in range(s, 2 * r + 1, r)) for s in range(r)]
                require(all(sum(x * y for x, y in zip(row, folded))
                            == -delta * q[0] * int(i == r - 1)
                            for i, row in enumerate(circulant)), "folded kernel")
            shifts = [[int(j == i) - int(j == i + r) for j in range(2 * r + 1)]
                      for i in range(1, r + 1)]
            require(rank(shifts) == r and all(sum(x * y for x, y in zip(row, q)) == 0
                                             for row in m for q in shifts), "height-one subkernel")
            if r == 28:
                require(det % 5 == 3 and sum(pattern) == -6
                        and rank(m, 5) == 28 and rank(m + [[1] * 57], 5) == 29, "EF28 prime interface")
                actual_w = [int(inverse_column[i, 0] * denominator) for i in range(r)]
                require(actual_w == EF_W and math.gcd(denominator, *actual_w) == 1, "EF28 primitive witness")
                require(57 * 58 * 115 == 380190 < target, "exact-SP obstruction")
                bad = actual_w[:]
                bad[0] += 1
                require(any(sum(x * y for x, y in zip(row, bad))
                            != -2 * target * int(i == 27) for i, row in enumerate(circulant)),
                        "EF28 mutation control")
        defect_rows.append((r, case.get("seed"), case["kind"], height))

    # Periodic arithmetic controls, including low-rank kernels.
    for r in range(1, 25):
        plus, alternating = [1] * (3 * r + 1), [(-1) ** j for j in range(3 * r + 1)]
        _, kp = kernel(plus, r)
        _, ka = kernel(alternating, r)
        require(all(sum(q) == 0 for q in kp.tolist()), "all-plus trap")
        require(any(sum(q) % 115 for q in ka.tolist()), "alternating selection")
        for q in kp.tolist():
            require(243 * hom_value(q, 2 * r)
                    == 115 * hom_value(product_prefix(q, plus, 2 * r), 2 * r), "periodic identity")
    # Independent witness-shape observations. These concern this proposal basis.
    shapes = []
    for r in (20, 30, 36, 40):
        m, k = kernel(a_by_name["pseudorandom"], r)
        b, _ = short_basis(m, k)
        choices = [q for q in b.tolist() if sum(q) % 115]
        smallest = int(min(max(map(abs, q)) for q in choices))
        supports = [sum(x != 0 for x in q) for q in choices if max(map(abs, q)) == smallest]
        tm = a_by_name["thue_morse"]
        sparse_shifts = [ell for ell in range(1, 2 * r + 1)
                         if all(tm[j] + tm[j - ell] == 0 for j in range(2 * r + 1, 3 * r + 1))]
        # Support statistics depend on the reduced basis. In particular this
        # independent r=20 basis has minimum support 14, whereas the author's
        # specified basis has minimum support at least 16. Do not universalize
        # that basis-specific observation.
        require(smallest <= 2 and min(supports) > 2 and sparse_shifts, "shape controls")
        shapes.append((r, smallest, min(supports), max(supports), sparse_shifts[0]))
    require(("ef28_tm_tail", 5, 28) not in keys, "EF28 is not this completion's jump")
    require([cache[("ef28_tm_tail", r)][3] for r in range(23, 28)]
            == [25, 57, 249, 2435, 3584407], "EF28-tail displayed upper bounds")
    print(json.dumps(dict(linear="pass", table_rows=len(keys), independent_kernel_inputs=len(cache),
                          reference_J1_levels=implications, max_heights=max_heights,
                          trapped_counts=trapped_counts, independent_SM_vectors=order_checks,
                          independent_SM_witnesses=witnesses, CM_certificates=cm_count,
                          SE_bounds=se_rows, SH_excluded_exponents=sh_rows, defects=defect_rows,
                          own_basis_shapes=shapes,
                          controls=["bad witness", "omitted/duplicate row", "late pulse",
                                    "corrupted short basis", "modulus 113", "corrupted order",
                                    "CM cofactor", "SH overstated bound", "EF28 coordinate"]), indent=2))


if __name__ == "__main__":
    main()
