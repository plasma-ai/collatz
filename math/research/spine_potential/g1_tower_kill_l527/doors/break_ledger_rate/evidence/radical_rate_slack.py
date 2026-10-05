#!/usr/bin/env python3
"""The radical currency's rate-class slackness, in exact log-scale arithmetic.

Prints the ESS census demand on the first-occurrence union radical against
the only available upper envelope for the same quantity (mantissa sizes,
floored by L580(a) at M = 1), and machine-checks the slackness claims of the
door's radical-currency obstruction record:

* demand < envelope at every displayed grid point (log10 comparison);
* the crossover inequality (ln N/18^9 - 3)/2 > N has no solution N >= 1
  (checked densely on [1, 10^6] and on a log-spaced sweep to 10^300);
* the inversion demonstration: the ESS exponential count bound permits
  N = 10^12 events at s ~ 1 distinct primes, while a polynomial count bound
  would already force s to grow.

Nothing here is imported from the lead's battery artifacts.
"""
import math

C = 18**9
L3 = math.log2(3)


def demand_bits(lnN: float) -> float:
    """log2-scale lower bound on R_N from the ESS census demand display."""
    return L3 * max(1.0, (lnN / C - 3.0) / 2.0)


checks = {}

print(f"18^9 = {C}")
print(f"onset: census gives s_N >= 1 only for ln N > 3*18^9 = {3*C}")
print(f"       i.e. N > exp({3*C}) ~ 10^{3*C/math.log(10):.4g}")
print()
print(f"{'ln N':>16} {'demand (bits)':>16} {'envelope (bits)':>24} {'demand/envelope':>18}")
grid_ok = True
for lnN in [math.log(10**6), math.log(10**100), 3.0 * C, 6.0 * C, 10.0**13, 10.0**20]:
    d = demand_bits(lnN)
    e_log10 = math.log10(L3) + lnN / math.log(10)
    ratio_log10 = math.log10(d) - e_log10
    grid_ok &= math.log10(d) < e_log10
    print(f"{lnN:16.6g} {d:16.6g} {'10^' + format(e_log10, '.6g'):>24} "
          f"{'10^' + format(ratio_log10, '.6g'):>18}")
checks["demand_below_envelope_on_grid"] = grid_ok
print()
print("no crossover: demand grows like ln N / (2*18^9), envelope like N.")
print("solve demand > envelope:  (ln N/18^9 - 3)/2 > N  has no solution N >= 1")
print("  (LHS < ln N / 4e11, RHS = N; LHS < RHS for every N >= 1).")
# Machine face of the no-crossover claim.  ln N < N for every N >= 1, and
# 2*18^9 > 1, so (ln N/C - 3)/2 < N always; check it anyway on a dense small
# sweep and a log-spaced large sweep.
checks["no_crossover_dense_sweep"] = all(
    (math.log(n) / C - 3.0) / 2.0 < n for n in range(1, 10**6 + 1, 997)
)
checks["no_crossover_log_sweep"] = all(
    (k * math.log(10) / C - 3.0) / 2.0 < 10.0**min(k, 300)
    for k in range(0, 301)
)
checks["ln_below_identity_on_sweep"] = all(
    math.log(n) < n for n in range(1, 10**6 + 1, 997)
)
print()
# What a successor would need: invert a count bound f(s) >= N for s >= eps*N.
print("inversion of a generic count bound f(s) >= N:")
inversion = {}
for name, f in [
    ("ESS exponential  exp(18^9(2s+3))", lambda s: C * (2 * s + 3)),
    ("hypothetical poly  s^10", lambda s: 10 * math.log(max(s, 2))),
]:
    # s needed to permit N = 10^12 events
    lnN = math.log(10**12)
    s = 1
    while f(s) < lnN:
        s *= 2
    inversion[name] = s
    print(f"  {name}: N = 10^12 events permitted with s ~ {s} distinct primes")
checks["ess_permits_ten_pow_12_at_s_1"] = (
    inversion["ESS exponential  exp(18^9(2s+3))"] == 1
)
checks["poly_bound_forces_s_growth"] = (
    inversion["hypothetical poly  s^10"] > 1
)
print("  => only a POLYNOMIAL count bound yields s = Omega(N^delta); the")
print("     S-unit solution-count literature gives exponential-in-rank bounds")
print("     and superpolynomial-in-s lower-bound constructions exist for the")
print("     two-term case (Erdos-Stewart-Tijdeman lineage; PRIMARY-SOURCE")
print("     CHECK OWED, flagged, not asserted).")
print()
for name, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
print("RESULT", "GREEN" if all(checks.values()) else "RED")
raise SystemExit(0 if all(checks.values()) else 1)
