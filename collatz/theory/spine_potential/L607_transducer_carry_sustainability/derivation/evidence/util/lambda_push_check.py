#!/usr/bin/env python3
"""RESOLVE 123.5 — the lambda-push thresholds, certified fresh.

Closes the named intake debt (ATTACK and CONVERGE both declared it NOT RUN):
re-certify, in exact rational arithmetic, the N24 occupancy-bootstrap
induction at the pushed sparsity factors

    lambda' = 497/500   and   lambda'' = 993/1000,

finding the least induction base K2 at which one full 50-period closes
(the same four-piece closure as the filed leg
`leads/transducer_carry_sustainability/evidence/util/occupancy_bootstrap_check.py`,
whose structure this script re-implements with lambda as a parameter), plus
the exact least integer exponents for the resulting occupation exponents
eta = log(1/lambda)/log(3/2).

The dead-predecessor radio claimed (497/500, 4087, eta > 1/68) and
(993/1000, 5209, eta > 1/58). Verified outcome at this seat: the least K2
for 497/500 is 4088 (the radio's 4087 is REFUTED, off by one — pinned by the
`radio_4087` mutation); 5209 and both eta exponents are CONFIRMED.

Positive control: the same fresh code at the filed lambda = 199/200 must
find K2 = 4078 (the filed leg's value).

All searches bounded up front: K2 search capped at SEARCH_CAP = 20000.
"""

import json
import subprocess
import sys
from fractions import Fraction

R = Fraction(3, 2)
Q = Fraction(197, 100)
K0 = 4000  # threshold at which N23* (V_k < s_k/k^2) is certified
SEARCH_CAP = 20000

# boundary sequence n_1 = 1, n_{k+1} = ceil(3 n_k / 2); s_k = n_{k+1} - n_k
NS = [0, 1]
for _ in range(45000):
    NS.append((3 * NS[-1] + 1) // 2)


def kprime(k):
    """Exact class bound: every value < L_k lies in a class j <= kprime(k)."""
    return -((-49 * (k - 1)) // 50) + 4


def step_ok(k, k2, lam, rl, geo):
    """The four-piece closure at induction step k with base k2, factor lam."""
    s = -((-k) // 2)  # ceil(k/2)
    kp = kprime(k)
    a = NS[min(K0, kp + 1)] - 1  # crude tier on [1, min(K0,k')]
    b_top = min(kp, k2 - 1)  # N23* tier on [K0, min(k',K2-1)]
    b = Fraction(NS[b_top + 1] - NS[K0], K0 * K0) if b_top >= K0 else Fraction(0)
    c = Fraction(4, 3) * geo * rl**kp if kp >= k2 else Fraction(0)  # induction tier
    budget = R ** (k - 1) / 2 * lam**k  # s_k lam^k with s_k >= r^(k-1)/2
    pieces = [
        2 * R ** (k - 1) * Fraction(197, 200) ** s,  # no-dip residue term
        Q**s,  # no-dip word term
        Fraction(k) * (a + b),  # dip: the two static tiers
        Fraction(k) * c,  # dip: the induction tier
    ]
    return all(p * 4 < budget for p in pieces)


def least_k2(lam):
    """Least base K2 in (K0, SEARCH_CAP] closing one full 50-period, or None."""
    rl = R * lam
    if rl <= 1:
        return None
    geo = rl / (rl - 1)
    for cand in range(K0 + 1, SEARCH_CAP + 1):
        if all(step_ok(k, cand, lam, rl, geo) for k in range(cand, cand + 50)):
            return cand
    return None


def period_monotone(lam, k2):
    """Every piece's 50-step growth factor < the budget's (r lam)^50,
    checked at k in {k2, k2+25, k2+49} (k-dependence is the (k+50)/k factor,
    decreasing in k, so the base period's start is the worst case)."""
    rl = R * lam
    ok = True
    for k in (k2, k2 + 25, k2 + 49):
        budget_ratio = rl**50
        p1 = Fraction(197, 200) ** 25 * R**50
        p2 = Q**25
        p3 = Fraction(k + 50, k)
        p4 = rl**49 * Fraction(k + 50, k)
        ok &= all(x < budget_ratio for x in (p1, p2, p3, p4))
    return ok


def spot_far(lam, k2):
    rl = R * lam
    geo = rl / (rl - 1)
    return all(
        step_ok(k, k2, lam, rl, geo)
        for k in (k2 + 100, k2 + 1000, k2 + 5000, 2 * k2)
    )


def eta_pair(num, den, e):
    """(num/den)^e > 3/2 AND (num/den)^(e-1) < 3/2, bare integer comparisons."""
    hi = 2 * num**e > 3 * den**e
    lo = 2 * num ** (e - 1) < 3 * den ** (e - 1)
    return hi and lo


def build(claim_k2_mid=4088, claim_k2_low=5209, e_mid=68, e_low=58):
    """Compute every predicate; booleans computed, never hardcoded."""
    preds = {}
    det = {}

    lam_mid = Fraction(497, 500)
    lam_low = Fraction(993, 1000)
    lam_filed = Fraction(199, 200)

    # LP0: the no-dip cap lambda^2 > 197/200 holds for both pushed factors
    preds["LP0_NO_DIP_CAP"] = (lam_mid**2 > Fraction(197, 200)) and (
        lam_low**2 > Fraction(197, 200)
    )

    # LP1: positive control — fresh code reproduces the filed K2 = 4078
    k2_filed = least_k2(lam_filed)
    det["k2_filed"] = k2_filed
    preds["LP1_POSITIVE_CONTROL_4078"] = k2_filed == 4078

    # LP2: lambda' = 497/500
    k2_mid = least_k2(lam_mid)
    det["k2_mid"] = k2_mid
    preds["LP2_MID_PERIOD_CLOSES"] = k2_mid is not None
    preds["LP2_MID_LEAST_K2_4088"] = k2_mid == claim_k2_mid
    preds["LP2_MID_MONOTONE"] = bool(k2_mid) and period_monotone(lam_mid, k2_mid)
    preds["LP2_MID_SPOT_FAR"] = bool(k2_mid) and spot_far(lam_mid, k2_mid)

    # LP3: lambda'' = 993/1000
    k2_low = least_k2(lam_low)
    det["k2_low"] = k2_low
    preds["LP3_LOW_PERIOD_CLOSES"] = k2_low is not None
    preds["LP3_LOW_LEAST_K2_5209"] = k2_low == claim_k2_low
    preds["LP3_LOW_MONOTONE"] = bool(k2_low) and period_monotone(lam_low, k2_low)
    preds["LP3_LOW_SPOT_FAR"] = bool(k2_low) and spot_far(lam_low, k2_low)

    # LP4: exact least exponents — eta' > 1/68 sharp, eta'' > 1/58 sharp
    preds["LP4_ETA_MID_SHARP"] = eta_pair(500, 497, e_mid)
    preds["LP4_ETA_LOW_SHARP"] = eta_pair(1000, 993, e_low)

    return preds, det


MUTATIONS = [
    # lambda = 99/100 violates the no-dip cap (0.9801 < 0.985): the rebuilt
    # induction can close no period at any base — the closure search is real.
    ("lambda_99_100", "LP3_LOW_PERIOD_CLOSES"),
    # exponent 67 for lambda' = 497/500: (500/497)^67 < 3/2, so claiming
    # eta' > 1/67 must fail the sharpness predicate.
    ("eta_mid_67", "LP4_ETA_MID_SHARP"),
    # the dead-predecessor radio claimed K2' = 4087; the computed least K2
    # is 4088, so asserting the radio's number must fail the pin predicate.
    ("radio_4087", "LP2_MID_LEAST_K2_4088"),
]


def main():
    if "--mutate" in sys.argv:
        which = sys.argv[sys.argv.index("--mutate") + 1]
        if which == "lambda_99_100":
            preds = {}
            lam = Fraction(99, 100)
            k2 = least_k2(lam)
            preds["LP3_LOW_PERIOD_CLOSES"] = k2 is not None
        elif which == "eta_mid_67":
            preds, _ = build(e_mid=67)
        elif which == "radio_4087":
            preds, _ = build(claim_k2_mid=4087)
        else:
            raise SystemExit(f"unknown mutation {which}")
        failed = [k for k, v in preds.items() if not v]
        print(json.dumps({"mutation": which, "failed": failed}))
        return 1 if failed else 0

    preds, det = build()
    receipts = []
    for name, target in MUTATIONS:
        r = subprocess.run(
            [sys.executable, __file__, "--mutate", name],
            capture_output=True,
            text=True,
            timeout=3600,
        )
        try:
            out = json.loads(r.stdout.strip().splitlines()[-1])
        except Exception:
            out = {"failed": []}
        fired = r.returncode != 0 and target in out.get("failed", [])
        receipts.append(
            {
                "mutation": name,
                "named_predicate": target,
                "fired": fired,
                "returncode": r.returncode,
            }
        )

    failed = [k for k, v in preds.items() if not v]
    missed = [m["mutation"] for m in receipts if not m["fired"]]
    result = {
        "predicates": preds,
        "details": det,
        "mutation_receipts": receipts,
        "failed": failed,
        "mutations_missed": missed,
        "predicate_count": len(preds),
    }
    with open("lambda_push_result.json", "w") as f:
        json.dump(result, f, indent=1)
    status = "PASS" if not failed and not missed else "FAIL"
    print(json.dumps({"failed": failed, "mutations_missed": missed,
                      "details": det, "status": status}))
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
