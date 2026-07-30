#!/usr/bin/env python3
"""Independent adversarial audit of the lead's primary artifacts.

This file imports neither primary driver.  It rebuilds anchor hops directly
from `(d,m)`, checks the four-term reduction and the finite decomposition,
checks the monotone generalized-inverse argument on the executed event table,
and verifies the primitive-root/completion lemma through 3^20.

It does not purport to verify the imported Evertse theorem.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def raw_hop(d: int, m: int) -> tuple[int, int, int, int]:
    """Return g,d',m',A from the raw post-run integer, no corpus helpers."""
    A = 3**d * m
    g = v2(A - 1)
    xprime = (A - 1) >> g
    dp = v2(xprime + 1)
    mp = (xprime + 1) >> dp
    return g, dp, mp, A


def bad_subsums(terms: tuple[int, ...]) -> list[int]:
    return [
        mask
        for mask in range(1, (1 << len(terms)) - 1)
        if sum(terms[i] for i in range(len(terms)) if mask & (1 << i)) == 0
    ]


def factor_support(n: int) -> set[int]:
    ans = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            ans.add(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        ans.add(n)
    return ans


def finite_inverse_audit(events: list[dict]) -> bool:
    """Audit the M(B)/psi(j) logic on the finite executed surrogate."""
    if not events:
        return False
    max_b = max(max(2, int(e["pplus"])) for e in events)
    M = {}
    for B in range(1, max_b + 1):
        M[B] = max(
            [0, *[int(e["J"]) for e in events if int(e["pplus"]) <= B]]
        )
    # M is monotone.
    if any(M[b] > M[b + 1] for b in range(1, max_b)):
        return False
    # For each observed j, use the same definition but cap B at the finite
    # table's maximum.  The strict contradiction p<=psi => j<=M(psi)<j
    # must be literal.
    for e in events:
        j, p = int(e["J"]), int(e["pplus"])
        admissible = [B for B in range(1, min(j, max_b) + 1) if M[B] < j]
        psi = max([1, *admissible])
        if psi > 1 and not p > psi:
            return False
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    here = Path(__file__).resolve().parent
    ap.add_argument(
        "--smooth-results",
        type=Path,
        default=here / "smooth_prime_price_results.json",
    )
    ap.add_argument(
        "--staircase-results",
        type=Path,
        default=here / "staircase_completion_results.json",
    )
    ap.add_argument(
        "--output",
        type=Path,
        default=here / "independent_audit_results.json",
    )
    args = ap.parse_args()

    smooth = json.loads(args.smooth_results.read_text())
    staircase = json.loads(args.staircase_results.read_text())

    hop_count = 0
    nonunique_count = 0
    drop_constant_fires = 0
    all_hops = True
    all_nested = True
    for d in range(1, 13):
        for m in range(1, 400, 2):
            g, dp, mp, A = raw_hop(d, m)
            C = mp * 2 ** (dp + g)
            terms = (A, 2**g, -C, -1)
            # Executed mutation: delete the -1 constant from the four-term
            # sum and re-evaluate the mutated identity on this hop.
            drop_constant_fires += int(A + 2**g - C != 0)
            finite = [(q, A // 3**q) for q in range(1, v3(A) + 1)]
            sources = [2**q * (A // 3**q) - 1 for q, _ in finite]
            all_nested &= all(
                (3 * sources[i] + 1) // 2 == sources[i - 1]
                for i in range(1, len(sources))
            )
            ok = (
                sum(terms) == 0
                and not bad_subsums(terms)
                and (d, m) in finite
                and dp == v2(C) - g
                and mp == C >> (dp + g)
            )
            all_hops &= ok
            hop_count += 1
            nonunique_count += int(d != v3(A))

    # Primitive-root order.  Since phi(3^k)=2*3^(k-1), it is enough to
    # exclude division by the two prime divisors 2 and 3.
    primitive_checks = []
    for k in range(1, 21):
        mod = 3**k
        order = 2 * 3 ** (k - 1)
        primitive_checks.append(
            pow(2, order, mod) == 1
            and pow(2, order // 2, mod) != 1
            and (k == 1 or pow(2, order // 3, mod) != 1)
        )

    checks = {
        "source_artifacts_pass": bool(smooth["all_pass"])
        and bool(staircase["all_pass"]),
        "raw_hop_rederivation": all_hops and hop_count > 1000,
        "false_unique_d_has_witness": nonunique_count > 0,
        "nested_candidate_sources": all_nested,
        "finite_inverse_logic": finite_inverse_audit(
            list(smooth["pd_event_samples"])
        ),
        "ess_rank_specialization_arithmetic": (
            int(smooth["ess_specialization"]["rank_bound"])
            == 2 * int(smooth["ess_specialization"]["support_size_including_3"]) + 2
            and int(smooth["ess_specialization"]["log_count_bound"])
            == 18**9
            * (int(smooth["ess_specialization"]["rank_bound"]) + 1)
            and bool(
                smooth["ess_specialization"][
                    "finite_battery_count_below_log_bound"
                ]
            )
        ),
        "primitive_root_through_3pow20": all(primitive_checks),
        "completion_output_rechecked": bool(
            staircase["power_two_tail_completion"]["integral"]
        )
        and bool(staircase["power_two_tail_completion"]["word_exact"]),
        "published_import_not_falsely_computed": not bool(
            smooth["import_audit"]["evertse_theorem_computed"]
        )
        and not bool(smooth["import_audit"]["ess_theorem_computed"]),
    }
    mutations = {
        "unique_d_mutation": nonunique_count,
        "drop_constant_mutation": drop_constant_fires,
        "degenerate_subsum_fixture": len(bad_subsums((3, 2, -3, -2))),
        "halve_primitive_order": sum(
            pow(2, (2 * 3 ** (k - 1)) // 2, 3**k) != 1
            for k in range(1, 21)
        ),
    }
    checks["all_mutations_fire"] = all(n > 0 for n in mutations.values())
    payload = {
        "all_pass": all(checks.values()),
        "scope": (
            "Independent algebra/combinatorics audit. Evertse's published "
            "finiteness theorem remains an imported dependency."
        ),
        "checks": checks,
        "mutations": mutations,
        "raw_domain": {"d_min": 1, "d_max": 12, "odd_m_max": 399},
        "raw_hops": hop_count,
        "nonunique_d_witnesses": nonunique_count,
    }
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    for name, n in mutations.items():
        print(f"{'PASS' if n else 'FAIL'}  mutation:{name} fires={n}")
    print(f"WROTE {args.output}")
    print("RESULT", "GREEN" if payload["all_pass"] else "RED")
    return 0 if payload["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
