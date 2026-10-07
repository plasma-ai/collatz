#!/usr/bin/env python3
"""An entropy budget for both-ends-shallow hop chains — is r = omega(log bitlen)
even possible?

L248's correction corridor (`C(x) = omega(log log x) AND o(log x)`) is open
because the committed chain families realize only `r = Theta(log bitlen(x_1))`.
L248's correction_corridor door says that beating even one correction in the
named band needs both-ends-shallow chains of length omega(log bitlen), and that
nothing is proved either way; L247 holds the all-(n0, r) chain supply only as
its open hypothesis H_Fa.  This script prices that supply question.

The arithmetic that drives it.  A hop from `x` runs `k = bitlen(x) - 1` shortcut
steps.  If `d` of them are odd steps, then

    log2 hop(x) = log2 x + d*log2(3/2) - (k - d) = log2 x + d*L3 - k,

and with `k = bitlen(x) - 1 ~ log2 x` this collapses to the clean law

    bitlen(hop(x)) ~ L3 * d.                                          (*)

So the NEXT bitlen is set by the odd-step COUNT alone, not by the current
bitlen.  A hop that shrinks bitlen by factor `lambda` needs odd-step density
`d/k = lambda/L3`; the typical density is 1/2, which gives `lambda = L3/2 =
0.7925`.  Staying flat (`lambda = 1`) needs density `1/L3 = 0.6309` — a large
deviation, and large deviations cost supply.

The budget.  Among the `2^b` starts of bitlen `b`, the fraction whose hop-word
has density `p` is about `2^(-k(1 - H2(p)))`.  Chaining `r` hops at shrink
factor `lambda` costs the product, while the supply is `2^b`:

    cost(lambda, r, b) = sum_{i<r} (1 - H2(lambda/L3)) * b_i,   b_i = b*lambda^i
                       <= b * (1 - H2(lambda/L3)) / (1 - lambda).

Feasible iff that is at most `b`, i.e. iff `g(lambda) <= 1` where

    g(lambda) = (1 - H2(lambda/L3)) / (1 - lambda).

`g` is 0 at `lambda = L3/2` and diverges at `lambda = 1`, so there is a critical
`lambda*` — and the maximum chain length from bitlen `b` down to a floor `beta`
is `log(b/beta) / log(1/lambda*)`.  That is `Theta(log b)`, NOT `omega(log b)`.

If this budget is right, the corridor's chain half is dead on supply grounds and
the corridor can only be closed by a value-reading atom.  This is a HEURISTIC
BARRIER, not a theorem: it treats successive hop-words as independent and uses
the entropy count as a supply estimate.  It is stated as such.

Rung: computational evidence + heuristic model.  Nothing here is a proof.
"""

from __future__ import annotations

import json
from math import log, log2

L3 = log2(3.0)


def h2(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * log2(p) - (1 - p) * log2(1 - p)


def g(lam: float) -> float:
    """Entropy cost per unit of supply for a chain shrinking at factor lam."""
    if lam >= 1.0:
        return float("inf")
    return (1.0 - h2(lam / L3)) / (1.0 - lam)


def critical_lambda() -> float:
    lo, hi = L3 / 2.0, 0.999999
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if g(mid) <= 1.0:
            lo = mid
        else:
            hi = mid
    return lo


# ---------------------------------------------------------------- empirical

def hop_step_counts(x: int) -> tuple[int, int, int]:
    """Return (k, d, bitlen(hop(x))) for one horizon hop of x."""
    k = x.bit_length() - 1
    d = 0
    y = x
    for _ in range(k):
        if y & 1:
            d += 1
            y = (3 * y + 1) // 2
        else:
            y //= 2
    return k, d, y.bit_length()


def main() -> None:
    lam_star = critical_lambda()
    out: dict[str, object] = {
        "L3": L3,
        "typical_shrink_L3_over_2": L3 / 2.0,
        "flat_requires_density_1_over_L3": 1.0 / L3,
        "cost_per_flat_hop_bits_per_bitlen": 1.0 - h2(1.0 / L3),
        "max_consecutive_flat_hops_at_any_bitlen": 1.0 / (1.0 - h2(1.0 / L3)),
        "critical_lambda_star": lam_star,
        "g_at_lambda_star": g(lam_star),
        "growth_factor_backward_1_over_lambda_star": 1.0 / lam_star,
    }

    # (*) tested directly: does bitlen(hop(x)) track L3*d?
    residuals = []
    x = (1 << 400) | 0b10  # a 401-bit start, == 2 mod 4
    for _ in range(12):
        k, d, b_next = hop_step_counts(x)
        residuals.append({"k": k, "d": d, "d_over_k": d / k,
                          "bitlen_next": b_next, "L3_times_d": L3 * d,
                          "residual": b_next - L3 * d})
        x = x if b_next < 4 else _hop(x)
    out["law_star_check_401bit_start"] = residuals
    out["law_star_max_abs_residual"] = max(abs(r["residual"]) for r in residuals)

    # The observed backward-constructor growth factor, from the committed
    # exhibits' start bitlens on L247/L559 (r = 1,2,3,5,8,12,16).
    bitlens = [85, 131, 199, 445, 1372, 6193, 28836]
    rs = [1, 2, 3, 5, 8, 12, 16]
    factors = [
        (bitlens[i + 1] / bitlens[i]) ** (1.0 / (rs[i + 1] - rs[i]))
        for i in range(len(rs) - 1)
    ]
    out["observed_backward_growth_per_stage"] = factors
    out["observed_backward_growth_mean"] = sum(factors) / len(factors)
    out["observed_lambda_forward"] = [1.0 / f for f in factors]
    out["observed_beats_barrier"] = all(1.0 / f < lam_star for f in factors)

    # Sanity: the barrier must sit between the typical shrink and 1.
    out["barrier_bracketed"] = L3 / 2.0 < lam_star < 1.0

    # What the barrier says about r at realistic scales.
    out["r_max_from_barrier"] = {
        f"bitlen={b}, floor=60": log(b / 60.0) / log(1.0 / lam_star)
        for b in (1000, 10**4, 10**6, 10**12, 10**60)
    }
    out["VERDICT"] = (
        "Chain length is Theta(log bitlen) under this budget, with the best "
        "possible constant 1/log(1/lambda*); omega(log bitlen) is NOT "
        "reachable at any shrink schedule. Heuristic barrier, not a theorem."
    )
    print(json.dumps(out, indent=2))


def _hop(x: int) -> int:
    k = x.bit_length() - 1
    for _ in range(k):
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return x


if __name__ == "__main__":
    main()
