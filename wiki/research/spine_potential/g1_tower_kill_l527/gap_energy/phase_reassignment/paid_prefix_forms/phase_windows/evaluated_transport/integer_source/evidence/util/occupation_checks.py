"""First tests for weighted occupation and its exact limitations.

All decisive comparisons use integers or fractions. Displayed logarithms are
diagnostics only. This is finite evidence, not an H1-orbit census.
"""

import importlib.util
import json
from fractions import Fraction
from functools import reduce
from math import gcd, isqrt, log, log1p, log2, prod
from pathlib import Path


def need(test, message):
    if not test:
        raise AssertionError(message)


def v2(n):
    need(n != 0, "nonzero valuation input")
    n = abs(n)
    return (n & -n).bit_length() - 1


def frac_log2(x):
    if abs(x - 1) <= Fraction(1, 2):
        return log1p(float(x - 1)) / log(2)
    return log2(x.numerator) - log2(x.denominator)


def actual(q, sign, seed, row_limit=2000, terminate=False):
    """All maximal raw runs, including their complete even gaps."""
    x = seed
    time = 0
    anchors = []
    rows = []
    seen = set()
    for _ in range(row_limit + 1):
        y = (q - 2) * x + sign
        need(x & 1 and y > 0, "positive anchor chart")
        d = v2(y)
        u = y >> d
        anchors.append((time, d, u, x))
        if x in seen or (terminate and x == 1) or len(rows) == row_limit:
            break
        seen.add(x)
        xe = (pow(q, d) * u - sign) // (q - 2)
        need((q - 2) * xe + sign == pow(q, d) * u, "exit chart")
        g = v2(xe)
        xn = xe >> g
        yn = (q - 2) * xn + sign
        need(yn > 0, "control never enters zero-bank chart")
        dn = v2(yn)
        un = yn >> dn
        A = sign * ((1 << g) - 1)
        k = g + dn
        need(pow(q, d) * u + A == (1 << k) * un, "raw source identity")
        rows.append((d, A, k))
        time += d + g
        x = xn
    if terminate:
        need(x == 1, "declared terminating fixture")
    need(len(anchors) == len(rows) + 1, "raw endpoints")
    return anchors, rows


def compose(q, rows):
    D = A = k = 0
    for dd, aa, kk in rows:
        A = pow(q, dd) * A + (1 << k) * aa
        D += dd
        k += kk
    return D, A, k


def full_pd(seed):
    anchors, raw = actual(3, 1, seed, terminate=True)
    best = None
    inds = []
    for i in reversed(range(len(anchors))):
        t, d, _, _ = anchors[i]
        score = 3 * d - 2 * t
        if best is None or score >= best:
            inds.append(i)
        best = score if best is None else max(best, score)
    inds.reverse()
    selected = [anchors[i] for i in inds]
    rows = [compose(3, raw[i:j]) for i, j in zip(inds, inds[1:])]
    for (D, A, k), a, b in zip(rows, selected, selected[1:]):
        t, d, u, _ = a
        tn, dn, un, _ = b
        G = tn - t - d
        need(k == G + dn and D >= d and D - d < G, "full selected clocks")
        need(pow(3, D) * u + A == (1 << k) * un, "full selected identity")
    return selected, rows


def occupation(anchors, rows):
    """Finite harmonic packing for distinct complete positive-clearance rows."""
    pairs = [(d, u) for _, d, u, _ in anchors[1:]]
    need(len(set(pairs)) == len(pairs), "state injectivity, not bank injectivity")
    h = min(d for d, _ in pairs)
    weight = Fraction(15, 16)
    wh = weight**h
    tail = wh / (1 - weight)
    weighted = sum((weight**d / u for d, u in pairs), Fraction())
    bank_pool = set(u for _, u in pairs)
    pool_harmonic = sum((Fraction(1, u) for u in bank_pool), Fraction())
    need(weighted <= tail * pool_harmonic, "weighted state occupation")
    first_order = Fraction()
    exact_product = Fraction(1)
    P = K = C = 0
    for (D, A, k), a, z in zip(rows, anchors, anchors[1:]):
        _, d, u, _ = a
        _, dn, un, _ = z
        G = k - dn
        o = D - d
        need(A > 0 and 3 * dn > 2 * G, "positive complete clearance")
        need(A < pow(3, o) * (1 << (G - o)), "complete ordered toll bound")
        b = Fraction(A, 1 << k)
        need(b**10 < Fraction(1, 1 << dn), "rational tenth-depth bound")
        need(b < weight**dn, "summable rational depth weight")
        r = b / un
        first_order += r / (1 - r)
        exact_product *= 1 / (1 - r)
        C = pow(3, D) * C + (1 << K) * A
        P += D
        K += k
    u0, uN = anchors[0][2], anchors[-1][2]
    need(exact_product == Fraction((1 << K) * uN, pow(3, P) * u0),
         "exact accumulated additive factor")
    need(exact_product == 1 + Fraction(C, pow(3, P) * u0), "same original bank")
    need(first_order <= weighted / (1 - wh), "rational logarithm majorant")
    U = max(a[2] for a in anchors)
    return {
        "rows": len(rows), "depth_floor": h, "bank_max_bits": U.bit_length(),
        "distinct_pairs": len(pairs), "distinct_banks": len(bank_pool),
        "log2_additive_factor": frac_log2(exact_product),
        "log2_phase": P * log2(3) - K,
        "weighted_occupation": float(weighted),
        "finite_harmonic_pool_bound": float(tail * pool_harmonic),
    }


def actual_occupation_tests():
    cases = []
    for seed in [7, 27, 703, 21819, 77031]:
        anchors, rows = full_pd(seed)
        start = None
        for i in range(len(rows) + 1):
            good = i < len(rows) and 3 * anchors[i + 1][1] > 2 * (rows[i][2] - anchors[i + 1][1])
            if good and start is None:
                start = i
            if not good and start is not None:
                cases.append({"seed": seed, "first_pd_row": start,
                              **occupation(anchors[start:i + 1], rows[start:i])})
                start = None
    need(bool(cases), "retained actual positive-clearance segments")
    # A much deeper actual complete row, using the initial-phase modular construction.
    spec = importlib.util.spec_from_file_location("source_checks", Path(__file__).with_name("source_checks.py"))
    source_checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source_checks)
    for g in [3, 4, 5]:
        d = source_checks.exponent(g, g)
        anchors, rows = full_pd((1 << d) - 1)
        need(anchors[0][2] == 1 and anchors[1][1] == g, "refill source and depth")
        D, A, k = rows[0]
        rho = (-A * pow(pow(3, D), -1, 1 << k)) % (1 << k)
        need(rho == 1, "large phase does not force a large original source")
        cases.append({"refill_g": g, "d0": d, "rho": rho,
                      **occupation(anchors[:2], rows[:1])})
    return cases


def slow_balanced_word(n=1024):
    """d grows like log log i: fixed-window depth/bank tests miss its real scale.

    The exact finite prefixes are still congruence-realizable. The infinite
    positive integer realizer is excluded by the written occupation proof.
    """
    ds = [16 + ((i + 3).bit_length() - 1).bit_length() - 1 for i in range(n + 1)]
    P = K = C = 0
    power = 1
    u = Fraction(1)
    rows = []
    report = []
    for i, (d, dn) in enumerate(zip(ds, ds[1:])):
        power *= pow(3, d)
        Kn = power.bit_length() - 1
        k = Kn - K
        g = k - dn
        need(g >= 1 and 0 <= dn - d <= 1, "slow native run")
        need(3 * dn < 5 * d + 2 * g, "strictly decreasing anchor scores")
        need(3 * dn - 2 * g >= d, "cofinal positional clearance")
        A = (1 << g) - 1
        rows.append((d, A, k))
        P += d
        C = pow(3, d) * C + (1 << K) * A
        u = (pow(3, d) * u + A) / (1 << k)
        K = Kn
        S = Fraction(C, power)
        need(1 <= Fraction(power, 1 << K) < 2, "bounded critical phase")
        need(u == Fraction(power + C, 1 << K), "unchanged real source one")
        if i + 1 in [16, 64, 256, 1024]:
            modulus = 1 << (K + 1)
            rho = ((1 << K) - C) * pow(power, -1, modulus) % modulus
            need(rho > 0 and rho & 1, "exact terminal odd prefix source")
            need(((power * rho + C) >> K) & 1, "exact endpoint parity")
            aa, rr = actual(3, 1, (1 << ds[0]) * rho - 1, row_limit=i + 1)
            need(rr == rows and [a[1] for a in aa] == ds[:i + 2],
                 "independent forward execution of slow-word prefix")
            report.append({"N": i + 1, "depth": dn, "K": K,
                           "S": float(S), "real_bank_from_u0_1": float(u),
                           "exact_prefix_source_bits": rho.bit_length()})
    return report


def large_phase_word(n=256):
    """The nonrepeating native grammar passes the new necessary restriction."""
    ds = [16 + i + isqrt(i) for i in range(n + 1)]
    P = K = C = 0
    power = 1
    sum_log_bank = 0.0
    previous_S = Fraction()
    rows = []
    report = []
    for i, (d, dn) in enumerate(zip(ds, ds[1:])):
        need(d < dn <= d + 2, "nonrepeated rows")
        k = dn + 1
        rows.append((d, 1, k))
        need(pow(3, d) > 1 << (k + 1), "each multiplier phase grows by more than one bit")
        need(3 * dn < 5 * d + 2, "pd anchor score")
        sum_log_bank += frac_log2(Fraction(power + C, 1 << K))
        C = pow(3, d) * C + (1 << K)
        power *= pow(3, d)
        P += d
        K += k
        S = Fraction(C, power)
        # Gamma_i >= i and d_(i+1)>=16+i+1 imply summable source increments.
        need(0 < S - previous_S < Fraction(1, 1 << (17 + 2 * i)),
             "summable exact original source increments")
        previous_S = S
        if i + 1 in [16, 64, 128, 256]:
            modulus = 1 << (K + 1)
            rho = (((1 << K) - C) * pow(power, -1, modulus)) % modulus
            need(rho > 0 and rho & 1, "exact nonlinear grammar realizer")
            aa, rr = actual(3, 1, (1 << ds[0]) * rho - 1, row_limit=i + 1)
            need(rr == rows and [a[1] for a in aa] == ds[:i + 2],
                 "independent forward execution of large-phase prefix")
            report.append({"N": i + 1, "P": P, "K": K,
                           "phase_over_clock": (P * log2(3) - K) / K,
                           "sum_log_bank_over_clock": sum_log_bank / K,
                           "source_sum": float(S),
                           "exact_prefix_source_bits": rho.bit_length()})
    return report


def control_charts():
    reports = []
    for q, sign, seed, nr in [(3, -1, 17, 20), (5, 1, 7, 25)]:
        anchors, rows = actual(q, sign, seed, row_limit=nr)
        P = K = C = 0
        product = Fraction(1)
        for (D, A, k), a, z in zip(rows, anchors, anchors[1:]):
            r = Fraction(A, (1 << k) * z[2])
            need((r < 0) == (sign < 0), "signed additive factor")
            product *= 1 / (1 - r)
            C = pow(q, D) * C + (1 << K) * A
            P += D
            K += k
        need(product == 1 + Fraction(C, pow(q, P) * anchors[0][2]),
             "control original-source product")
        need(product == Fraction((1 << K) * anchors[-1][2], pow(q, P) * anchors[0][2]),
             "control endpoint retained")
        if q == 5:
            need(all(((1 << d) * u - 1) % 3 == 0 for _, d, u, _ in anchors),
                 "all five-chart source restrictions")
        else:
            need(anchors[-1][3] == 17 and product < 1, "negative cycle preserved")
        reports.append({"q": q, "sign": sign, "seed": seed, "rows": len(rows),
                        "log2_additive_factor": frac_log2(product),
                        "returned_state": anchors[-1][3] == seed,
                        "delta_q": 1 - 3 * log2(q) / 5})
    # The zero that any nonvanishing repair must continue to allow.
    banks = [(Fraction(1, 8), Fraction(1, 8)),
             (Fraction(27, 32), Fraction(35, 32)),
             (Fraction(81, 256), Fraction(201, 256)),
             (Fraction(243, 4096), Fraction(2395, 4096))]
    weights, scales = [629, -963, 295, 195], [9, 1, 1, 1]
    aa = sum(w * s * a for w, s, (a, b) in zip(weights, scales, banks))
    bb = sum(w * s * b for w, s, (a, b) in zip(weights, scales, banks))
    need((aa, bb) == (Fraction(9, 4096), Fraction(-63, 4096)) and 7 * aa + bb == 0,
         "Delta(u)=9(u-7)/4096 retained")
    return reports


def repeated_state_counterexample():
    # Counting each visit as a new state would falsely kill the legitimate 1-cycle.
    n = 18
    weight = Fraction(15, 16)
    visited_sum = n * weight
    full_state_pool = weight / (1 - weight)
    need(visited_sum > full_state_pool, "repeated-state packing must be refused")
    return {"seed": 1, "repeated_rows": n, "depth": 1, "bank": 1,
            "visited_weight": str(visited_sum), "one-bank_pool": str(full_state_pool)}


def repeated_bank_control():
    anchors, _ = actual(3, 1, 7, terminate=True)
    pairs = [(d, u) for _, d, u, _ in anchors]
    need(len(pairs) == len(set(pairs)), "distinct ordinary states in bank-return control")
    banks = set(u for d, u in pairs)
    need(len(banks) < len(pairs), "banks alone are not injective")
    weight = Fraction(15, 16)
    h = min(d for d, u in pairs)
    total = sum((weight**d / u for d, u in pairs), Fraction())
    bound = weight**h / (1 - weight) * sum((Fraction(1, u) for u in banks), Fraction())
    need(total <= bound, "occupation still allows one bank at different depths")
    return {"seed": 7, "distinct_pairs": len(pairs), "distinct_banks": len(banks),
            "depths_at_bank_1": [d for d, u in pairs if u == 1]}


def fully_paid_grouping():
    """The occupation estimate does not remove a grouped cofactor or its gcd."""
    def outside(n):
        n = abs(n)
        need(n > 0, "nonzero grouped coordinate")
        while n % 2 == 0:
            n //= 2
        while n % 3 == 0:
            n //= 3
        return n

    def v3(n):
        n = abs(n)
        e = 0
        while n % 3 == 0:
            n //= 3
            e += 1
        return e

    def norm(terms):
        need(sum(terms) == 0, "full signed zero relation")
        content = reduce(gcd, terms)
        primitive = [x // content for x in terms]
        height = max(map(abs, primitive))
        return Fraction(height, prod(outside(x) for x in primitive)), height, content

    def case(name, rows, u0):
        prefP = [0]
        prefK = [0]
        for D, A, k in rows:
            prefP.append(prefP[-1] + D)
            prefK.append(prefK[-1] + k)
        P, K = prefP[-1], prefK[-1]
        carries = [pow(3, P - prefP[i + 1]) * (1 << prefK[i]) * A
                   for i, (_, A, _) in enumerate(rows)]
        C = sum(carries)
        source = pow(3, P) * u0
        need((source + C) % (1 << K) == 0, "same integer endpoint")
        uN = (source + C) >> K
        need(uN & 1, "same exact terminal depth")
        original, _, go = norm([source, *carries, -(source + C)])
        grouped, height, gg = norm([source, C, -(source + C)])
        ratio = original / grouped
        formula = (Fraction(outside(C), prod(outside(A) for _, A, _ in rows))
                   * Fraction(outside(go)**(len(rows) + 1), outside(gg)**2)
                   * Fraction(3)**(v3(gg) - v3(go)))
        need(ratio == formula, "original-minus-grouped price with both gcd refunds")
        return {"name": name, "rows": len(rows), "K": K,
                "original_gcd": go, "grouped_gcd": gg,
                "log2_price_D": frac_log2(ratio),
                "primitive_group_height_bits": height.bit_length(),
                "D_plus_S_over_64": frac_log2(ratio) + log2(height) / 64,
                "original_source_bits": u0.bit_length()}

    report = [case("seed21819", [(2, 1, 3), (2, 63, 11)], 5455)]
    ds = [16 + i + isqrt(i) for i in range(9)]
    rows = [(d, 1, dn + 1) for d, dn in zip(ds, ds[1:])]
    for n in [2, 4, 8]:
        D, C, K = compose(3, rows[:n])
        modulus = 1 << (K + 1)
        rho = ((1 << K) - C) * pow(pow(3, D), -1, modulus) % modulus
        report.append(case("nonlinear_native_prefix", rows[:n], rho))
    return report


def main():
    need(3**5 < 2**8 and 2 * 15**10 > 16**10, "exact decay constants")
    out = {"actual_complete_occupation": actual_occupation_tests(),
           "slow_balanced_word": slow_balanced_word(),
           "large_phase_word": large_phase_word(),
           "source_charts": control_charts(),
           "repeat_counterexample": repeated_state_counterexample(),
           "repeated_bank_control": repeated_bank_control(),
           "fully_paid_grouping": fully_paid_grouping()}
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
