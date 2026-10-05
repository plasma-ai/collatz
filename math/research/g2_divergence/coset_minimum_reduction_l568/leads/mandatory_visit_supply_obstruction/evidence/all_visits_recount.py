#!/usr/bin/env python3
"""The all-visits recount: the census's second quantifier, reproducibly.

The census battery counts reads at the three DESIGNATED states of each
thread (M, M/2^6, M/2^7 at heights 19, 13, 12).  The page also states
the ALL-VISITS figure: reads counted at EVERY state of the admissible
orbit whose height is 19, 13 or 12.  This probe recomputes both from the
definition — admissible 100, designated zero-read 92, all-visits
zero-read 83 — and pins the boundary witnesses end to end, so the
all-visits figure is produced by the filed battery rather than quoted.

Standalone, stdlib only, exact integers.  Sheets at the three small
conductors are classified against the literally enumerated subgroup
<2> and its negation.  --mutate designated_only collapses the recount
to designated visits (the planted 92-vs-83 quantifier control; the
dispatcher runs it and expects this probe to FAIL).

Exit-bound: prints `ALL-VISITS RECOUNT: PASS/FAIL checks=N`, nonzero on
FAIL.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

V = 6
MASK = (1 << (V + 1)) - 1
QLO, QHI = 1 << 11, 1 << 12
RUNGS = ((19, 12), (13, 8), (12, 7))
HEIGHT_RUNG = {19: (19, 12), 13: (13, 8), 12: (12, 7)}


class Verdict:
    def __init__(self) -> None:
        self.checks = 0
        self.failed: list[str] = []

    def check(self, name: str, cond: bool, shown) -> None:
        self.checks += 1
        if not cond:
            self.failed.append(name)
        print(f"[{'ok' if cond else 'FAIL'}] {name}: {shown}")


def subgroup2(D: int) -> set[int]:
    h, x = set(), 1
    while x not in h:
        h.add(x)
        x = x * 2 % D
    assert x == 1, "subgroup enumeration must close at 1"
    return h


def classify(b: int, D: int, h: set[int]) -> str:
    b %= D
    if b == 0 or math.gcd(b, D) != 1:
        return "nonunit"
    plus, twin = b in h, (D - b) % D in h
    if plus and twin:
        return "merged"
    if plus:
        return "plus"
    if twin:
        return "twin"
    return "other"


def reads_of_state(m: int, A: int, D: int) -> list[int]:
    """Read endpoints of the height-A state m at conductor D."""
    R = m - (1 << A)
    xhat = (D * R) % (1 << A)
    bb = (-xhat) % D
    out = []
    for h in range(A + 1):
        if h >= V and bb % 2 == 1 and (bb << V) < D and \
                ((m >> (h - V)) & MASK) == (1 << V):
            out.append(h)
        bb = (bb + (bb % 2) * D) // 2
    return out


def base_of_state(m: int, A: int, D: int) -> int:
    xhat = (D * (m - (1 << A))) % (1 << A)
    return (-xhat) % D


def t_step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def steps_to_one(n: int) -> int:
    steps = 0
    while n != 1:
        n = t_step(n)
        steps += 1
        assert steps < 10000
    return steps


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutate", default=None, choices=["designated_only"])
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.mutate:
        print(f"MUTATION ACTIVE: {args.mutate}")
    v = Verdict()

    D_of = {r: abs((1 << r[0]) - 3 ** r[1]) for r in RUNGS}
    H_of = {r: subgroup2(D_of[r]) for r in RUNGS}

    adm, zero_desig = [], []
    for q in range(QLO, QHI):
        states = [(q << (A - 11), (A, K)) for (A, K) in RUNGS]
        labels = [classify(base_of_state(m, r[0], D_of[r]), D_of[r], H_of[r])
                  for m, r in states]
        if all(l in {"plus", "twin", "merged"} for l in labels):
            adm.append(q)
            if all(not reads_of_state(m, r[0], D_of[r]) for m, r in states):
                zero_desig.append(q)
    v.check("keyhole-admissible threads = 100", len(adm) == 100, len(adm))
    v.check("designated-visit zero-read count = 92", len(zero_desig) == 92,
            len(zero_desig))

    zero_all = []
    for q in adm:
        n = q << 9                                # N = 2M, M = q 2^8
        total = 0
        while n != 1:
            A = n.bit_length() - 1
            if A in HEIGHT_RUNG and not args.mutate:
                r = HEIGHT_RUNG[A]
                total += len(reads_of_state(n, A, D_of[r]))
            n = t_step(n)
        if args.mutate:
            total = sum(len(reads_of_state(q << (r[0] - 11), r[0], D_of[r]))
                        for r in RUNGS)
        if total == 0:
            zero_all.append(q)
    v.check("ALL-VISITS zero-read count = 83 (not 92: the two quantifiers "
            "differ)", len(zero_all) == 83, len(zero_all))
    v.check("all-visits zero set is a strict subset of the designated zero "
            "set", set(zero_all) < set(zero_desig),
            (len(zero_all), len(zero_desig)))

    nplus, ntwin = 1090048, 1572864
    v.check("witness seeds are members of F (q = 2129 and q = 3072)",
            (nplus >> 9, ntwin >> 9) == (2129, 3072)
            and {2129, 3072} <= set(adm), (nplus >> 9, ntwin >> 9))
    v.check("both witnesses are zero-read under the ALL-VISITS quantifier",
            {2129, 3072} <= set(zero_all), sorted({2129, 3072}
                                                  & set(zero_all)))
    tw_bases = [base_of_state(3072 << (r[0] - 11), r[0], D_of[r])
                for r in RUNGS]
    v.check("all-twin designated bases are (2517, 797, 1770)",
            tw_bases == [2517, 797, 1770], tw_bases)
    v.check("witness step counts are 90 (all-plus) and 24 (all-twin)",
            (steps_to_one(nplus), steps_to_one(ntwin)) == (90, 24),
            (steps_to_one(nplus), steps_to_one(ntwin)))

    if args.out:
        with open(args.out, "w") as fh:
            json.dump({"admissible": len(adm),
                       "zero_designated": len(zero_desig),
                       "zero_all_visits": len(zero_all),
                       "zero_all_visits_members": zero_all},
                      fh, indent=1, sort_keys=True)
    status = "PASS" if not v.failed else "FAIL"
    print(f"ALL-VISITS RECOUNT: {status} checks={v.checks} "
          f"failed={v.failed if v.failed else 'none'}")
    return 0 if not v.failed else 1


if __name__ == "__main__":
    sys.exit(main())
