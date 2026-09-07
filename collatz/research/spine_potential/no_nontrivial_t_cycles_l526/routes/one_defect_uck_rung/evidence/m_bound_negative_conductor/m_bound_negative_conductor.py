#!/usr/bin/env python3
"""The negative-conductor m-bound (S3): exact check over the census rule.

S2's m-free inequality requires D(C) = 2^(k+h) - 3^k > 0 (the geometric
collapse). This lemma says the complementary regime needs no m-free
statement at all:

  Lemma (m-bound at negative repeated conductor). Fix circuits C = (k, h),
  C' = (k', h') with k, k', h, h' >= 1. If D(C) < 0, then Delta > 0 forces

    (i)  D(C') > 0, and
    (ii) m - 1 <= M(k, h, k', h')
         := max{ j >= 0 : 3^(jk + k') < 2^(j(k+h) + k' + h') },

  and M is FINITE. Hence at Delta > 0 cells the one-defect family with
  D(C) < 0 contains, for each circuit pair, only finitely many m — the
  union over unbounded circuit pairs is not made finite by this lemma.

Proof. Delta > 0 iff 3^K < 2^A iff 3^((m-1)k + k') < 2^((m-1)(k+h) + k'+h'),
which is the j = m-1 membership in M's defining set. (i): the inequality
factors as (2^(k+h)/3^k)^(m-1) * (2^(k'+h')/3^(k')) > 1; D(C) < 0 makes the
first factor < 1 (m >= 2, so the power is >= 1), forcing
2^(k'+h') > 3^(k') i.e. D(C') > 0. Finiteness of M: with q :=
3^k/2^(k+h) > 1 (D(C) < 0), the membership condition reads
q^j < 2^(k'+h')/3^(k'), whose right side is a constant; q^j -> infinity, so
membership fails for all large j and M = max is attained. QED (elementary).

D(C) = 0 is impossible (2^(k+h) = 3^k has no solutions with k >= 1), so
D(C) > 0 / D(C) < 0 is a partition.

Machine check (exact integers, bounded on the command line):
 1. re-derive the census tuple rule for K in [K_min, K_max] (the same rule
    the committed scans consume: m >= 2, k, k' >= 1, K = (m-1)k + k',
    h, h' in [1, floor(log2 3^K)], (k',h') != (k,h), Delta > 0);
 2. for every tuple with D(C) < 0: assert D(C') > 0 and m - 1 <= M
    (M computed by exact integer comparisons, scanned j = 0.. until failure,
    with a proved-safe stopping rule);
 3. tightness: count tuples attaining m - 1 = M (the bound is exact, not
    slack, whenever attained);
 4. control: confirm D(C) < 0 tuples exist at all (the lemma is not vacuous)
    and print the partition sizes.

Exit 0 = RESULT SOUND (zero violations of (i) and (ii)). The receipt run
`--K-min 2 --K-max 40` takes a few minutes (5,705,210 tuples).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def h_cap(K):
    q = 3**K
    cap = q.bit_length() - 1
    if not 2**cap < q < 2 ** (cap + 1):
        raise ValueError("incorrect exact excess cap")
    return cap


def M_exact(k, h, kp, hp):
    """max{ j >= 0 : 3^(jk+k') < 2^(j(k+h)+k'+h') } for D(C) < 0, exactly.

    q = 3^k / 2^(k+h) > 1 multiplies the left ratio each step; once
    membership fails it fails forever (the ratio is monotone in j), so the
    first failure ends the scan.
    """
    if not 3**k > 2 ** (k + h):
        raise ValueError("M_exact requires a negative repeated conductor")
    lhs = 3**kp
    rhs = 2 ** (kp + hp)
    j = 0
    while True:
        if not lhs < rhs:
            return j - 1
        j += 1
        lhs *= 3**k
        rhs *= 2 ** (k + h)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--K-min", type=int, required=True)
    parser.add_argument("--K-max", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    print(
        f"COMMAND_BOUNDS m-bound lemma K={args.K_min}..{args.K_max}; "
        "m>=2,k>=1,kprime>=1,K=(m-1)k+kprime; "
        "h,hprime in [1, floor(log2 3^K)], (kprime,hprime)!=(k,h); "
        "Delta=2^A-3^K>0; checks only the D(C)<0 stratum; "
        "exact integers only"
    )

    tuples = 0
    dc_neg = 0
    dc_pos = 0
    violations = []
    dcp_violations = []
    tight = 0
    max_m_seen = 0

    for K in range(args.K_min, args.K_max + 1):
        cap = h_cap(K)
        threeK = 3**K
        for m in range(2, K + 1):
            for k in range(1, K):
                if (m - 1) * k > K - 1:
                    break
                kp = K - (m - 1) * k
                for h in range(1, cap + 1):
                    DC = 2 ** (k + h) - 3**k
                    if DC == 0:
                        raise ValueError("zero circuit conductor")
                    for hp in range(1, cap + 1):
                        if (kp, hp) == (k, h):
                            continue
                        A = K + (m - 1) * h + hp
                        if 2**A - threeK <= 0:
                            continue
                        tuples += 1
                        if DC > 0:
                            dc_pos += 1
                            continue
                        dc_neg += 1
                        if not 2 ** (kp + hp) - 3**kp > 0:
                            dcp_violations.append([m, k, h, kp, hp, K])
                            continue
                        M = M_exact(k, h, kp, hp)
                        if m - 1 > M:
                            violations.append([m, k, h, kp, hp, K, M])
                        elif m - 1 == M:
                            tight += 1
                        if m > max_m_seen:
                            max_m_seen = m

    print(
        f"PARTITION tuples={tuples} DC_positive={dc_pos} "
        f"DC_negative={dc_neg}"
    )
    print(
        f"LEMMA m_bound_violations={len(violations)} "
        f"DCprime_positivity_violations={len(dcp_violations)} "
        f"tight_at_M={tight} max_m_in_DC_negative_stratum={max_m_seen}"
    )
    verdict = (
        "SOUND"
        if not violations and not dcp_violations and dc_neg > 0
        else "UNSOUND"
    )
    if dc_neg == 0:
        print("NONVACUITY_FAILED the D(C) < 0 stratum is empty on these bounds")
    print(f"RESULT {verdict}")

    args.output.write_text(
        json.dumps(
            {
                "bounds": [args.K_min, args.K_max],
                "tuples": tuples,
                "dc_positive": dc_pos,
                "dc_negative": dc_neg,
                "m_bound_violations": violations[:20],
                "m_bound_violation_count": len(violations),
                "dcprime_positivity_violations": dcp_violations[:20],
                "dcprime_positivity_violation_count": len(dcp_violations),
                "tight_at_M": tight,
                "max_m_in_dc_negative_stratum": max_m_seen,
                "verdict": verdict,
            },
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    print(f"OUTPUT {args.output}")
    return 0 if verdict == "SOUND" else 2


if __name__ == "__main__":
    raise SystemExit(main())
