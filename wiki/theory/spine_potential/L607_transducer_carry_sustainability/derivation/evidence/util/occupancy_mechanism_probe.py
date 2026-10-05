#!/usr/bin/env python3
"""Cross-check leg: adversarial probe of the pincer's IMPLICATIONS on real orbits.

The certificate inequalities only bind at astronomical k.  The proof's
load-bearing implications, however, are scale-free and can be tested on
actual shortcut orbits at every k.  Each probe below is a potential
counterexample hunt for one displayed step of the derivation.
CROSS-CHECK ONLY: no mutation controls; not exit-determining.
"""

from __future__ import annotations

from fractions import Fraction

R = Fraction(3, 2)


def T(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def ceil_root(x: int, n: int) -> int:
    if x <= 1:
        return x
    lo, hi = 1, 1 << ((x.bit_length() + n - 1) // n + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**n >= x:
            hi = mid
        else:
            lo = mid + 1
    return lo


results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append((name, bool(ok), detail))
    print(f"{name}={'PASS' if ok else 'FAIL'}  {detail}")


# --------------------------------------------------------------- L601 use
# The ONLY direction the proof consumes: equal length-s parity prefixes
# imply congruence mod 2^s.  Verified as a bijection Z/2^s -> {0,1}^s.
biject_ok, s_max = True, 14
for s in range(1, s_max + 1):
    seen = {}
    for res in range(1 << s):
        x, word = res, 0
        for j in range(s):
            word = (word << 1) | (x & 1)
            x = T(x) if x else 0  # x=0 stays 0; irrelevant, prefix already fixed
        biject_ok &= word not in seen
        seen[word] = res
    biject_ok &= len(seen) == (1 << s)
check("M1_PARITY_VECTOR_BIJECTION", biject_ok, f"Z/2^s -> {{0,1}}^s bijective, s<={s_max}")

# The prefix really is a function of the residue: two integers congruent
# mod 2^s share the length-s parity word (spot-checked on large residues).
cong_ok = True
for s in (8, 12, 16):
    for base in (10**12 + 7, 2**61 - 1, 987654321987654321):
        w = []
        for shift in range(3):
            x, word = base + shift * (1 << s), []
            for _ in range(s):
                word.append(x & 1)
                x = T(x)
            w.append(tuple(word))
        cong_ok &= len(set(w)) == 1
check("M2_CONGRUENT_SAME_PREFIX", cong_ok, "x, x+2^s, x+2^(s+1) share the length-s word")

# ------------------------------------------------- (N23.1) product identity
prod_ok = True
for y in (27, 703, 26623, 10**9 + 7, 2**40 + 1):
    x, odd_count, prod = y, 0, Fraction(1)
    for _ in range(200):
        if x % 2:
            odd_count += 1
            prod *= 1 + Fraction(1, 3 * x)
        x = T(x)
    prod_ok &= Fraction(x) == Fraction(y) * Fraction(3) ** odd_count / Fraction(2) ** 200 * prod
check("M3_N23_1_EXACT_PRODUCT", prod_ok, "T^200(y) = y*3^O/2^200*prod(1+1/(3z)) exactly, 5 seeds")


# ------------------------------------- the pincer's mechanism on real orbits
def class_index(x: int, ns: list[int]) -> int:
    lo, hi = 1, len(ns) - 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ns[mid] <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


NS = [0, 1]
for _ in range(400):
    NS.append((3 * NS[-1] + 1) // 2)

# Build long real orbits (these terminate, so they are NOT divergent; the
# probes below are exactly the ones that do NOT use divergence, plus one
# that does -- recorded separately as the terminal-witness control).
SEEDS = [27, 703, 6171, 77031, 837799, 8400511, 63728127, 670617279]
orbits = []
for seed in SEEDS:
    orb, x = [seed], seed
    while x != 1 and len(orb) < 3000:
        x = T(x)
        orb.append(x)
    orbits.append(orb)
check(
    "M4_ORBITS_BUILT",
    all(len(o) > 50 for o in orbits),
    "lengths " + ",".join(str(len(o)) for o in orbits),
)

# (N23.2): for ANY y and ANY window that stays >= L, the exact inequality
#   3^O/2^s >= L/(y * prod)  with prod <= (1+1/(3L))^s
# must hold.  This is the step that converts "no dip" into odd density.
# We test the *displayed* consequence 3^O/2^s > L_k/(4 n_k) whenever the
# window stays >= L_k, over every class the real orbits visit.
nodip_ok, nodip_tested = True, 0
slack_min = None
for orb in orbits:
    for t, y in enumerate(orb):
        k = class_index(y, NS)
        if k < 6:
            continue
        s = -((-k) // 2)
        if t + s >= len(orb):
            continue
        n_k = NS[k]
        L_k = ceil_root(n_k**49, 50)
        window = orb[t : t + s + 1]
        if min(window[1:]) < L_k:
            continue
        O = sum(1 for z in window[:-1] if z % 2)
        nodip_tested += 1
        lhs = Fraction(3) ** O / Fraction(2) ** s
        rhs = Fraction(L_k, 4 * n_k)
        nodip_ok &= lhs > rhs
        ratio = lhs / rhs
        slack_min = ratio if slack_min is None or ratio < slack_min else slack_min
check(
    "M5_NODIP_FORCES_DENSITY",
    nodip_ok,
    f"3^O/2^s > L_k/(4n_k) on all {nodip_tested} real no-dip windows; "
    f"tightest ratio ~{float(slack_min) if slack_min else float('nan'):.4f}",
)

# The (N22.4) product payment, on the same real windows: prod <= 2 whenever
# s/(3L_k) <= 1/2.  This is the sign-site factor the mutation guards.
pay_ok, pay_tested, pay_max = True, 0, Fraction(1)
for orb in orbits:
    for t, y in enumerate(orb):
        k = class_index(y, NS)
        if k < 6:
            continue
        s = -((-k) // 2)
        if t + s >= len(orb):
            continue
        L_k = ceil_root(NS[k] ** 49, 50)
        window = orb[t : t + s + 1]
        if min(window[1:]) < L_k or 2 * s > 3 * L_k:
            continue
        prod = Fraction(1)
        for z in window[:-1]:
            if z % 2:
                prod *= 1 + Fraction(1, 3 * z)
        pay_tested += 1
        pay_max = max(pay_max, prod)
        pay_ok &= prod <= 2
check(
    "M6_SIGN_SITE_PAYMENT",
    pay_ok,
    f"prod(1+1/(3z)) <= 2 on all {pay_tested} qualifying windows; max ~{float(pay_max):.6f}",
)

# Dip serve-radius: #\{y in C_k : dips below L_k within s\} <= s * #\{low visits\}.
# Injectivity is NOT needed for the serve-radius bound itself -- only for
# turning #low-visits into the capacity L_k.  Both are probed separately.
serve_ok, serve_tested = True, 0
for orb in orbits:
    seen_k = set(class_index(x, NS) for x in orb if class_index(x, NS) >= 6)
    for k in sorted(seen_k):
        s = -((-k) // 2)
        L_k = ceil_root(NS[k] ** 49, 50)
        low_times = [t for t, x in enumerate(orb) if x < L_k]
        dip_vals = 0
        for t, x in enumerate(orb):
            if class_index(x, NS) != k or t + s >= len(orb):
                continue
            if min(orb[t + 1 : t + s + 1]) < L_k:
                dip_vals += 1
        serve_tested += 1
        serve_ok &= dip_vals <= s * len(low_times)
check(
    "M7_DIP_SERVE_RADIUS",
    serve_ok,
    f"#dip-values <= s * #low-visits on all {serve_tested} (orbit, class) pairs",
)

# The injectivity step, and its terminal-witness control.
inj_ok = all(len(set(o[:-1])) == len(o[:-1]) for o in orbits)  # pre-1 prefix
term = [1, 2, 1]
check("M8_INJECTIVITY_ON_PREFIXES", inj_ok, "real orbit prefixes before 1 are injective")
check(
    "M9_TERMINAL_WITNESS_CONTROL",
    len(set(term)) < len(term),
    "1->2->1 repeats a value: the capacity step (N23.4) is FALSE without divergence",
)

print()
print(f"MECHANISM_STATUS={'PASS' if all(r[1] for r in results) else 'FAIL'}")
print(f"CHECKS_RUN={len(results)}")
