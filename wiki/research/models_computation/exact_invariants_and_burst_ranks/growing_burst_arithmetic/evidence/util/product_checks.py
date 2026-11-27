"""Exact product, grouping, conductor and completion checks; no convergence claim."""
from fractions import Fraction
from functools import reduce
from math import gcd, log2
from pathlib import Path
import json
import random

from .bursts import bursts, window, v2, v3, strip3, lg


def run():
    rng = random.Random(8170)
    counts = dict(adjacent=0, partitions=0, carry=0, conditional_e=0, full_group=0)


    def check(ok, message):
        if not ok:
            raise RuntimeError(message)


    def full_short_chain(r):
        """Reconstruct the whole L5198 conductor, then choose a primitive lift."""
        B = 3**7 * (3**8 * 699598486275416597 + 11185 * 2**53) + 8479 * 2**67
        M = 3**54
        v0 = (9 * (5 * 2**78 + B) - 2**83) * pow(2, -85, M) % M
        if v0 % 2 == 0:
            v0 += M
        modulus = 9 * M
        residue = (9 * v0 + 1) * pow(2, -(3 * r + 1), modulus) % modulus
        t = residue + modulus * ((7 - residue) * pow(modulus, -1, 8) % 8)
        C = 9**(r - 1) - 8**(r - 1)
        lift = 0
        while gcd(18 * 8**(r - 1) * t - 1, C) != 1:
            t += 8 * modulus
            lift += 1
            check(lift < 64, "bounded primitive fixture search")
        v, rem = divmod(2**(3 * r + 1) * t - 1, 9)
        check(rem == 0 and (v - v0) % (2 * M) == 0, "full ternary conductor")
        u, rem = divmod(1 + 4 * v, 9)
        check(rem == 0, "u conductor")
        source, rem = divmod(2**78 * (32 * u - 5) - B, 3**51)
        check(rem == 0 and source > 0 and source % 2 == 1, "original conductor")
        companion, rem = divmod(3 * source + 11, 4)
        check(rem == 0, "unchanged companion")
        def rank(x):
            odd = x >> v2(x)
            s = v3(odd + 1)
            return (odd + 1) // 3**s * 2**s
        x, y = source, companion
        for _ in range(86):
            x = (3 * x + 1) // 2 if x & 1 else x // 2
            check(rank(x) >= source + 1, "original-rank guard")
        for _ in range(78):
            y = (3 * y + 1) // 2 if y & 1 else y // 2
        check(y == 24 * u + 1, "companion clock")
        check(x == 9 * 8**r * t - 5, "original boundary clock")
        bs, end = bursts(x, r)
        check(all(k == 2 and e == (1 if j < r - 1 else 2)
                  for j, (_, k, _, e) in enumerate(bs)), "complete short chain")
        check(gcd(3**(2 * (r - 1)) * bs[0][2], C) == 1, "primitive full group")
        return x, dict(r=r, source_bits=source.bit_length(), primitive_lift=lift,
                       boundary_bits=x.bit_length(), full_conductor=True)


    def product(W, groups):
        X, U, A, B, D = [W[k] for k in ("X", "U", "A", "B", "D")]
        coordinates = [X] + [sum(U[j] for j in group) for group in groups]
        g = reduce(gcd, coordinates)
        p = Fraction(strip3(W["v"][0]), 2**D)
        for group, value in zip(groups, coordinates[1:]):
            first, last = min(group), max(group)
            C = value // (2**A[first] * 3**B[last])
            check(value == 2**A[first] * 3**B[last] * C, "group factor")
            check(C % 2 == 1, "group parity")
            p *= strip3(C)
        # A common factor supported on {2,3} cancels from the form product.
        gfree = strip3(g >> v2(g))
        return p / gfree**len(coordinates), g, coordinates


    sources = [1, 27, 63, 703, 1126015, 2**101 - 1, 2**501 - 1]
    sources += [rng.getrandbits(b) | 1 | (1 << (b - 1))
                for b in (12, 40, 160, 600) for _ in range(15)]
    for source in sources:
        bs, end = bursts(source, 35)
        W = window(bs)
        for j in range(len(bs) - 2):
            e0, e1, k1 = bs[j][3], bs[j + 1][3], bs[j + 1][1]
            left = (2**e0 - 1) * 3**k1 * W["U"][j + 1]
            right = (2**e1 - 1) * 2**(e0 + k1) * W["U"][j]
            check(left == right, "adjacent offset relation")
            counts["adjacent"] += 1
        for n, k, v, e in bs:
            check((e == 1) == ((3**(k % 2) * v) % 4 == 3), "conditional e")
            check(2**e - 1 < 3**k * v, "one-bit burst carry")
            counts["conditional_e"] += 1
            counts["carry"] += 1
        # Once the odd count passes the original {2,3}-reduced height, the
        # primitive full-group product has a fixed positive lower bound.
        w0 = strip3(W["v"][0])
        if 2**(sum(W["k"]) - W["k"][0]) >= w0:
            p, common, coords = product(W, [list(range(len(bs)-1))])
            C = coords[1]
            last = W["v"][-1]
            check(v3(C) == v3(last), "full-group ternary content")
            wlast = strip3(last)
            gfree = strip3(common)
            check(gfree == gcd(w0, wlast), "full-group primitive endpoint content")
            ratio = Fraction(C, sum(coords))
            check(p == ratio * (w0 // gfree) * (wlast // gfree),
                  "full-group endpoint factorization")
            lower = Fraction(2**W["e"][0] - 1,
                             3**W["k"][0] * W["v"][0] + 2**W["e"][0] - 1)
            check(p >= ratio >= lower, "full-group sourcewise lower bound")
            counts["full_group"] += 1

    # Noncontiguous positive groupings of actual e=1 windows.
    partition_cases = [(1, 50), (27, 5)]
    partition_cases += [(9 * 8**h * 7 - 5, h - 1) for h in (4, 8, 25, 80)]
    full_chain_checks = []
    for h in (4, 8, 32, 64, 128):
        boundary, row = full_short_chain(h)
        partition_cases.append((boundary, h))
        full_chain_checks.append(row)
    for source, r in partition_cases:
        bs, _ = bursts(source, r)
        W = window(bs)
        check(all(e == 1 for e in W["e"][:-1]), "e=1 fixture")
        G = max(W["A"][j + 1] - W["A"][j] for j in range(r - 1))
        for _ in range(100):
            m = rng.randint(1, r - 1)
            bins = [[] for _ in range(m)]
            indices = list(range(r - 1))
            rng.shuffle(indices)
            for j, ix in enumerate(indices):
                bins[j if j < m else rng.randrange(m)].append(ix)
            p, common, coords = product(W, bins)
            check(common % 2 == 1 and common % 3 != 0, "primitive gcd support")
            check(W["v"][0] % common == 0, "primitive gcd divides original v")
            lower = Fraction(strip3(W["v"][0]), 2**(m * G) * common**(m + 1))
            check(p >= lower, "arbitrary positive partition bound")
            covered_k = sum(sum(W["k"][min(group) + 1:max(group) + 1])
                            for group in bins)
            K = max(W["k"])
            check(covered_k >= sum(W["k"][1:-1]) - (m - 1) * K,
                  "arbitrary partition ternary span cover")
            growth_lower = Fraction(strip3(W["v"][0]) * 3**covered_k,
                                    2**W["D"] * common**(m + 1))
            check(p >= growth_lower, "arbitrary partition growth bound")
            counts["partitions"] += 1


    def native_path(q, c, source, steps):
        x = source
        states, parity = [], []
        for _ in range(steps):
            states.append(x)
            odd = x & 1
            parity.append(odd)
            x = (q * x + c) // 2 if odd else x // 2
        return states, parity, x


    def tail_gaps(q, c, parity):
        # lambda_t,T = theta_t/theta_T * x_T - x_t.
        # mu = lambda - beta + beta * theta_t/theta_T is the positive even carry.
        beta = Fraction(c, q - 2)
        lam, p, mu = Fraction(0), Fraction(1), Fraction(0)
        out = []
        for odd in reversed(parity):
            if odd:
                lam = (2 * lam + c) / q
                p = 2 * p / q
                mu = 2 * mu / q
            else:
                lam *= 2
                p *= 2
                mu = 2 * mu + beta
            check(lam == beta * (1 - p) + mu, "shifted completion identity")
            out.append(lam)
        return list(reversed(out))


    completion_tests = []
    for q, c, source, steps in [(3, 1, 9 * 8**200 * 7 - 5, 597),
                                 (5, 1, 7, 3000), (3, -1, 5, 30),
                                 (3, -1, 17, 110), (5, 1, 13, 70),
                                 (5, 1, 17, 70)]:
        xs, parities, end = native_path(q, c, source, steps)
        gaps = tail_gaps(q, c, parities)
        if (q, c, source) in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
            check(end == source, "native control cycle closure")
        if q == 3 and c == 1:
            check([x.numerator // x.denominator for x in gaps[:3]] == [4, 6, 9],
                  "floor-shadow parity counterexample")
        bulk = gaps[:steps // 2]
        completion_tests.append(dict(q=q, c=c, source_bits=source.bit_length(),
            steps=steps, end_bits=end.bit_length(),
            bulk_below_one=sum(0 < x < 1 for x in bulk), bulk_size=len(bulk),
            bulk_min_normalized_gap=float(min(x / 2**v2(n) for x,n in zip(bulk,xs))),
            lambda0=float(gaps[0])))


    def report_product(name, source, sizes):
        bs, _ = bursts(source, max(sizes))
        rows = []
        for r in sizes:
            W = window(bs[:r])
            p, g, coords = product(W, [[j] for j in range(r - 1)])
            budget = lg(p.denominator) - lg(p.numerator)
            # Replace the coordinate forms at 3 by all nested prefix sums.
            # This is a different system of forms, not automatically Theorem 1.1.
            extra = sum(v3(W["v"][j + 1]) - v3(2**W["e"][j] - 1)
                        for j in range(r - 1))
            nested_product = p * Fraction(3)**(-extra)
            rows.append(dict(r=r, A=sum(W["k"]), E=sum(W["e"]),
                minus_log_product=budget, dimension_charge=r * log2(r),
                two_prime_prefix_gain=extra * log2(3),
                two_prime_prefix_budget=budget + extra * log2(3),
                reaches_balanced_threshold=(p.numerator * r**r <= p.denominator),
                nested_reaches_threshold=(nested_product.numerator * r**r <= nested_product.denominator)))
        return dict(name=name, source_bits=source.bit_length(), rows=rows)


    products = [report_product("27", 27, [2, 5, 10, 20, 80, 200]),
                report_product("Mersenne", 2**501 - 1, [2, 10, 80, 300]),
                report_product("short_chain", 9 * 8**80 * 7 - 5, [2, 10, 80, 300])]
    jpath = Path(__file__).resolve().parents[1] / "assets" / "original_source.json"
    j = json.loads(jpath.read_text())
    source = int(j["source"])
    boundary = source
    for _ in range(86):
        boundary = (3 * boundary + 1) // 2 if boundary & 1 else boundary // 2
    products.append(report_product("J4096 boundary", boundary, [2, 40, 200, 800, 1668]))

    # A fresh ternary reserve can be arbitrarily large, but this family pays
    # for it in its original height: k0=1, e0=2, k1=1, v1=3^h.
    reserve_rows = []
    for h in (2, 10, 100, 1000):
        source = 16 * 3**(h - 1) - 3
        bs, _ = bursts(source, 2)
        check(bs[0][1] == 1 and bs[0][3] == 2 and bs[1][1] == 1
              and bs[1][2] == 3**h, "fresh ternary reserve fixture")
        W = window(bs)
        p, common, coords = product(W, [[0]])
        fresh = p / 3**(h - 1)
        check(fresh == 1 - Fraction(1, 8 * 3**(h - 1)), "two-prime product telescope")
        check(fresh > Fraction(1, 4), "reserve does not pay dimension two")
        reserve_rows.append(dict(h=h, source_bits=source.bit_length(),
                                 original_product_log2=lg(p.numerator)-lg(p.denominator)))

    # Directly check the second form system on modest dimensions.
    for source in sources[:20]:
        bs, _ = bursts(source, 7)
        W = window(bs)
        p, common, coords = product(W, [[j] for j in range(6)])
        z = [x // common for x in coords]
        partial = [sum(z[:j + 1]) for j in range(7)]
        direct = Fraction(reduce(lambda x, y: x*y, z, 1),
                          2**sum(v2(x) for x in partial) * 3**sum(v3(x) for x in partial))
        extra = sum(v3(W["v"][j+1])-v3(2**W["e"][j]-1) for j in range(6))
        check(direct == p * Fraction(3)**(-extra), "two-prime full form product")

    # M3's finite first test, stopping at 1 and making no inference beyond it.
    large_gap = {g: dict(max_r=0, max_excess=-1e100, max_ratio=Fraction(0)) for g in (3, 4, 6)}
    for source in range(3, 1 << 14, 2):
        n, rows = source, []
        while n != 1:
            k = v2(n+1)
            v = (n+1) >> k
            top = 3**k*v-1
            e = v2(top)
            rows.append((n, k, v, e))
            n = top >> e
            check(len(rows) < 10000, "finite large-gap test ceiling")
        for g, record in large_gap.items():
            A = length = 0
            for j in range(len(rows)-1, -1, -1):
                if j == len(rows)-1 or rows[j][3] + rows[j+1][1] < g:
                    A = length = 0
                A += rows[j][1]
                length += 1
                excess = A-log2(rows[j][0]+1)
                record["max_r"] = max(record["max_r"], length)
                ratio = Fraction(2**A, rows[j][0]+1)
                if ratio > record["max_ratio"]:
                    record.update(max_excess=excess, max_ratio=ratio, source=source, window_start=rows[j][0],
                                  r_at_excess=length, A_at_excess=A)

    out = dict(checks=counts, full_chain_checks=full_chain_checks,
               finite_completion=completion_tests, products=products,
               fresh_ternary_reserves=reserve_rows, large_gap_panel=large_gap)
    return out
