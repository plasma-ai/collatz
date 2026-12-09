#!/usr/bin/env python3
"""Evidence for L26 (schema v1 reduction).

What this checks
----------------
1. (B1) determination: for the maps 3n+1, 3n-1, 5n+1, at depths
   3/6/9, every odd class residue's greedy determined window matches
   the actual block valuations of several class members, and each
   member's odd iterate after the window lands in the class
   (end_r, end_d) that class_window reports.
2. (B2) affine form: Syr^L(n) = (a^L n + rho)/2^s exactly -- value
   and divisibility -- for odd n and L in {1,2,3,5}, all three maps.
3. Certificate checker (standalone reimplementation of (C1)-(C4),
   exact Fractions, windows recomputed from (B1)): accepts a partial
   good class (1 mod 8, window [2], q = 4/5, threshold 5); rejects
   the all-ones class (coefficient negative); rejects an incomplete
   partition; rejects q >= 1 (probed at q = 1 and 3/2) and a
   non-positive gauge.
4. Threshold exactness, both directions: on a deterministic grid of
   class/gauge/margin combinations that pass (C4), the obligation
   holds at sampled class members at and above N_c and fails at
   every class member below the exact rational bound.
5. Stall guard: for gauges with extreme spreads, Phi(n) > gmax for
   all n >= N** (so Psi >= 1: the descent cannot stall above the
   base cases); and WITHOUT the floor(gmax/gmin)+1 term the wedge is
   real -- concrete stall points Psi = 0 above max_c N_c exist
   (mutation half; expects > 0 witnesses).
6. Mutation falsifiability: lowering any passing threshold by one
   must produce an obligation violation (the exactness search in 4
   expects zero violations; the mutated bound must find some).

Exact integer/rational arithmetic only. Deterministic. Exit 0 iff
all checks pass.

Runtime: ~0.05 s (--quick and default = full; the full mode widens
the B1/B2 ranges and the threshold grid, all still sub-second).
"""

import sys
from fractions import Fraction

COLLATZ = (3, 1)
COUSIN_3N_MINUS_1 = (3, -1)
COUSIN_5N_PLUS_1 = (5, 1)
MAPS = (COLLATZ, COUSIN_3N_MINUS_1, COUSIN_5N_PLUS_1)


def v2(n):
    """2-adic valuation of a nonzero integer."""
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def syr(n, ab=COLLATZ):
    """Block (Syracuse) step on odd n: (next_odd, v)."""
    a, b = ab
    m = a * n + b
    v = v2(m)
    return m >> v, v


def class_window(r, d, ab=COLLATZ):
    """Greedy determined block window of the class (r mod 2^d), per
    (B1). Returns (vs, end_r, end_d); stops when the next valuation
    is not class-determined (v2(a*r+b) >= remaining depth)."""
    a, b = ab
    r %= 2 ** d
    vs = []
    while True:
        m = a * r + b
        v = v2(m)
        if v >= d:
            return vs, r, d
        r = (m >> v) % 2 ** (d - v)
        d -= v
        vs.append(v)


def affine_data(vs, ab=COLLATZ):
    """(aL, s, rho) with Syr^L(n) = (aL*n + rho)/2^s per (B2)."""
    a, b = ab
    L = len(vs)
    s_partial, rho = 0, 0
    for i, v in enumerate(vs):
        rho += a ** (L - 1 - i) * b * 2 ** s_partial
        s_partial += v
    return a ** L, s_partial, rho


def block_sequence(n, L, ab=COLLATZ):
    """Actual valuations of the first L blocks of odd n."""
    vs = []
    for _ in range(L):
        n, v = syr(n, ab)
        vs.append(v)
    return vs


def ceil_div(p, q):
    """Ceiling of p/q for integers p, q > 0."""
    return -(-p // q)


# --- the checker: (C1)-(C4) plus the (C5) bound, exact arithmetic ---

def check_class(cls, tau, gamma, q, ab=COLLATZ):
    """One class's (C2)-(C4). Returns (ok, why, threshold)."""
    r, d, L = cls["r"], cls["d"], cls["L"]
    vs, _, _ = class_window(r, d, ab)
    if len(vs) < L:
        return False, "window not determined to length L", None
    vs = vs[:L]
    aL, s, rho = affine_data(vs, ab)
    if d < tau:
        return False, "start residue shallower than gauge depth", None
    if d - s < tau:
        return False, "endpoint residue shallower than gauge depth", None
    g_start = gamma[r % 2 ** tau] if tau > 0 else Fraction(1)
    end_r = ((aL * r + rho) >> s) % 2 ** tau if tau > 0 else 1
    g_end = gamma[end_r] if tau > 0 else Fraction(1)
    # Obligation: (aL*n + rho)/2^s * g_end <= q * n * g_start, i.e.
    #   n * (q * g_start * 2^s - aL * g_end) >= rho * g_end.
    coeff = q * g_start * 2 ** s - aL * g_end
    if coeff <= 0:
        return False, "leading coefficient non-positive", None
    bound = Fraction(rho) * g_end / coeff
    threshold = max(1, ceil_div(bound.numerator, bound.denominator))
    return True, "ok", threshold


def check_partition(classes):
    """(C1): disjoint cover of the odd residues."""
    max_d = max(c["d"] for c in classes)
    covered = set()
    for c in classes:
        r, d = c["r"], c["d"]
        if r % 2 == 0 or not 0 <= r < 2 ** d:
            return False, f"bad residue ({r}, {d})"
        for lift in range(r, 2 ** max_d, 2 ** d):
            if lift in covered:
                return False, f"overlap at {lift} mod 2^{max_d}"
            covered.add(lift)
    if len(covered) != 2 ** (max_d - 1):
        return False, "incomplete partition"
    return True, "ok"


def check_certificate(cert, ab=COLLATZ):
    """Full schema-v1 check. Returns (valid, report dict)."""
    tau, gamma, q = cert["tau"], cert["gamma"], cert["q"]
    if not 0 < q < 1:
        return False, {"error": "q must lie in (0,1)"}
    if tau > 0:
        if set(gamma) != set(range(1, 2 ** tau, 2)):
            return False, {"error": "gamma must cover exactly the odd "
                                    "residues mod 2^tau"}
        if any(g <= 0 for g in gamma.values()):
            return False, {"error": "gamma values must be positive"}
    ok, why = check_partition(cert["classes"])
    if not ok:
        return False, {"error": f"partition: {why}"}
    thresholds = []
    for cls in cert["classes"]:
        ok, why, threshold = check_class(cls, tau, gamma, q, ab)
        if not ok:
            return False, {"error": why, "class": cls}
        thresholds.append(threshold)
    if tau > 0:
        gmax, gmin = max(gamma.values()), min(gamma.values())
    else:
        gmax = gmin = Fraction(1)
    stall_guard = gmax // gmin + 1
    return True, {"base_case_bound": max(max(thresholds), stall_guard)}


# --- legs ---

def check_b1_determination(full):
    lifts = 8 if full else 4
    for ab in MAPS:
        for d in (3, 6, 9):
            for r in range(1, 2 ** d, 2):
                vs, end_r, end_d = class_window(r, d, ab)
                for s in range(lifts):
                    n = r + 2 ** d * s
                    if block_sequence(n, len(vs), ab) != vs:
                        print(f"B1 FAIL ab={ab} r={r} d={d} n={n}")
                        return False
                    m = n
                    for _ in range(len(vs)):
                        m, _ = syr(m, ab)
                    if m % 2 ** end_d != end_r:
                        print(f"B1 landing FAIL ab={ab} r={r} d={d} n={n}")
                        return False
    print(f"B1 determination + landing: 3 maps x depths 3/6/9 x {lifts} lifts")
    return True


def check_b2_affine(full):
    limit = 600 if full else 200
    for ab in MAPS:
        for n in range(1, limit, 2):
            for L in (1, 2, 3, 5):
                vs = block_sequence(n, L, ab)
                aL, s, rho = affine_data(vs, ab)
                m = n
                for _ in range(L):
                    m, _ = syr(m, ab)
                if (aL * n + rho) % 2 ** s != 0 or m != (aL * n + rho) >> s:
                    print(f"B2 FAIL ab={ab} n={n} L={L}")
                    return False
    print(f"B2 affine form: 3 maps x odd n < {limit} x L in (1,2,3,5)")
    return True


def check_checker():
    ok = True
    # Class 1 mod 8 has determined window [2] (v2(3*1+1) = 2 < 3):
    # (3n+1)/4 <= (4/5) n exactly once n >= 5.
    good, why, threshold = check_class(
        {"r": 1, "d": 3, "L": 1}, 0, {}, Fraction(4, 5))
    ok = ok and good and threshold == 5
    print(f"checker accepts (1 mod 8) with threshold {threshold} "
          f"(expect 5): {'ok' if good else why}")
    # All-ones class fails for every q < 1 (coefficient 2^L q - 3^L < 0).
    good, why, _ = check_class(
        {"r": 2 ** 6 - 1, "d": 6, "L": 5}, 0, {}, Fraction(99, 100))
    ok = ok and not good and "coefficient" in why
    print(f"checker rejects all-ones (63 mod 64): {why}")
    # Incomplete partition rejected.
    cert = {"tau": 0, "gamma": {}, "q": Fraction(9, 10),
            "classes": [{"r": 1, "d": 3, "L": 1}]}
    valid, report = check_certificate(cert)
    ok = ok and not valid and "partition" in report["error"]
    print(f"checker rejects incomplete partition: {report['error']}")
    # Degenerate inputs rejected: q at/above the open boundary,
    # non-positive gauge.
    for bad_q in (Fraction(1), Fraction(3, 2)):
        valid, report = check_certificate(
            {"tau": 0, "gamma": {}, "q": bad_q,
             "classes": [{"r": 1, "d": 1, "L": 1}]})
        ok = ok and not valid
    valid, report = check_certificate(
        {"tau": 1, "gamma": {1: Fraction(-1)}, "q": Fraction(1, 2),
         "classes": [{"r": 1, "d": 1, "L": 1}]})
    ok = ok and not valid
    print("checker rejects q >= 1 and non-positive gauge")
    return ok


def threshold_grid(full):
    """Deterministic grid of passing (class, tau, gamma, q) combos."""
    depth = 6 if full else 4
    qs = (Fraction(4, 5), Fraction(9, 10), Fraction(99, 100))
    gammas = ({1: Fraction(1), 3: Fraction(5, 2)},
              {1: Fraction(2, 3), 3: Fraction(7)})
    combos = []
    for r in range(1, 2 ** depth, 2):
        for L in (1, 2):
            for q in qs:
                for tau, gamma in [(0, {})] + [(2, g) for g in gammas]:
                    cls = {"r": r, "d": depth, "L": L}
                    good, _, threshold = check_class(cls, tau, gamma, q)
                    if good:
                        combos.append((cls, tau, gamma, q, threshold))
    # Handcrafted inflated-threshold combos: a small positive leading
    # coefficient drives N_c far above the class floor, so members
    # BELOW the threshold exist and both boundary directions bite.
    # (9 mod 16) has window [2] with endpoint 3 mod 4, so g_start and
    # g_end differ and the coefficient can be tuned arbitrarily small.
    for g3 in (Fraction(359, 100), Fraction(357, 100), Fraction(7, 2)):
        cls = {"r": 9, "d": 4, "L": 1}
        gamma = {1: Fraction(3), 3: g3}
        good, why, threshold = check_class(cls, 2, gamma, Fraction(9, 10))
        if not good:
            raise AssertionError(f'inflated-threshold combo rejected: {why}')
        combos.append((cls, 2, gamma, Fraction(9, 10), threshold))
    return combos


def obligation_holds(n, cls, tau, gamma, q):
    """The exact (C4) obligation at class member n."""
    m = n
    for _ in range(cls["L"]):
        m, _ = syr(m)
    g = (lambda x: gamma[x % 2 ** tau]) if tau > 0 else (lambda x: Fraction(1))
    return Fraction(m) * g(m) <= q * Fraction(n) * g(n)


def check_threshold_exactness(full):
    combos = threshold_grid(full)
    lifts = 6 if full else 3
    violations_below_expected = 0
    for cls, tau, gamma, q, threshold in combos:
        r, d = cls["r"], cls["d"]
        # every class member below the threshold must violate...
        n = r if r >= 3 else r + 2 ** d
        while n < threshold:
            if obligation_holds(n, cls, tau, gamma, q):
                print(f"exactness FAIL: holds below N_c={threshold} "
                      f"at n={n} cls={cls}")
                return False
            violations_below_expected += 1
            n += 2 ** d
        # ...and members at/above it must satisfy.
        first = r + ceil_div(max(threshold - r, 0), 2 ** d) * 2 ** d
        for k in range(lifts):
            n = first + k * 2 ** d
            if not obligation_holds(n, cls, tau, gamma, q):
                print(f"exactness FAIL: violated at n={n} >= "
                      f"N_c={threshold} cls={cls}")
                return False
    print(f"threshold exactness: {len(combos)} combos, both directions "
          f"({violations_below_expected} sub-threshold violations "
          f"confirmed)")
    return len(combos) > 0


def check_stall_guard():
    ok = True
    # Positivity above N**: extreme-spread gauges; Phi(n) > gmax for
    # all n >= floor(gmax/gmin) + 1 -- checked at the boundary and on
    # a band above it.
    for spread in (Fraction(10 ** 6), Fraction(10 ** 9, 7)):
        gmin, gmax = Fraction(1, 3), Fraction(1, 3) * spread
        guard = gmax // gmin + 1
        for n in range(int(guard), int(guard) + 40, 2):
            if n * gmin <= gmax:
                print(f"stall guard FAIL: Phi({n}) <= gmax at spread "
                      f"{spread}")
                ok = False
    print("stall guard: Phi > gmax above floor(gmax/gmin)+1 on "
          "extreme-spread gauges")
    # Mutation half: with base cases only up to max_c N_c (the guard
    # dropped), stall points Psi = 0 exist above every threshold.
    # Gauge on tau = 2: gamma(1) = 1000, gamma(3) = 1/1000; class
    # (1 mod 16) (window [2], endpoint 1 mod 4, both gauge reads at
    # residue 1) passes with a small N_c, yet odd n = 3 mod 4 with
    # n * (1/1000) <= gmax = 1000 stall (Phi <= gmax, Psi = 0) far
    # above it.
    tau = 2
    gamma = {1: Fraction(1000), 3: Fraction(1, 1000)}
    q = Fraction(9, 10)
    good, why, n_c = check_class({"r": 1, "d": 4, "L": 1}, tau, gamma, q)
    if not (good and n_c is not None):
        print(f"stall mutation setup FAIL: {why}")
        return False
    gmax = max(gamma.values())
    stalls = [n for n in range(n_c + 1, n_c + 4000)
              if n % 4 == 3 and Fraction(n) * gamma[3] <= gmax]
    print(f"stall mutation: N_c = {n_c}; {len(stalls)} stall points "
          f"(Psi = 0) above it without the guard (expect > 0)")
    return ok and good and len(stalls) > 0


def check_threshold_mutation(full):
    """Lowering a passing threshold by one must yield a violation at
    the dropped member whenever one exists (N_c > smallest member)."""
    combos = threshold_grid(full)
    mutations_bitten = 0
    for cls, tau, gamma, q, threshold in combos:
        r, d = cls["r"], cls["d"]
        members_below = [n for n in range(r if r >= 3 else r + 2 ** d,
                                          threshold, 2 ** d)]
        if not members_below:
            continue  # threshold already at the class floor
        n = members_below[-1]  # the member the mutation wrongly admits
        if obligation_holds(n, cls, tau, gamma, q):
            print(f"mutation FAIL: lowering N_c admits a satisfying "
                  f"member n={n} cls={cls}")
            return False
        mutations_bitten += 1
    print(f"threshold mutation: {mutations_bitten} lowered thresholds "
          f"all caught (expect > 0)")
    return mutations_bitten > 0


def main():
    full = "--quick" not in sys.argv
    ok = check_b1_determination(full)
    ok = check_b2_affine(full) and ok
    ok = check_checker() and ok
    ok = check_threshold_exactness(full) and ok
    ok = check_stall_guard() and ok
    ok = check_threshold_mutation(full) and ok
    print("L26 evidence:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
