#!/usr/bin/env python3
"""CONVERGE 3.16 new work: the general period-p bridge, verified at p = 1..6.

THEOREM (candidate; derived and machine-verified here).  Let p, C, H >= 1 and
D_0..D_(p-1) >= 1, G_0..G_(p-1) >= 1 be integers, and let v be the parity word
whose j-th block is (d_j, g_j) with

    d_(pi+t) = D_t + C i,      g_(pi+t) = G_t + H i      (i >= 0, 0 <= t < p),

i.e. an eventually-affine (quasi-affine) run/gap schedule of period p.  Put

    q' = 3^(pC) / 2^(p(C+H)),          sigma = 2^(C+H) 3^(-C),
    mu  = 2^(sum_t (D_t+G_t)) 3^(-sum_t D_t),
    kappa_t = 2^(sum_(t'<t)(D_t'+G_t')) 3^(-sum_(t'<t) D_t')    (kappa_0 = 1),
    x_t = mu sigma^t,       w_0 = 2^(H-G_(p-1)),   w_t = 2^(-G_(t-1)) (t >= 1).

Then, in Z_2, L601's seed of v is

    nu(v) = -1
            - [ x_0 f(x_0) + sum_(t=1)^(p-1) kappa_t (1 + x_t f(x_t)) ]
            + [ w_0 x_0 2^-H f(x_0 2^-H)
                + sum_(t=1)^(p-1) w_t kappa_t (1 + x_t 2^-H f(x_t 2^-H)) ],

where f = f_(q') is the Tschakaloff series at modulus q'.  In particular
nu(v) is a Q-rational combination of 1 and the **2p** values
f_(q')(x) at x in {mu sigma^t, mu sigma^t 2^(-H) : 0 <= t < p}, all at the
SINGLE modulus q'.

Derivation (the algebra, so the machine check is a check and not the proof).
With A_j = sum_(k<j) d_k and r_j = sum_(k<j)(d_k+g_k),

    A_(pi+t) = i D + pC i(i-1)/2 + D_(<t) + t C i,
    r_(pi+t) = i M + p(C+H) i(i-1)/2 + M_(<t) + t (C+H) i,

with D = sum_t D_t, M = sum_t (D_t+G_t).  Hence
E_(pi+t) := 2^(r) 3^(-A) = kappa_t (mu sigma^t)^i (q')^(-C(i,2)), and
sum_(i>=0) y^i (q')^(-C(i,2)) = f_(q')(q' y) = 1 + y f_(q')(y) -- the
q-inhomogeneity.  Summing the telescope
nu = -1 - sum_(j>=1)(1 - 2^(-g_(j-1))) E_j class by class, and noting that the
t = 0 class starts at i = 1 while the t >= 1 classes start at i = 0, gives the
display.  The Mersenne weight contributes 2^(-Hi), which sends x_t to
x_t 2^(-H); that is what doubles p into 2p.

CONSEQUENCE (with rochev_perimeter.py).  Rochev 2011 Theorem 1.1 at P(y)=y is
available only for m <= 2 on the whole escape corridor, so only p = 1 is fully
covered; for general p the covered band is H/C > log_2(3)/T(2p) - 1, which rises
monotonically to the corridor top.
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
    assert x.denominator % 2 == 1, f"not a 2-adic integer: {x}"
    return (x.numerator % MOD) * pow(x.denominator % MOD, -1, MOD) % MOD


def v2(x: F) -> int:
    def v(n: int) -> int:
        if n == 0:
            return 10 ** 9
        n = abs(n)
        return (n & -n).bit_length() - 1
    return v(x.numerator) - v(x.denominator)


def seed_from_word(blocks: list[tuple[int, int]]) -> int:
    """L601: C_0=0, C_(N+1)=3^(w_N) C_N + w_N 2^N, nu = lim -C_N 3^(-O_N)."""
    carry = ones = pos = 0
    for d, g in blocks:
        for _ in range(d):
            carry = (3 * carry + pow(2, pos, MOD)) % MOD
            ones += 1
            pos += 1
        pos += g
        if pos >= BITS + 64:
            break
    assert pos >= BITS, f"word too short: N={pos}"
    return (-carry * pow(pow(3, ones, MOD), -1, MOD)) % MOD


def f_q(q: F, x: F, need: int = BITS + 64) -> F:
    total = F(0)
    n = 0
    while True:
        term = x ** n / q ** (n * (n + 1) // 2)
        if v2(term) >= need:
            return total
        total += term
        n += 1
        assert n < 400, "series did not terminate 2-adically"


def blocks_for(p: int, D: list[int], G: list[int], C: int, H: int,
               supers: int = 60) -> list[tuple[int, int]]:
    out = []
    for i in range(supers):
        for t in range(p):
            out.append((D[t] + C * i, G[t] + H * i))
    return out


def closed_form(p: int, D: list[int], G: list[int], C: int, H: int,
                q_override: F | None = None,
                drop: str | None = None) -> F:
    Dtot, Mtot = sum(D), sum(D[t] + G[t] for t in range(p))
    qp = q_override if q_override is not None else F(3 ** (p * C), 2 ** (p * (C + H)))
    sigma = F(2 ** (C + H), 3 ** C)
    mu = F(2 ** Mtot, 3 ** Dtot)
    half = F(1, 2 ** H)

    kappa = []
    for t in range(p):
        kappa.append(F(2 ** sum(D[s] + G[s] for s in range(t)),
                       3 ** sum(D[s] for s in range(t))))
    w = [F(2 ** H, 2 ** G[p - 1])] + [F(1, 2 ** G[t - 1]) for t in range(1, p)]

    def g(y: F) -> F:
        if drop == "plus_one":
            return y * f_q(qp, y)
        return 1 + y * f_q(qp, y)

    x = [mu * sigma ** t for t in range(p)]
    unweighted = x[0] * f_q(qp, x[0]) + sum(kappa[t] * g(x[t]) for t in range(1, p))
    weighted = (w[0] * x[0] * half * f_q(qp, x[0] * half)
                + sum(w[t] * kappa[t] * g(x[t] * half) for t in range(1, p)))
    if drop == "weighted":
        return F(-1) - unweighted
    if drop == "halving":
        weighted = (w[0] * x[0] * f_q(qp, x[0])
                    + sum(w[t] * kappa[t] * g(x[t]) for t in range(1, p)))
    return F(-1) - unweighted + weighted


CASES = [
    (1, [1], [1], 30, 1),
    (1, [3], [2], 5, 2),
    (2, [1, 2], [1, 2], 8, 1),
    (2, [3, 1], [2, 1], 5, 2),
    (3, [1, 2, 1], [1, 1, 2], 6, 1),
    (3, [2, 1, 3], [1, 2, 1], 9, 2),
    (4, [1, 1, 2, 1], [1, 2, 1, 1], 7, 1),
    (5, [1, 2, 1, 1, 2], [2, 1, 1, 2, 1], 8, 1),
    (6, [1, 1, 1, 2, 1, 1], [1, 1, 2, 1, 1, 1], 9, 1),
]

print("=" * 78)
print("G1  the general period-p bridge, p = 1..6, mod 2^512")
print("=" * 78)
rows = []
for (p, D, G, C, H) in CASES:
    blocks = blocks_for(p, D, G, C, H)
    direct = seed_from_word(blocks)
    closed = frac_mod(closed_form(p, D, G, C, H))
    n_pts = 2 * p
    rows.append({"p": p, "D": D, "G": G, "C": C, "H": H, "points": n_pts,
                 "match": direct == closed, "residue": hex(direct)[:20] + "..."})
    check(f"G1 p={p} D={D} G={G} C={C} H={H}: L601 word seed == {n_pts}-point "
          "closed form", direct == closed, {"residue": hex(direct)[:20] + "..."})

print()
print("=" * 78)
print("G2  content-coupled mutation controls (each must break the identity)")
print("=" * 78)
p, D, G, C, H = 3, [1, 2, 1], [1, 1, 2], 6, 1
blocks = blocks_for(p, D, G, C, H)
direct = seed_from_word(blocks)
muts = {
    "drop_the_whole_mersenne_weighted_half":
        frac_mod(closed_form(p, D, G, C, H, drop="weighted")) != direct,
    "drop_the_2^-H_halving_in_the_weighted_half":
        frac_mod(closed_form(p, D, G, C, H, drop="halving")) != direct,
    "drop_the_q_inhomogeneity_plus_one":
        frac_mod(closed_form(p, D, G, C, H, drop="plus_one")) != direct,
    "wrong_modulus_Q_instead_of_Q^p":
        frac_mod(closed_form(p, D, G, C, H,
                             q_override=F(3 ** C, 2 ** (C + H)))) != direct,
    "wrong_modulus_Q^(p+1)":
        frac_mod(closed_form(p, D, G, C, H,
                             q_override=F(3 ** ((p + 1) * C),
                                          2 ** ((p + 1) * (C + H))))) != direct,
}
for k, val in muts.items():
    print(f"  {'fires' if val else 'DID NOT FIRE':<14} {k}")
check("G2 all five mutations fire", all(muts.values()), muts)

print()
print("=" * 78)
print("G3  hypothesis (i) of Theorem 1.1 for the 2p points")
print("=" * 78)
# points are mu sigma^t and mu sigma^t 2^-H, t = 0..p-1.  Ratios are
# sigma^(t-t') and sigma^(t-t') 2^(+-H).  Need: none lies in (q')^Z = Q^(pZ).
# sigma = Q^-1, so sigma^k 2^(e H) in Q^(pn) requires matching 3-adic
# valuations: v_3(sigma^k) = kC, v_3(Q^(pn)) = pnC, so k = pn; with
# |k| <= p-1 that forces k = 0, n = 0, leaving 2^(eH) = 1, i.e. e = 0.
hyp = []
for (p, D, G, C, H) in CASES:
    qp = F(3 ** (p * C), 2 ** (p * (C + H)))
    sigma = F(2 ** (C + H), 3 ** C)
    mu = F(2 ** sum(D[t] + G[t] for t in range(p)), 3 ** sum(D))
    half = F(1, 2 ** H)
    pts = [mu * sigma ** t for t in range(p)] + [mu * sigma ** t * half for t in range(p)]
    ok = True
    for a in range(len(pts)):
        for b in range(len(pts)):
            if a == b:
                continue
            if pts[a] == pts[b]:
                ok = False
            r = pts[a] / pts[b]
            for n in range(-6, 7):
                if r == qp ** n:
                    ok = False
    hyp.append(ok)
check("G3 the 2p points are distinct and no ratio lies in (q')^Z "
      "(|n| <= 6 scan, backed by the 3-adic valuation argument above)",
      all(hyp), {"cases": len(hyp)})

print()
print("=" * 78)
print(f"RESULT: {len(OUT) - len(FAILURES)}/{len(OUT)} checks passed")
if FAILURES:
    print("FAILURES:", FAILURES)
print("=" * 78)

Path(__file__).with_name("general_period_bridge.json").write_text(
    json.dumps({"checks": OUT, "failures": FAILURES, "rows": rows,
                "mutations": muts}, indent=2, sort_keys=True) + "\n"
)
raise SystemExit(1 if FAILURES else 0)
