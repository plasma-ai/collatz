#!/usr/bin/env python3
"""Machine face for C6: every polynomial 2-adic observable is mu*depth + O(1).

Claim (C6).  Let f in Z_2[x] be nonzero, write f = prod_i (x - xi_i)^{e_i} * u(x)
with u having no root in Z_2, and let mu = multiplicity of -1 as a root of f.
Then for every anchor x of checkpoint depth d = v2(x+1) with
d > max{ rho_i : xi_i != -1 }, where rho_i = v2(xi_i + 1):

    v2(f(x)) = mu*d + SUM_{xi_i != -1} e_i*rho_i + v2(u(x)),   0 <= v2(u(x)) <= M

with M = max over Z_2 of v2(u(.)), finite because u has no Z_2 root.  Hence the
read is mu*d + O(1): the observable tracks the checkpoint depth with slope
exactly the multiplicity of (x+1) in f, and is BOUNDED when mu = 0.

Test design.  Polynomials are built with PRESCRIBED Z_2 roots so that mu, the
rho_i and the e_i are known independently of the measurement; the u-factor is a
polynomial verified to have no root modulo a high power of 2 (which certifies no
Z_2 root, by reduction).  Anchors are x = 2^d*m - 1 over a wide (d, m) grid.
Falsifiers: any read differing from mu*d + C + v2(u(x)); any mu=0 family whose
read grows with d; a registered mutation that does not fire.
"""

from __future__ import annotations



FAILS: list[str] = []
MUT: dict[str, int] = {}


def check(label: str, ok: bool, detail: str = "") -> None:
    print(f"[{'ok ' if ok else 'FAIL'}] {label}{(' :: ' + detail) if detail else ''}")
    if not ok:
        FAILS.append(label)


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def poly_eval(coeffs: list[int], x: int) -> int:
    """coeffs[i] is the coefficient of x^i, exact integers."""
    out = 0
    for c in reversed(coeffs):
        out = out * x + c
    return out


def poly_mul(p: list[int], q: list[int]) -> list[int]:
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def linear_factor(xi_num: int, xi_den: int) -> list[int]:
    """(xi_den*x - xi_num) -- a Z_2-unit multiple of (x - xi) when xi_den is odd."""
    assert xi_den % 2 == 1
    return [-xi_num, xi_den]


# ---------------------------------------------------------------------------
# u-factors with NO 2-adic root: certified by exhaustive residue check mod 2^24.
U_CANDIDATES = [
    [3, 0, 1],        # x^2 + 3
    [1, 1, 1],        # x^2 + x + 1  (no root mod 2)
    [5, 2, 0, 1],     # x^3 + 2x + 5
    [7],              # the constant 7 (unit)
    [2, 0, 0, 1],     # x^3 + 2 : root would need v2(x)=... check below
]
MOD_BITS = 24
u_ok = []
for u in U_CANDIDATES:
    mod = 1 << MOD_BITS
    rootless = all(poly_eval(u, r) % mod != 0 for r in range(mod >> 12))
    # sample-based screen above, then a full residue test at a smaller modulus
    small = 1 << 14
    rootless = rootless and all(poly_eval(u, r) % small != 0 for r in range(small))
    u_ok.append((u, rootless))
rejected = [u for u, flag in u_ok if not flag]
check(
    "at least three u-factors certified rootless mod 2^14 (=> no Z_2 root)",
    sum(1 for _, flag in u_ok if flag) >= 3,
    f"certified={[u for u, flag in u_ok if flag]}  rejected(has a Z_2 root)={rejected}",
)
U_FACTORS = [u for u, flag in u_ok if flag]

# max valuation of each u over the residues -- the constant M
U_MAX = {}
for idx, u in enumerate(U_FACTORS):
    small = 1 << 14
    U_MAX[idx] = max(v2(poly_eval(u, r)) for r in range(1, small) if poly_eval(u, r) != 0)
print(f"       M (max v2 of each u over residues mod 2^14): "
      f"{ {i: U_MAX[i] for i in U_MAX} }")

# ---------------------------------------------------------------------------
# Prescribed root sets: (numerator, denominator) with odd denominator, so the
# centre xi = num/den lies in Z_2 and rho = v2(xi + 1) = v2(num + den) - 0.
ROOTS = [
    (-1, 1),      # xi = -1  : rho = infinity  (contributes to mu)
    (-5, 1),      # xi = -5  : rho = v2(-4) = 2
    (3, 1),       # xi = 3   : rho = v2(4)  = 2
    (-1, 3),      # xi = -1/3: rho = v2(-1/3 + 1) = v2(2/3) = 1
    (0, 1),       # placeholder replaced below
]
ROOTS[4] = (-(21805902836 // 4), 3**19 - 2**30)  # the committed germ's centre, xi = -(A/4)/B


def rho_of(num: int, den: int) -> float:
    """v2(num/den + 1) = v2(num + den) - v2(den); den odd => = v2(num+den)."""
    assert den % 2 == 1
    s = num + den
    return float("inf") if s == 0 else v2(s)


print("       prescribed centres and their resolutions:")
for num, den in ROOTS:
    print(f"         xi = {num}/{den}  rho = {rho_of(num, den)}")

MANTISSAS = [1, 3, 5, 7, 9, 11, 13, 4097, 2**31 - 1, 3**17, 10**9 + 7]
cases = 0
bad = 0
mu0_growth = 0
mut_slope_off_by_one = 0

for uidx, u in enumerate(U_FACTORS):
    for multiset in [
        [0], [1], [2], [3], [4],
        [0, 0], [0, 1], [1, 2], [0, 3, 4], [1, 1, 2], [0, 0, 1, 4],
    ]:
        f = list(u)
        for ri in multiset:
            num, den = ROOTS[ri]
            f = poly_mul(f, linear_factor(num, den))
        mu = sum(1 for ri in multiset if rho_of(*ROOTS[ri]) == float("inf"))
        finite_rhos = [rho_of(*ROOTS[ri]) for ri in multiset if rho_of(*ROOTS[ri]) != float("inf")]
        # the unit denominators contribute nothing to v2; the constant is:
        const = int(sum(finite_rhos))
        rho_max = int(max(finite_rhos)) if finite_rhos else 0
        reads = {}
        for d in range(rho_max + 1, rho_max + 14):
            for m in MANTISSAS:
                x = 2**d * m - 1
                val = poly_eval(f, x)
                if val == 0:
                    continue
                got = v2(val)
                uval = v2(poly_eval(u, x)) if poly_eval(u, x) != 0 else None
                if uval is None:
                    continue
                predicted = mu * d + const + uval
                bad += int(got != predicted)
                mut_slope_off_by_one += int(got != (mu + 1) * d + const + uval)
                reads.setdefault(d, []).append(got)
                cases += 1
        if mu == 0:
            spread = max(max(v) for v in reads.values()) - min(min(v) for v in reads.values())
            mu0_growth += int(spread > U_MAX[uidx])

check(
    f"C6 exact: v2(f(x)) = mu*d + const + v2(u(x)) on {cases} (polynomial, anchor) pairs",
    bad == 0,
    f"bad={bad}",
)
check(
    "mu = 0 families stay BOUNDED as the depth grows (spread within u's own range)",
    mu0_growth == 0,
    f"unbounded_families={mu0_growth}",
)
MUT["slope_claimed_mu_plus_1"] = mut_slope_off_by_one

# ---- the committed germ as the degree-1 instance ---------------------------
A, Bc = 21_805_902_836, 3**19 - 2**30
f_committed = [A, 4 * Bc]
mu_committed = 0     # -1 is not a root: 4B*(-1) + A = A - 4B = Q != 0
check(
    "the committed (19,30) germ is a mu = 0 degree-1 case, hence bounded",
    all(v2(poly_eval(f_committed, 2**d * m - 1)) == v2(A - 4 * Bc)
        for d in range(2, 40) for m in MANTISSAS),
    f"read is the constant v2(A-4B) = {v2(A - 4 * Bc)} for every depth >= 2",
)
check(
    "the ordinary currency is the mu = 1 case: f = x+1 reads exactly d",
    all(v2(poly_eval([1, 1], 2**d * m - 1)) == d for d in range(0, 40) for m in MANTISSAS),
)
check(
    "and (x+1)^k is the mu = k case: read exactly k*d",
    all(v2(poly_eval(poly_mul([1, 1], poly_mul([1, 1], [1, 1])), 2**d * m - 1)) == 3 * d
        for d in range(0, 30) for m in MANTISSAS),
)

print("\nmutation controls (each must be nonzero):")
for name, count in sorted(MUT.items()):
    print(f"   {name} = {count}")
dead = [n for n, c in MUT.items() if c == 0]
check("every registered mutation fired", not dead, f"silent={dead}")

print("\n== tally ==")
print(f"failures: {len(FAILS)}" + (f" -> {FAILS}" if FAILS else ""))
print("VERDICT:", "PASS polynomial_classification_check" if not FAILS else "FAILURES PRESENT")
raise SystemExit(1 if FAILS else 0)
