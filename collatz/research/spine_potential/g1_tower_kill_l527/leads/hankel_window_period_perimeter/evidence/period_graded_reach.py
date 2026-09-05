#!/usr/bin/env python3
"""CONVERGE 3.16 new work: the PERIOD-GRADED reach of the 2-adic Hankel window.

Two deliverables, both exact:

  A. The bridge, verified 2-adically rather than argued in prose: a run/gap
     schedule that is eventually affine with period p has a seed that is an
     explicit rational combination of 1 and 2p Tschakaloff values at ONE
     modulus q' = 3^(pC)/2^(p(C+H)).  Verified at p = 1 (reproducing R1(a)) and
     p = 2 (the four-point decomposition derived here) modulo 2^512, against an
     independent implementation of L601's carry recursion.

  B. The graded wall: combining the bridge with the exact perimeter
     T(m) = (2/3 + alpha(m))/(2/3 - gamma(m)) computed in rochev_perimeter.py,
     Rochev (1.13) covers a period-p schedule exactly on the sub-corridor
        log_2(3)/T(2p) - 1  <  H/C  <  log_2(3) - 1,
     which is nonempty for every p but shrinks monotonically to empty as
     p -> infinity.  So the window does not fail at a cliff: its reach in the
     schedule-period direction decays, and p = 1 is the only period for which it
     covers the WHOLE corridor.

Nothing here calls the ATTACK drivers.  Definitions: L601's seed
(collatz/theory/g1_tower/L601_tape_infinitude_form/_index.md:104-110) and the ramp lead's
telescope (leads/tschakaloff_ramp_seed_irrationality/_index.md:380-400).
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

BITS = 512
MOD = 1 << BITS
OUT: dict[str, object] = {}
FAILURES: list[str] = []


def check(name: str, ok: bool, detail: object = None) -> None:
    OUT[name] = {"ok": bool(ok), "detail": detail}
    if not ok:
        FAILURES.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  :: {detail}" if detail is not None else ""))


def frac_mod(x: F) -> int:
    """x in Z_2 (odd denominator) reduced mod 2^BITS."""
    assert x.denominator % 2 == 1, f"not a 2-adic integer: {x}"
    return (x.numerator % MOD) * pow(x.denominator % MOD, -1, MOD) % MOD


# --- L601's seed, my own implementation ------------------------------------
def seed_from_word(blocks: list[tuple[int, int]]) -> int:
    """nu(w) mod 2^BITS from the carry recursion C_{N+1} = 3^w_N C_N + w_N 2^N.

    `blocks` is a list of (run, gap) pairs; the word is 1^d0 0^g0 1^d1 0^g1 ...
    Enough blocks must be supplied to push N past BITS.
    """
    carry = 0
    ones = 0
    pos = 0
    for d, g in blocks:
        for _ in range(d):
            carry = (3 * carry + pow(2, pos, MOD)) % MOD
            ones += 1
            pos += 1
        pos += g
        if pos >= BITS + 64:
            break
    assert pos >= BITS, f"word too short: N = {pos}"
    return (-carry * pow(pow(3, ones, MOD), -1, MOD)) % MOD


# --- the telescope, my own implementation ----------------------------------
def seed_from_telescope(blocks: list[tuple[int, int]], terms: int = 60) -> int:
    """nu = -1 - sum_{j>=1} (1 - 2^-g_{j-1}) E_j,  E_j = 2^r_j 3^-A_j."""
    total = F(-1)
    A = 0
    r = 0
    prev_g = None
    for j, (d, g) in enumerate(blocks[:terms]):
        if j >= 1:
            E = F(2) ** r / F(3) ** A
            total -= (1 - F(1, 2 ** prev_g)) * E
        A += d
        r += d + g
        prev_g = g
        if r > BITS + 200:
            break
    return frac_mod(total)


# --- the Tschakaloff series, truncated 2-adically --------------------------
def f_q(q: F, x: F, need: int = BITS + 64) -> F:
    """sum_{n>=0} q^(-n(n+1)/2) x^n, truncated once v_2 of the term exceeds `need`."""
    total = F(0)
    n = 0
    while True:
        term = x ** n / q ** (n * (n + 1) // 2)
        v = _v2(term)
        if v >= need:
            return total
        total += term
        n += 1
        assert n < 200


def _v2(x: F) -> int:
    def v(n: int) -> int:
        if n == 0:
            return 10 ** 9
        n = abs(n)
        return (n & -n).bit_length() - 1
    return v(x.numerator) - v(x.denominator)


print("=" * 78)
print("A1  p = 1: the bridge reproduces R1(a) (2 points)")
print("=" * 78)

# period 1: d_j = d0 + c j, g_j = g0 + h j
for (c, h, d0, g0) in [(30, 1, 1, 1), (5, 2, 3, 2), (7, 3, 2, 5), (2, 1, 4, 1)]:
    blocks = [(d0 + c * j, g0 + h * j) for j in range(60)]
    direct = seed_from_word(blocks)
    tele = seed_from_telescope(blocks)
    q = F(3 ** c, 2 ** (c + h))
    rho = F(2 ** (d0 + g0), 3 ** d0)
    closed = frac_mod(F(-1) - rho * (f_q(q, rho) - F(1, 2 ** g0) * f_q(q, rho / 2 ** h)))
    check(f"A1 (c,h,d0,g0)=({c},{h},{d0},{g0}): word == telescope == R1(a) mod 2^512",
          direct == tele == closed,
          {"word": hex(direct)[:18] + "...", "match": direct == tele == closed})

print()
print("=" * 78)
print("A2  p = 2: the four-point decomposition derived here")
print("=" * 78)
print("Schedule: d_(2i) = D0 + C i, d_(2i+1) = D1 + C i,")
print("          g_(2i) = G0 + H i, g_(2i+1) = G1 + H i.")
print("Derivation:  q' = 3^(2C)/2^(2(C+H)),  sigma = 2^(C+H) 3^(-C) = 1/Q with")
print("Q = 3^C/2^(C+H) (so q' = Q^2),  mu0 = 2^(D0+D1+G0+G1) 3^(-(D0+D1)),")
print("nu0 = 2^(D0+G0) 3^(-D0).  Then, writing g(y) := 1 + y f_(q')(y)")
print("(= f_(q')(q' y), the q-inhomogeneity),")
print("  sum_(i>=1) E_(2i)      = mu0 f_(q')(mu0)")
print("  sum_(i>=0) E_(2i+1)    = nu0 g(mu0 sigma)")
print("  sum_(i>=1) 2^(-g_(2i-1)) E_(2i)   = 2^(H-G1) mu0 2^(-H) f_(q')(mu0 2^(-H))")
print("  sum_(i>=0) 2^(-g_(2i))  E_(2i+1)  = 2^(-G0) nu0 g(mu0 sigma 2^(-H))")
print("so nu = -1 - [ mu0 f(mu0) + nu0 g(mu0 sigma) ]")
print("            + [ 2^(H-G1) mu0 2^(-H) f(mu0 2^(-H)) + 2^(-G0) nu0 g(mu0 sigma 2^(-H)) ],")
print("four points  mu0, mu0 sigma, mu0 2^(-H), mu0 sigma 2^(-H)  at one modulus q'.")
print()

P2_CASES = [
    {"D0": 1, "D1": 2, "G0": 1, "G1": 2, "C": 8, "H": 1},
    {"D0": 3, "D1": 1, "G0": 2, "G1": 1, "C": 5, "H": 2},
    {"D0": 2, "D1": 5, "G0": 3, "G1": 1, "C": 11, "H": 3},
]
points_seen = []
for cs in P2_CASES:
    D0, D1, G0, G1, C, H = (cs["D0"], cs["D1"], cs["G0"], cs["G1"], cs["C"], cs["H"])
    blocks = []
    for i in range(40):
        blocks.append((D0 + C * i, G0 + H * i))
        blocks.append((D1 + C * i, G1 + H * i))
    direct = seed_from_word(blocks)
    tele = seed_from_telescope(blocks, terms=80)

    qp = F(3 ** (2 * C), 2 ** (2 * (C + H)))          # q' = Q^2
    sigma = F(2 ** (C + H), 3 ** C)                   # = 1/Q
    mu0 = F(2 ** (D0 + D1 + G0 + G1), 3 ** (D0 + D1))
    nu0 = F(2 ** (D0 + G0), 3 ** D0)
    half = F(1, 2 ** H)

    def g(y: F) -> F:
        return 1 + y * f_q(qp, y)

    pts = [mu0, mu0 * sigma, mu0 * half, mu0 * sigma * half]
    points_seen.append([str(p) for p in pts])
    closed = (F(-1)
              - (mu0 * f_q(qp, mu0) + nu0 * g(mu0 * sigma))
              + (F(2 ** H, 2 ** G1) * mu0 * half * f_q(qp, mu0 * half)
                 + F(1, 2 ** G0) * nu0 * g(mu0 * sigma * half)))
    check(f"A2 D=({D0},{D1}) G=({G0},{G1}) C={C} H={H}: "
          "word == telescope == 4-point closed form mod 2^512",
          direct == tele == frac_mod(closed),
          {"word": hex(direct)[:18] + "...",
           "telescope_ok": direct == tele,
           "closed_ok": direct == frac_mod(closed)})

# Mutation controls on the four-point identity: drop each of the four terms.
D0, D1, G0, G1, C, H = 1, 2, 1, 2, 8, 1
blocks = []
for i in range(40):
    blocks.append((D0 + C * i, G0 + H * i))
    blocks.append((D1 + C * i, G1 + H * i))
direct = seed_from_word(blocks)
qp = F(3 ** (2 * C), 2 ** (2 * (C + H)))
sigma = F(2 ** (C + H), 3 ** C)
mu0 = F(2 ** (D0 + D1 + G0 + G1), 3 ** (D0 + D1))
nu0 = F(2 ** (D0 + G0), 3 ** D0)
half = F(1, 2 ** H)
g_ = lambda y: 1 + y * f_q(qp, y)
terms = [mu0 * f_q(qp, mu0),
         nu0 * g_(mu0 * sigma),
         -F(2 ** H, 2 ** G1) * mu0 * half * f_q(qp, mu0 * half),
         -F(1, 2 ** G0) * nu0 * g_(mu0 * sigma * half)]
mut = {}
for i in range(4):
    partial = F(-1) - sum(t for j, t in enumerate(terms) if j != i)
    mut[f"drop_term_{i}"] = frac_mod(partial) != direct
# and the inhomogeneity: replace g(y) by y f(y) (drop the +1)
partial = F(-1) - (terms[0] + nu0 * (mu0 * sigma) * f_q(qp, mu0 * sigma)) - terms[2] - terms[3]
mut["drop_q_inhomogeneity_plus_one"] = frac_mod(partial) != direct
# and the wrong modulus: q' = Q instead of Q^2
qwrong = F(3 ** C, 2 ** (C + H))
gw = lambda y: 1 + y * f_q(qwrong, y)
partial = (F(-1) - (mu0 * f_q(qwrong, mu0) + nu0 * gw(mu0 * sigma))
           + (F(2 ** H, 2 ** G1) * mu0 * half * f_q(qwrong, mu0 * half)
              + F(1, 2 ** G0) * nu0 * gw(mu0 * sigma * half)))
mut["wrong_modulus_Q_not_Q2"] = frac_mod(partial) != direct
check("A3 six content-coupled mutations on the four-point identity all fire",
      all(mut.values()), mut)

print()
print("=" * 78)
print("B  The period-graded reach")
print("=" * 78)


# Rochev's T(m) at all s_j = 1, from rochev_perimeter.py's construction.
def S_interval(a: int, b: int, N: int = 3000) -> tuple[F, F]:
    head = sum((F(1, (a * n + b) ** 2) for n in range(N)), F(0))
    tail = F(1, a * (a * N + b))
    return head + tail, head + tail + F(1, (a * N + b) ** 2)


PI2 = (6 * S_interval(1, 1, 20000)[0], 6 * S_interval(1, 1, 20000)[1])


def Z_int(a: int, b: int) -> tuple[F, F]:
    lo, hi = S_interval(a, b)
    return lo / PI2[1], hi / PI2[0]


def log2_3() -> tuple[F, F]:
    def li(x: int, terms: int = 200) -> tuple[F, F]:
        y = F(x - 1, x + 1)
        t = sum((2 * y ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
        return t, t + 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
    l3, l2 = li(3), li(2)
    return l3[0] / l2[1], l3[1] / l2[0]


L23 = log2_3()


def T(m: int) -> tuple[F, F]:
    s = m
    alpha = (F(2 * s) + 1) / (6 * s * s)
    beta = (F(2 * s) + 3) / (6 * (F(s) + 1) ** 2)
    z1, z2 = Z_int(m + 2, s + 1), Z_int(m + 2, s + 2)
    gam = (beta + z1[0] + z2[0], beta + z1[1] + z2[1])
    num = F(2, 3) + alpha
    return num / (F(2, 3) - gam[0]), num / (F(2, 3) - gam[1])


print(f"{'p':>2} {'m=2p':>4} {'T(2p)':>13} {'H/C lower edge':>16} "
      f"{'corridor top':>13}  covered band")
print("-" * 78)
band = []
prev_edge = None
for p in range(1, 9):
    m = 2 * p
    t = T(m)
    # covered iff lambda < T, lambda = C log3/((C+H) log2) = log_2(3)/(1 + H/C)
    #        <=>  H/C > log_2(3)/T - 1
    edge_lo = L23[0] / t[1] - 1
    edge_hi = L23[1] / t[0] - 1
    top = (L23[0] - 1, L23[1] - 1)
    nonempty = edge_hi < top[0]
    band.append({"p": p, "m": m,
                 "T": [float(t[0]), float(t[1])],
                 "H_over_C_lower_edge": [float(edge_lo), float(edge_hi)],
                 "corridor_top": [float(top[0]), float(top[1])],
                 "band_nonempty": nonempty})
    flag = "" if prev_edge is None else (
        " (edge rises)" if edge_lo > prev_edge else " (EDGE DID NOT RISE)")
    prev_edge = edge_hi
    print(f"{p:>2} {m:>4} {float(t[0]):>13.9f} {float(edge_lo):>16.9f} "
          f"{float(top[0]):>13.9f}  {'nonempty' if nonempty else 'EMPTY'}{flag}")
OUT_band = band
check("B1 the lower edge strictly rises with p (reach shrinks monotonically)",
      all(band[i]["H_over_C_lower_edge"][0] > band[i - 1]["H_over_C_lower_edge"][1]
          for i in range(1, len(band))),
      {"edges": [round(b["H_over_C_lower_edge"][0], 9) for b in band]})
check("B2 p = 1 is the only period whose band is the WHOLE corridor "
      "(lower edge <= 0)",
      band[0]["H_over_C_lower_edge"][1] < 0
      and all(b["H_over_C_lower_edge"][0] > 0 for b in band[1:]),
      {"p1_edge": band[0]["H_over_C_lower_edge"],
       "p2_edge": band[1]["H_over_C_lower_edge"]})
check("B3 every band is nonempty (T(m) > 1 always), so the wall is graded, "
      "not a cliff",
      all(b["band_nonempty"] for b in band), None)
# limit: alpha(m) = (2m+1)/(6m^2) -> 0 and gamma(m) = beta(m) + Z(m+2,m+1)
# + Z(m+2,m+2) -> 0 (beta(m) ~ 1/(3m); each Z term is <= a tail of a convergent
# series with spacing m+2), so T(m) -> 1 and the lower edge -> log_2(3) - 1.
far = []
for p in (20, 50, 120):
    t = T(2 * p)
    edge = L23[0] / t[1] - 1
    far.append({"p": p, "T": float(t[0]), "edge": float(edge),
                "top_minus_edge": float(L23[1] - 1 - edge)})
    print(f"     p={p:>4}  T={float(t[0]):.9f}  edge={float(edge):.9f}  "
          f"top-edge={float(L23[1] - 1 - edge):.9f}")
check("B4 T(2p) -> 1 and the lower edge -> the corridor top, so the covered "
      "band shrinks to empty",
      all(far[i]["top_minus_edge"] < far[i - 1]["top_minus_edge"]
          for i in range(1, len(far)))
      and far[-1]["top_minus_edge"] < 0.02,
      {"far": far})

print()
print("=" * 78)
print(f"RESULT: {len(OUT) - len(FAILURES)}/{len(OUT)} checks passed")
if FAILURES:
    print("FAILURES:", FAILURES)
print("=" * 78)

Path(__file__).with_name("period_graded_reach.json").write_text(
    json.dumps({"checks": OUT, "failures": FAILURES, "bands": band,
                "p2_points": points_seen, "mutations": mut},
               indent=2, sort_keys=True) + "\n"
)
raise SystemExit(1 if FAILURES else 0)
