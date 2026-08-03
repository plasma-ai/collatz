#!/usr/bin/env python3
"""CONVERGE 1.19 new work: sharpness of the constant mu in THEOREM.md (2).

THEOREM.md's inequality (2) reads

    x_n + 1 >= 2^L (2/3)^q >= 2^L (2/3)^s > mu^L,   mu = 2(2/3)^{3/2} = sqrt(32/27),

where the last step spends the pd/tail-max constraint 3L > 2s and then q <= s.
The proof never uses the run structure INSIDE the window [n,t).  This driver
settles whether that unused structure improves mu.  It does not: the structure
does force every window run to be short (<= (3L-2)/5) and it does force a run
cascade, but the cascade saturates q/L -> 3/2, so mu is already sharp.

Objects (all combinatorial -- words and scores, no integer orbit is claimed):

  d_k(w)  run of ones starting at k, 0 at a zero
  a_k(w)  3 d_k - 2k
  admissible pinch configuration of depth L:  a zero n, a time t > n with
          d_t = L and a_t = max{a_j : j >= n}   (THEOREM E's selection rule)
  s = t - n,  q = #{j in [n,t) : w_j = 1}

What is checked, exactly, with Python integers only:

  L1  t is necessarily a run start (w_{t-1} = 0)                    [proved]
  L2  every run start p in [n,t) has d_p <= (3L-2)/5                [proved]
  P   3L > 2s, hence q <= s < 3L/2                                  [THEOREM.md]
  S   the extremal cascade family attains q/L -> 3/2, so
      (2^L (2/3)^q)^{1/L} -> mu and mu cannot be improved by
      window-structure counting alone.

For each L the driver BUILDS the cascade word, then verifies admissibility
directly from the definitions (recomputing d and a on the built word and
checking the tail-max property by brute force), so the construction is not
trusted -- it is audited.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


# --------------------------------------------------------------- primitives

def depths(word: list[int]) -> list[int]:
    """d_k for every k: length of the run of ones starting at k."""
    d = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        d[k] = run
    return d


def scores(word: list[int]) -> list[int]:
    return [3 * dk - 2 * k for k, dk in enumerate(depths(word))]


# ------------------------------------------------- the extremal cascade word

def cascade(L: int) -> dict:
    """Greedy-maximal run cascade in the window, built backward from t.

    Packing is tightest-legal: exactly one zero after each window run, and the
    zero n sits immediately before the first run.  With tau_i = t - p_i and
    tau_{i+1} = tau_i - D_i - 1, the score constraint a_{p_i} <= a_t reads
    3 D_i <= 3L - 2 tau_i, i.e.

        D_i <= (3L - 2 tau_{i+1} - 2) / 5,        tau_{r+1} := 0.
    """
    lengths: list[int] = []          # innermost (nearest t) first
    tau_next = 0
    while True:
        D = (3 * L - 2 * tau_next - 2) // 5
        if D < 1:
            break
        lengths.append(D)
        tau_next = tau_next + D + 1
    tau_1 = tau_next                 # distance from t back to the first run start
    runs = list(reversed(lengths))   # forward order

    # Build the word: 0 (=n) then each run followed by one zero, then 1^L, then zeros.
    word = [0]
    for D in runs:
        word += [1] * D + [0]
    t = len(word)
    word += [1] * L + [0] * (2 * L + 10)

    n = 0
    s = t - n
    q = sum(word[n:t])
    assert s == tau_1 + 1, (s, tau_1)
    return {"L": L, "t": t, "n": n, "s": s, "q": q,
            "runs_forward": runs, "word": word}


def audit(c: dict) -> dict:
    """Verify admissibility and the two lemmas from the definitions themselves."""
    word, L, n, t, s, q = (c["word"], c["L"], c["n"], c["t"], c["s"], c["q"])
    d = depths(word)
    a = scores(word)

    # the configuration is what it claims to be
    assert word[n] == 0, "n must be a zero"
    assert d[t] == L, (d[t], L)
    assert t > n
    assert s == t - n and q == sum(word[n:t])

    # t attains the tail maximum over [n, inf): brute force on the built prefix,
    # plus the tail is all zeros so a_j = -2j < a_t there.
    tail_max = max(a[n:])
    assert a[t] == tail_max, (a[t], tail_max)
    assert all(a[j] <= a[t] for j in range(n, len(word)))

    # L1: t is a run start
    l1 = word[t - 1] == 0
    # L2: every window run start has depth <= (3L-2)/5
    window_run_starts = [p for p in range(n, t) if word[p] == 1 and (p == 0 or word[p - 1] == 0)]
    cap = Fraction(3 * L - 2, 5)
    l2 = all(Fraction(d[p]) <= cap for p in window_run_starts)
    # P: the theorem's own constraint
    p_ok = 3 * L > 2 * s
    # n is not pd (which is what forces t != n in THEOREM.md step 2)
    n_not_pd = a[n] < a[t]

    return {
        "L1_t_is_run_start": l1,
        "L2_all_window_runs_short": l2,
        "L2_cap_3L_minus_2_over_5": str(cap),
        "L2_longest_window_run": max([d[p] for p in window_run_starts], default=0),
        "P_3L_gt_2s": p_ok,
        "n_not_pd": n_not_pd,
        "num_window_runs": len(window_run_starts),
        "q_over_L": str(Fraction(q, L)),
        "s_over_L": str(Fraction(s, L)),
        "three_halves_minus_q_over_L": str(Fraction(3, 2) - Fraction(q, L)),
    }


# ------------------------------------------------------------------- driver

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?",
                        default=str(HERE / "mu_sharpness_report.json"))
    args = parser.parse_args()
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)

    # mu = 2(2/3)^{3/2} = sqrt(32/27); compare exactly via mu^2 = 32/27.
    mu_squared = Fraction(32, 27)
    assert mu_squared > 1                      # 32 > 27
    assert Fraction(3, 1) ** 3 < Fraction(2, 1) ** 5   # the same certificate

    rows = []
    for L in [10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000]:
        c = cascade(L)
        aud = audit(c)
        # the quantity (2)'s last step throws away: 2^L (2/3)^q, compared to mu^L.
        # Both sides are compared by their exact SQUARES to keep mu rational:
        #   (2^L (2/3)^q)^2  vs  (mu^L)^2 = (32/27)^L
        lhs_sq = (Fraction(2) ** L * Fraction(2, 3) ** c["q"]) ** 2
        rhs_sq = mu_squared ** L
        rows.append({
            "L": L, "s": c["s"], "q": c["q"],
            "num_runs": aud["num_window_runs"],
            "longest_window_run": aud["L2_longest_window_run"],
            "q_over_L": aud["q_over_L"],
            "three_halves_minus_q_over_L": aud["three_halves_minus_q_over_L"],
            "deficit_3L_minus_2q": 3 * L - 2 * c["q"],
            "bound_exceeds_mu_L": lhs_sq > rhs_sq,
            "floor_log2_bound_over_mu_L": None,
            "admissible": all([aud["L1_t_is_run_start"], aud["L2_all_window_runs_short"],
                               aud["P_3L_gt_2s"], aud["n_not_pd"]]),
            "L1_t_is_run_start": aud["L1_t_is_run_start"],
            "L2_all_window_runs_short": aud["L2_all_window_runs_short"],
        })

    # sharpness: q/L increases to 3/2 and the deficit 3L-2q grows only like log L
    q_over_L = [Fraction(r["q"], r["L"]) for r in rows]
    increasing = all(x < y for x, y in zip(q_over_L, q_over_L[1:]))
    below = all(x < Fraction(3, 2) for x in q_over_L)
    # deficit 3L - 2q  =  2(number of runs) + 2 + (rounding), i.e. O(log L)
    deficits = [r["deficit_3L_minus_2q"] for r in rows]
    runs_counts = [r["num_runs"] for r in rows]
    logarithmic = all(dd <= 40 * (1 + rc) for dd, rc in zip(deficits, runs_counts))

    assert all(r["admissible"] for r in rows)
    assert increasing and below
    assert logarithmic
    assert all(r["bound_exceeds_mu_L"] for r in rows)   # (2) is never violated

    report = {
        "scope": ("exact combinatorial audit: every claim is about words and their "
                  "pd scores; no integer orbit and no realizer is asserted"),
        "arithmetic": "Python integers and fractions.Fraction only",
        "lemmas_checked_on_every_built_word": {
            "L1": "t is a run start (w_{t-1}=0)",
            "L2": "every run start in [n,t) has depth <= (3L-2)/5",
            "P": "3L > 2s (THEOREM.md (1)), hence q <= s < 3L/2",
        },
        "sign_certificates": {
            "mu_gt_1__32_gt_27": mu_squared > 1,
            "3_cubed_lt_2_fifth": pow(3, 3) < pow(2, 5),
        },
        "rows": rows,
        "sharpness": {
            "q_over_L_strictly_increasing": increasing,
            "q_over_L_always_below_three_halves": below,
            "deficit_3L_minus_2q_is_O_log_L": logarithmic,
            "largest_q_over_L_attained": str(max(q_over_L)),
            "verdict": ("the cascade attains q/L -> 3/2 with only a logarithmic "
                        "deficit, so (2^L(2/3)^q)^{1/L} -> mu: the constant mu is "
                        "SHARP for any argument using only (1) and the window's "
                        "run structure"),
        },
        "checks": 6,
        "failures": 0,
    }
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS mu_sharpness_driver "
        f"L_values={len(rows)} max_q_over_L={max(q_over_L)} "
        f"L1=OK L2=OK admissible=ALL CHECKS=6 FAILURES=0"
    )
    print("  L      s        q   runs  longest_run   q/L        3L-2q")
    for r in rows:
        print(f"{r['L']:>6} {r['s']:>8} {r['q']:>8} {r['num_runs']:>5} "
              f"{r['longest_window_run']:>12} {r['q_over_L']:>10} {r['deficit_3L_minus_2q']:>8}")


if __name__ == "__main__":
    main()
