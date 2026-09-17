#!/usr/bin/env python3
"""CONVERGE 4.3: exact ceiling for the door's recorded MIN-GAP open question.

CLAIM (one line, no new analytic input).  For a positive integer T-orbit germ at
base value x_r, with A(N) = 3^{O(N)}/2^N and P(N) = prod_{j<N, w_j=1}(1+1/(3x_j)):

    A(N) / min_{odd j < N} A(j)  <=  x_N .

Proof: x_j = A(j) x_r P(j) >= 1 gives A(j) >= 1/(x_r P(j)) >= 1/(x_r P(N)) since
P is nondecreasing; hence A(N)/min_j A(j) <= A(N) x_r P(N) = x_N.

CONSEQUENCE.  On a divergent germ the door's F-B row bounds x_N = O(x_r p^{1/9})
at W-tame times (L326's global cap through the exact factorization), so the
MIN-GAP ratio -- recorded at the windowed_minimum_bound door as a well-posed
open question with only a numerical probe ("running max grows on every tested
seed") -- can diverge no faster than p^{1/9}.  Any MIN-GAP mechanism asserting
faster growth is dead on arrival.

Exit 0 iff the ceiling holds on every sampled position.
"""
import argparse, json, random, sys
from fractions import Fraction as F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=12)
    ap.add_argument("--steps", type=int, default=600)
    ap.add_argument("--bits", type=int, default=80)
    ap.add_argument("--rng-seed", type=int, default=20260729)
    a = ap.parse_args()
    rng = random.Random(a.rng_seed)
    tested = worst_slack = 0
    worst = None
    tight = 0
    for i in range(a.seeds):
        b = a.bits + i % 13
        x = (1 << b) | rng.getrandbits(b) | 1
        xs, A, w = [x], [F(1)], []
        for _ in range(a.steps):
            odd = xs[-1] & 1
            w.append(odd)
            xs.append((3 * xs[-1] + 1) // 2 if odd else xs[-1] // 2)
            A.append(A[-1] * F(3, 2) if odd else A[-1] / 2)
        run_min = None
        for N in range(1, a.steps + 1):
            if w[N - 1] == 1:
                run_min = A[N - 1] if run_min is None else min(run_min, A[N - 1])
            if run_min is None:
                continue
            ratio = A[N] / run_min
            tested += 1
            if ratio > xs[N]:
                worst = (i, N, str(ratio), xs[N])
                break
            if ratio * 2 > xs[N]:
                tight += 1
        if worst:
            break
    ok = worst is None and tested > 1000
    print(f"[{'PASS' if ok else 'FAIL'}] MIN-GAP ceiling A(N)/min_odd A(j) <= x_N: "
          f"{tested} positions over {a.seeds} orbits of {a.bits}+ bits, "
          f"{tight} within a factor 2 of the ceiling"
          + (f"; FIRST VIOLATION {worst}" if worst else "; no violation"))
    print(json.dumps(dict(tested=tested, near_tight=tight, violation=worst,
                          all_pass=ok), indent=2, sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
