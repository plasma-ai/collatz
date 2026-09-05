#!/usr/bin/env python3
"""CONVERGE 133.1 -- independent re-derivation of the 68-profile witness family.

The attack's S4 row is computational evidence produced by its own engine.  This
file re-derives the same family from the STATED RULE, with formulas I derived
here rather than copied:

  * block profile (k_j, e_j): k_j ones then e_j zeros, j = 1..m;
  * exact carry identity, derived from S(W) = sum_j 3^{K-j} 2^{q_j}:
        S(W)/3^K = sum_j 2^{pa_j - pk_j*alpha} (1 - (2/3)^{k_j}),
    where pk_j / pa_j are the ones / length totals before block j and
    alpha = log2 3;
  * Delta/3^K = 2^{A - K*alpha} - 1 =: eps, so the real fixed point of the word
    map x -> (3^K x + S(W))/2^A is  x* = (S(W)/3^K)/eps;
  * minimum-order coordinate w = log2(v+1) transported exactly across a block:
        w -> (w + k*alpha - k - e) + log2(1 + (1 - 2^-e) 2^-(w + k*alpha - k - e)),
    whose first summand is the k ones (v+1 |-> 3^k(v+1)/2^k) and whose second is
    the e zeros (v+1 |-> (v+1 + 2^e - 1)/2^e);
  * the tracked strict prefix-drift test Q42*(A - pa) - P42*(K - pk) > 1 in exact
    integers, with P42/Q42 the tracked rational convergent of log2 3.

Profile data is read from the tracked corpus file (read-only input).  Corner
constants are corpus ground, cited not re-proved.
"""

import json
from decimal import Decimal, localcontext
from pathlib import Path

K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
T0 = 11_235_001_691_093_021_257_301
XSTAR = 17_233_559_145_553_948_757_361
Q42 = 127_940_101_513_462_006_853
P42 = 202_780_263_237_295_321_099

PROFILE = Path("collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors/"
               "corner_window/evidence/carry_collapse/profile.json")


def profile_row(blocks, prec):
    """Everything the validity test needs, at Decimal precision `prec`."""
    with localcontext() as ctx:
        ctx.prec = prec
        ln2 = Decimal(2).ln()
        alpha = Decimal(3).ln() / ln2
        eps = ((Decimal(A) - Decimal(K) * alpha) * ln2).exp() - 1
        pk = pa = 0
        carry = Decimal(0)
        strict = []
        for j, (k, e) in enumerate(blocks):
            expo = Decimal(pa) - Decimal(pk) * alpha
            if expo > -Decimal(5 * prec):
                carry += Decimal(2) ** expo * (1 - (Decimal(2) / 3) ** k)
            pk += k
            pa += k + e
            if j + 1 < len(blocks):
                strict.append(Q42 * (A - pa) - P42 * (K - pk) - 1)
        x_star = carry / eps
        w0 = (x_star + 1).ln() / ln2
        w = w0
        margins = []
        for k, e in blocks:
            margins.append(w - k)                       # k_j < log2(y_j + 1)
            base = w + Decimal(k) * alpha - Decimal(k + e)
            w = base + ((1 + (1 - Decimal(2) ** (-e)) * Decimal(2) ** (-base)).ln() / ln2
                        if base < 4 * prec else Decimal(0))
        return {"sum_k": pk, "sum_a": pa, "carry": carry, "x_star": x_star, "min_strict": min(strict),
                "min_margin": min(margins), "closure_bits": abs(w - w0)}


def valid(row, nblocks, agree):
    return (row["sum_k"] == K and row["sum_a"] == A and nblocks == 184 and agree
            and Decimal(T0) < row["x_star"] <= Decimal(XSTAR)
            and row["min_strict"] > 0 and row["min_margin"] > 0
            and row["closure_bits"] < Decimal("1e-150"))


if __name__ == "__main__":
    base = [tuple(map(int, r)) for r in json.loads(PROFILE.read_text())["blocks"]]
    print(f"tracked profile: {len(base)} blocks, first three {base[:3]}", flush=True)
    with localcontext() as ctx:                    # sanity on the convergent used
        ctx.prec = 40
        print("P42/Q42 - log2(3) =",
              f"{Decimal(P42) / Decimal(Q42) - Decimal(3).ln() / Decimal(2).ln():.3E}",
              flush=True)
    good, rows = [], {}
    for t in range(1, 72):
        blocks = [(t, 1), (72 - t, 1)] + base[2:]
        lo = profile_row(blocks, 90)
        hi = profile_row(blocks, 180)
        # two-precision agreement: the O(1) carry to 1e-68 absolute (the
        # quantity both precisions compute accurately) and x* to 1e-40 relative
        # (x* divides by eps ~ 9e-23, which costs ~22 digits).
        agree = (abs(lo["carry"] - hi["carry"]) <= Decimal("1e-68")
                 and abs(lo["x_star"] - hi["x_star"]) / hi["x_star"] <= Decimal("1e-40"))
        if valid(hi, len(blocks), agree):
            good.append(t)
        rows[t] = hi
    print(f"OWN valid t: {len(good)} {good}", flush=True)
    print(f"OWN matches the engine's claim (68, t=4..71): "
          f"{good == list(range(4, 72))}", flush=True)
    for t in (3, 4, 31, 32, 71):
        r = rows[t]
        print(f"  t={t:2d} x*={r['x_star']:.10E} in-window="
              f"{Decimal(T0) < r['x_star'] <= Decimal(XSTAR)} "
              f"min_strict>0={r['min_strict'] > 0} min_margin={r['min_margin']:.6f} "
              f"closure_bits={r['closure_bits']:.2E}", flush=True)
    print("RESULT:", "PASS" if good == list(range(4, 72)) else "FAIL")
    raise SystemExit(0 if good == list(range(4, 72)) else 1)
