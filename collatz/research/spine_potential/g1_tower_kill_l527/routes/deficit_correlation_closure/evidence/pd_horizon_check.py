#!/usr/bin/env python3
"""RESOLVE 3.17: the pd decision horizon lemma, exact integer form.

LEMMA (pd decision horizon).  Let y >= 1 be an integer, y + 1 = 2^L H with
H odd.  If k >= 1 and 3 v2(T^k(y)+1) - 2k > 3L (a violation of pd-ness at
offset k), then

    2 * 32^k <= 27^k * H^3.

Proof: 2^a <= T^k(y)+1 (a = v2(T^k(y)+1)), the kernel clock lemma
2^k (T^k(y)+1) <= 3^k (y+1) = 3^k 2^L H, cube, and 3a >= 3L + 2k + 1.

COROLLARY (decision form).  With K*(H) = min{k >= 1 : 2*32^k > 27^k H^3}
(monotone threshold), y is pd  <=>  no violation at any 1 <= k < K*(H).
In particular H = 1 (y = 2^L - 1) gives K* = 1 and y is pd outright.

Checks (my own implementation route -- decision-agreement harness, not a
re-run of any inherited driver):
  A  every violation found anywhere in every orbit prefix satisfies the
     exact certificate 2*32^k <= 27^k H^3;
  B  decision agreement: at every site whose K*-window fits inside the
     available prefix, the K*-window pd decision equals the full-prefix pd
     decision (any disagreement = a violation past K* = the lemma false);
  C  every site with H = 1 has no violation anywhere in the prefix;
  D  window readability: every violation's depth a satisfies
     2^(a+k) <= 2^L H 3^k (the clock bound that makes the word-window
     length explicit).
Census: max violation ratio k*log2(32/27)/(3*log2 H); max horizon usage
(last violation offset)/(K*-1); H=1 site count.

Mutations (content-falsifying; each must exit 1):
  m_certificate_flip   assert 2*32^k > 27^k H^3 at every violation
  m_zero_horizon       replace K*(H) by 1 (asserts every site is pd)
  m_h1_forbidden       assert H = 1 sites are never pd (falsifies
                       corollary (a))
  m_site_count_double  double only the reported site counter; the exact
                       coverage-count assertion must reject it
A modest-shrink horizon mutation (H^2 in place of H^3) was tried and does
NOT fire on this data: the measured horizon usage tops out at ~10.7% of
K*-1, i.e. the certificate carries ~10x slack here.  That is a SLACK
measurement (reported below), not an evidence-gating defect: the law's
content (the <=) is exercised by every violation and by the two firing
controls above.

Stdlib only, exact integers; floats only in REPORTING lines, never in a
decision.  Run:  python pd_horizon_check.py [mutation]
"""

import math
import sys

MUTATIONS = (
    "none",
    "m_certificate_flip",
    "m_zero_horizon",
    "m_h1_forbidden",
    "m_site_count_double",
)
MUT = "none"

SEED_MAX = 8191
PAD = 50          # extra prefix beyond each site's K*-window for the hunt
EXTRA_WITNESS = (6375, 5673, 3831, 9)


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def k_star(H: int) -> int:
    """min{k >= 1 : 2*32^k > 27^k H^3} by exact scan (monotone)."""
    target = H * H * H
    k, p32, p27 = 1, 32, 27
    while 2 * p32 <= p27 * target:
        k += 1
        p32 *= 32
        p27 *= 27
    return k


def orbit_prefix(seed: int, length: int):
    vals = [seed]
    x = seed
    for _ in range(length):
        x = T(x)
        vals.append(x)
    return vals


def fail(law: str, ctx: str) -> None:
    raise AssertionError(f"{law}: {ctx}")


def main() -> int:
    global MUT
    MUT = sys.argv[1] if len(sys.argv) > 1 else "none"
    if MUT not in MUTATIONS:
        print(f"unknown mutation {MUT}")
        return 2
    print(f"mutation = {MUT}")

    sites = 0
    fitted = 0
    h1_sites = 0
    violations = 0
    pd_true = 0
    pd_false = 0
    max_ratio = 0.0
    max_ratio_ctx = None
    max_usage = 0.0
    max_usage_ctx = None
    max_kstar_seen = 0

    seeds = list(range(1, SEED_MAX + 1)) + [s for s in EXTRA_WITNESS
                                            if s > SEED_MAX]
    for seed in seeds:
        # crude prefix budget: enough for every site's window + pad.
        # H <= y+1 <= (seed+1) 3^t/2^t along the prefix; K* <= ~13 log2 H;
        # a flat budget in bit length is safely above it for this range.
        budget = 16 * (seed.bit_length() + 3) + 400
        vals = orbit_prefix(seed, budget)
        depth = [v2(y + 1) for y in vals]
        n = len(vals)
        for t in range(n):
            y = vals[t]
            L = depth[t]
            H = (y + 1) >> L
            sites += 2 if MUT == "m_site_count_double" else 1
            if H == 1:
                h1_sites += 1
            ks = 1 if MUT == "m_zero_horizon" else k_star(H)
            max_kstar_seen = max(max_kstar_seen, ks)
            # full-prefix violation scan (positive finite facts)
            first_viol = None
            last_viol = None
            for k in range(1, n - t):
                if 3 * depth[t + k] - 2 * k > 3 * L:
                    violations += 1
                    # A: the exact certificate
                    cert = 2 * 32**k <= 27**k * H**3
                    if MUT == "m_certificate_flip":
                        cert = not cert
                    if not cert:
                        fail("A/certificate", f"seed={seed} t={t} k={k} H={H}")
                    # C: H = 1 admits no violation
                    if H == 1:
                        fail("C/H1-pd", f"seed={seed} t={t} k={k}")
                    # D: window readability (clock bound on the depth)
                    a = depth[t + k]
                    if 2 ** (a + k) > 2**L * H * 3**k:
                        fail("D/clock-window", f"seed={seed} t={t} k={k}")
                    if first_viol is None:
                        first_viol = k
                    last_viol = k
                    if H > 1:
                        r = (k * math.log2(32 / 27)) / (3 * math.log2(H))
                        if r > max_ratio:
                            max_ratio = r
                            max_ratio_ctx = (seed, t, k, H)
            # B: decision agreement where the K*-window fits
            if n - t > ks + PAD:
                fitted += 1
                win_pd = not (first_viol is not None and first_viol < ks)
                full_pd = first_viol is None
                if win_pd != full_pd:
                    fail("B/decision-agreement",
                         f"seed={seed} t={t} K*={ks} first_viol={first_viol}")
                if full_pd:
                    pd_true += 1
                    if MUT == "m_h1_forbidden" and H == 1:
                        fail("a/H1-never-pd(mutated)", f"seed={seed} t={t}")
                else:
                    pd_false += 1
                    usage = (last_viol or 0) / max(ks - 1, 1)
                    if usage > max_usage:
                        max_usage = usage
                        max_usage_ctx = (seed, t, last_viol, ks, H)

    print(f"seeds swept                = {len(seeds)} (1..{SEED_MAX} + extras)")
    print(f"sites checked              = {sites}")
    print(f"sites with fitted K*-window= {fitted} (pd {pd_true} / non-pd {pd_false})")
    print(f"violations checked (A,C,D) = {violations}")
    print(f"H=1 sites (all pd by (a))  = {h1_sites}")
    print(f"max K* encountered         = {max_kstar_seen}")
    print(f"max ratio k*log2(32/27)/(3 log2 H) = {max_ratio:.6f} at {max_ratio_ctx}")
    print(f"max horizon usage last_viol/(K*-1) = {max_usage:.6f} at {max_usage_ctx}")
    exact_counts = {
        "sites": sites,
        "fitted": fitted,
        "pd_true": pd_true,
        "pd_false": pd_false,
        "violations": violations,
        "h1_sites": h1_sites,
        "max_kstar_seen": max_kstar_seen,
    }
    expected_counts = {
        "sites": 5250639,
        "fitted": 4771448,
        "pd_true": 2464599,
        "pd_false": 2306849,
        "violations": 2675491,
        "h1_sites": 2403962,
        "max_kstar_seen": 265,
    }
    if exact_counts != expected_counts:
        fail("coverage/exact-counts", f"expected={expected_counts}, got={exact_counts}")
    print("PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"FAIL {exc}")
        sys.exit(1)
