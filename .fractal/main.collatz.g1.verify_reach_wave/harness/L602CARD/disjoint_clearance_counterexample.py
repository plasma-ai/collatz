#!/usr/bin/env python3
"""Structurally disjoint exact counterexample to L602 Lemma C.

The author's evidence derives the clearance from the symbolic quadratic
envelope and then compares finite generated schedules.  This verifier instead
constructs one block tape directly from cumulative integer sums, proves its
score sequence is strictly decreasing, and evaluates L577(B)'s clearance by
direct maximization over future anchors.  No floating-point arithmetic or
author implementation is used.
"""

from __future__ import annotations

import argparse


A = 1
C = 2
B = 1
E = 1


def depth(i: int) -> int:
    """The K=1 schedule d_i = A i + B."""

    return A * i + B


def gap(i: int) -> int:
    """The K=1 schedule g_i = C i + E."""

    return C * i + E


def anchor(i: int) -> int:
    """Direct cumulative anchor R_i = sum_{r<i}(d_r+g_r)."""

    return sum(depth(r) + gap(r) for r in range(i))


def score(i: int) -> int:
    """L577 score B_i = 3 d_i - 2 R_i."""

    return 3 * depth(i) - 2 * anchor(i)


def clearance_by_future_scan(i: int, horizon: int = 200) -> int:
    """Direct L577(B) clearance, with a separately checked complete horizon."""

    exit_time = anchor(i) + depth(i)
    return max([0] + [2 * exit_time + score(j) for j in range(i + 1, horizon)])


def check_k2_nonempty_later_set() -> bool:
    """A second counterexample where max_{s'>s} is nonempty.

    Slopes are a=(0,1), c=(2,0), with all intercepts one.  Residue s=0
    has a later same-period residue, so the displayed maximum has no empty-set
    convention in play.
    """

    def k2_block(i: int) -> tuple[int, int]:
        n, s = divmod(i, 2)
        return ((1, 2 * n + 1) if s == 0 else (n + 1, 1))

    def k2_anchor(i: int) -> int:
        return sum(sum(k2_block(r)) for r in range(i))

    def k2_score(i: int) -> int:
        d, _ = k2_block(i)
        return 3 * d - 2 * k2_anchor(i)

    def k2_clearance(i: int, horizon: int = 200) -> int:
        d, _ = k2_block(i)
        exit_time = k2_anchor(i) + d
        return max([0] + [2 * exit_time + k2_score(j)
                          for j in range(i + 1, horizon)])

    rows = []
    for n in range(0, 10):
        i = 2 * n
        # Entire score sequence is strictly decreasing:
        # B_(2n+1)-B_(2n)=-n-4 and
        # B_(2n+2)-B_(2n+1)=-5n-4.
        assert k2_score(i + 1) - k2_score(i) == -n - 4 < 0
        assert k2_score(i + 2) - k2_score(i + 1) == -5 * n - 4 < 0
        q = k2_clearance(i)
        assert q == max(0, 1 - n)
        rows.append((n, k2_anchor(i), k2_score(i), q))

    sigma = -1  # 2p_0 + max(psi_1, max(psi)-2M) = max(-1,-6)
    differences = [k2_clearance(2 * (n + 1)) - k2_clearance(2 * n)
                   for n in range(2, 8)]
    reproduced = all(delta == 0 for delta in differences) and any(
        delta != sigma for delta in differences
    )
    print("second input: K=2, a=(0,1), c=(2,0), b=e=(1,1), residue s=0")
    print("direct K2 rows (n,R_(2n),B_(2n),Q_(2n)):")
    for row in rows:
        print("  " + " ".join(map(str, row)))
    print("K2 claimed sigma*(0)=-1; exact direct law Q_(2n)=max(0,1-n)")
    print(f"K2 late direct Q differences={differences}")
    print(f"K2_REFUTATION_REPRODUCED={reproduced}")
    return reproduced


def main() -> int:
    global A, C, B, E
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=1)
    ap.add_argument("--c", type=int, default=2)
    ap.add_argument("--b", type=int, default=1)
    ap.add_argument("--e", type=int, default=1)
    ap.add_argument("--skip-k2", action="store_true")
    ns = ap.parse_args()
    A, C, B, E = ns.a, ns.c, ns.b, ns.e
    assert A > 0 and C >= 0 and B >= 1 and E >= 1

    # Default exact input: K=1, (a,c,b,e)=(1,2,1,1).
    # Its B_{i+1}-B_i=-6i-1<0, so every anchor is pd and the future maximum
    # is attained at i+1.  The 200-anchor scan is therefore exhaustive for
    # every tested i, not a truncation assumption.
    score_differences = []
    for i in range(0, 40):
        delta = score(i + 1) - score(i)
        assert delta == -2 * (A + C) * i + 3 * A - 2 * B - 2 * E
        assert delta < 0
        score_differences.append(delta)

    observed = []
    for i in range(0, 12):
        q = clearance_by_future_scan(i)
        expected_direct = max(0, 2 * (anchor(i) + depth(i)) + score(i + 1))
        assert q == expected_direct
        observed.append((i, anchor(i), depth(i), score(i), q))

    # Lemma C prints sigma*(0)=3a-2c=-1 for a K=1 schedule.  If its
    # claimed eventual equality Q_i=sigma*i+tau held, consecutive late
    # clearances would differ by sigma=-1.  Direct L577(B) gives Q_i=0 for
    # every i>=4, hence consecutive difference 0.
    sigma_claimed = 3 * A - 2 * C
    late_differences = [
        clearance_by_future_scan(i + 1) - clearance_by_future_scan(i)
        for i in range(5, 11)
    ]
    k1_reproduced = all(delta == 0 for delta in late_differences) and any(
        delta != sigma_claimed for delta in late_differences
    )

    print(f"input: K=1; (a,c,b,e)=({A},{C},{B},{E})")
    print("direct rows (i,R_i,d_i,B_i,Q_i):")
    for row in observed:
        print("  " + " ".join(map(str, row)))
    print(f"claimed sigma*(0)={sigma_claimed}")
    print(f"late direct Q differences={late_differences}")
    print(
        "analytic completeness: B_(i+1)-B_i="
        f"-2(a+c)i+3a-2b-2e is strictly negative from i=0 onward; "
        "max future score is B_(i+1)"
    )
    if (A, C, B, E) == (1, 2, 1, 1):
        print("exact direct law: Q_i=max(0,4-i)")
    print(f"K1_REFUTATION_REPRODUCED={k1_reproduced}")
    k2_reproduced = True if ns.skip_k2 else check_k2_nonempty_later_set()
    refutation_reproduced = k1_reproduced and k2_reproduced
    print(f"REFUTATION_REPRODUCED={refutation_reproduced}")
    return 0 if refutation_reproduced else 1


if __name__ == "__main__":
    raise SystemExit(main())
