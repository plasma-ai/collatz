#!/usr/bin/env python3
"""Forward-definition audit of pd_predecessor_closure.

The author relaxes D3 backwards around repeated cycles.  This leg instead uses
odd seeds outside the author's bulk family and computes every D3(t) directly as
the maximum of its *forward* defining candidates through the first hit of 1.
The 1-2 tail is certified analytically: after the first 1, its candidates are
3-4j and -2-4j relative to that hit, hence never improve the candidate at the
first 1.  Integer arithmetic only.
"""

from __future__ import annotations

import argparse
import sys


AUTHOR_EXCEPTIONS = {27, 703, 2223, 2463, 2919, 3711, 6171, 77031}


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def depth(x: int) -> int:
    return v2(x + 1)


def to_one(seed: int, cap: int) -> list[int]:
    out = [seed]
    while out[-1] != 1:
        if len(out) >= cap:
            raise RuntimeError(f"cap exhausted for seed {seed}")
        out.append(T(out[-1]))
    return out


def forward_d3(states: list[int]) -> list[int]:
    # Direct O(L^2) evaluation of max_{j>=t}(3d_j-2(j-t)).  The analytic
    # 1-2 tail certificate in the module docstring closes the infinite tail.
    return [max(3 * depth(states[j]) - 2 * (j - t)
                for j in range(t, len(states)))
            for t in range(len(states))]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=5001)
    ap.add_argument("--orbit-cap", type=int, default=10000)
    ap.add_argument("--tamper", action="store_true")
    args = ap.parse_args()
    if args.seed_max > 50001 or args.orbit_cap > 100000:
        raise SystemExit("declared audit bounds exceeded")

    seeds = [n for n in range(5, args.seed_max, 2)
             if n % 3 and n not in AUTHOR_EXCEPTIONS]
    failures: list[str] = []
    counts = {"states": 0, "pairs": 0, "R": 0, "P_eq": 0,
              "C": 0, "H": 0, "odd_bounded": 0, "C0_eq": 0}
    first_odd_bounded = None

    for seed in seeds:
        st = to_one(seed, args.orbit_cap)
        d3 = forward_d3(st)
        pd = [d3[t] == 3 * depth(st[t]) for t in range(len(st))]
        counts["states"] += len(st)
        for t in range(len(st) - 1):
            if d3[t] != max(3 * depth(st[t]), d3[t + 1] - 2):
                failures.append(f"recurrence seed={seed} t={t}")
            if st[t] % 2 and st[t + 1] % 2:
                counts["R"] += 1
                if pd[t + 1] and not pd[t]:
                    failures.append(f"R seed={seed} t={t}")

        pdt = [t for t, yes in enumerate(pd) if yes]
        ppos = {t: i for i, t in enumerate(pdt)}
        for t, tp in zip(pdt, pdt[1:]):
            counts["pairs"] += 1
            dt, dtp = depth(st[t]), depth(st[tp])
            if not (tp == t + 1 or tp >= t + dt):
                failures.append(f"case seed={seed} {t}->{tp}")
            if 2 * (tp - t) > 3 * dtp + 2:
                failures.append(f"S seed={seed} {t}->{tp}")
            if dt > dtp + 1:
                failures.append(f"P seed={seed} {t}->{tp}")
            if dt == dtp + 1:
                counts["P_eq"] += 1

        for V in range(5):
            AV = [t for t in pdt if depth(st[t]) <= V]
            AVp = {t for t in pdt if depth(st[t]) <= V + 1}
            M = (3 * V + 2) // 2
            for tp in AV:
                i = ppos[tp]
                if i == 0:
                    continue
                u = pdt[i - 1]
                counts["C"] += 1
                if u not in AVp or any(t in AVp for t in range(u + 1, tp)) or tp - u > M:
                    failures.append(f"C seed={seed} V={V} {u}->{tp}")

            selected = [ppos[t] for t in AV]
            for ia, ib in zip(selected, selected[1:]):
                u, tp, j = pdt[ia], pdt[ib], ib - ia
                odd = any(st[w] % 2 for w in range(u, tp))
                if odd:
                    if j <= 5:
                        counts["odd_bounded"] += 1
                        if first_odd_bounded is None:
                            first_odd_bounded = (seed, V, u, tp, j)
                    for i in range(1, j + 1):
                        if depth(st[pdt[ib - i]]) > V + i:
                            failures.append(f"flight depth seed={seed} V={V}")
                    rhs2 = sum(3 * (V + i - 1) + 2 for i in range(1, j + 1))
                    if 2 * (tp - u) > rhs2:
                        failures.append(f"flight length seed={seed} V={V}")
                else:
                    counts["H"] += 1
                    want = max(1, (3 * depth(st[tp]) + 1) // 2)
                    if j != 1 or st[u] != (1 << (tp - u)) * st[tp] or tp - u != want:
                        failures.append(f"H seed={seed} V={V} {u}->{tp}")

        # The explicit V=0 odd predecessor equation used by C0.
        A0 = [t for t in pdt if depth(st[t]) == 0]
        for tp in A0:
            i = ppos[tp]
            if i == 0:
                continue
            u = pdt[i - 1]
            if tp == u + 1 and st[u] % 2:
                counts["C0_eq"] += 1
                if 2 * st[tp] - 3 * st[u] != 1 or depth(st[u]) != 1:
                    failures.append(f"C0 equation seed={seed} {u}->{tp}")

    if args.tamper:
        failures.append("deliberate tamper")
    print(f"BOUNDS seed_max={args.seed_max} orbit_cap={args.orbit_cap}")
    print(f"FAMILY {len(seeds)} odd nonmultiples of 3, excluding author exceptions")
    print("FORWARD_TAIL certificate: first 1 dominates 1-2 tail candidates")
    print("COUNTS " + repr(counts))
    print("ODD_BOUNDED_WITNESS " + repr(first_odd_bounded))
    print("NOTE: this witness is a quantifier diagnostic on convergent orbits, not a "
          "counterexample to the conditional divergent excursion statement")
    if failures:
        print("RESULT RED: " + repr(failures[:10]))
        return 1
    print("RESULT GREEN: S/R/case/P/C/H/C0 and flight bounds survived the disjoint leg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
