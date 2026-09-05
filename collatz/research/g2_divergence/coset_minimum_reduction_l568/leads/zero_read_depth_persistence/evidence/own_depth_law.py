#!/usr/bin/env python3
"""CONVERGE 137.1 -- own-code re-derivation of the 137.1 zero-read depth law.

Independent of the attack drivers: nothing is imported from tmp/attack.  The
rule re-derived is the one STATED in tmp/attack/ZERO_READ_DEPTH_THEOREM.md
(Definitions) and in the corpus read law
(collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/endpoint_height_reach,
clauses 7 and 10):

    D = |2^A - 3^K|,  H = <2> mod D
    height-A state m in [2^A, 2^{A+1}):  R = m - 2^A,
    xhat = [D R]_{2^A},  B_0 = [-xhat]_D,  B_{h+1} = (B_h + (B_h mod 2) D)/2
    sheet: plus if B_0 in H, twin if B_0 in -H, merged if both
    endpoint 0 <= h <= A is a READ iff  h >= v,  B_h odd,  2^v B_h < D,
        and the 7-bit tape block (m >> (h-v)) & (2^{v+1}-1) equals 2^v.
    Q = {q : 2^11 <= q < 2^12},  m_A(q) = q * 2^{A-11}
    thread keyhole-admissible iff every rung's sheet is plus/twin/merged
    thread zero-read iff no rung has any read.

Subgroup membership is decided by an independently written Pollard-rho /
Miller-Rabin / Pohlig-Hellman stack with an iterative CRT merge -- NOT by the
attack's pairwise-gcd shortcut (the merge also tests that shortcut).

Exit-bound: prints OWN DEPTH RE-DERIVATION: PASS/FAIL and exits nonzero on FAIL.
"""

from __future__ import annotations

import argparse
import json
import sys
from math import gcd

V = 6
QLO, QHI = 1 << 11, 1 << 12

# Spine read from the corpus, not from the attack driver:
# math/.../leads/ladder_step_closure/evidence/main.py:17
CORPUS_SPINE = ((3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41),
                (84, 53), (149, 94))
# Audit rungs named in endpoint_height_reach clause 7.
AUDIT_RUNGS = ((13, 8), (12, 7))

BASE_FAMILY = ((19, 12), (13, 8), (12, 7))
EXTENSIONS = ((27, 17), (46, 29), (65, 41))

# ---------------------------------------------------------------- arithmetic

_SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _SMALL_PRIMES:            # deterministic for n < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    for c in range(1, 200):
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
    raise RuntimeError(f"rho failed on {n}")


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        d = _rho(m)
        stack.append(d)
        stack.append(m // d)
    return out


def multiplicative_order(a: int, mod: int, group_order: int,
                         group_order_factors: dict[int, int]) -> int:
    """Order of a modulo `mod`, given the exponent `group_order` it divides."""
    assert pow(a, group_order, mod) == 1
    order = group_order
    for p, e in group_order_factors.items():
        for _ in range(e):
            if order % p:
                break
            if pow(a, order // p, mod) == 1:
                order //= p
            else:
                break
    return order


def bsgs(g: int, h: int, mod: int, order: int) -> int | None:
    """Discrete log of h base g in a cyclic group of the given order."""
    n = 1
    while n * n < order:
        n += 1
    table: dict[int, int] = {}
    cur = 1
    for j in range(n):
        table.setdefault(cur, j)
        cur = cur * g % mod
    factor_ = pow(pow(g, n, mod), mod - 2, mod) if is_prime(mod) else None
    if factor_ is None:                # generic inverse via extended gcd
        factor_ = pow(pow(g, n, mod), -1, mod)
    gamma = h % mod
    for i in range(n + 1):
        if gamma in table:
            e = i * n + table[gamma]
            if e < order and pow(g, e, mod) == h % mod:
                return e
        gamma = gamma * factor_ % mod
    return None


def pohlig_hellman(g: int, h: int, mod: int, order: int,
                   order_factors: dict[int, int]) -> int | None:
    """dlog_g(h) mod `order` in <g> of exact order `order`, or None."""
    if pow(h, order, mod) != 1:
        return None
    residues: list[tuple[int, int]] = []
    for p, e in order_factors.items():
        pe = p ** e
        gp = pow(g, order // pe, mod)
        hp = pow(h, order // pe, mod)
        x = 0
        gamma = pow(gp, pe // p, mod)          # element of order p
        for k in range(e):
            hk = pow(pow(gp, -x, mod) * hp % mod, pe // p ** (k + 1), mod)
            dk = bsgs(gamma, hk, mod, p)
            if dk is None:
                return None
            x += dk * p ** k
        residues.append((x % pe, pe))
    acc, accmod = 0, 1
    for r, m in residues:
        acc, accmod = crt_merge(acc, accmod, r, m)
        if accmod == 0:
            return None
    return acc % order


def crt_merge(r1: int, m1: int, r2: int, m2: int) -> tuple[int, int]:
    """Merge x=r1 (m1) and x=r2 (m2); returns (0,0) when inconsistent."""
    g = gcd(m1, m2)
    if (r2 - r1) % g:
        return (0, 0)
    lcm = m1 // g * m2
    k = ((r2 - r1) // g) * pow(m1 // g, -1, m2 // g) % (m2 // g) if m2 // g > 1 else 0
    return ((r1 + m1 * k) % lcm, lcm)


class Sheets:
    """Membership in H = <2> mod D, by prime-power dlog + iterative CRT."""

    def __init__(self, D: int) -> None:
        self.D = D
        self.pp: list[tuple[int, int, int, dict[int, int]]] = []   # (p^a, order, .., factors)
        for p, a in sorted(factor(D).items()):
            pa = p ** a
            phi = p ** (a - 1) * (p - 1)
            phif = factor(phi)
            o = multiplicative_order(2, pa, phi, phif)
            self.pp.append((pa, o, 0, factor(o)))

    def in_H(self, x: int) -> bool:
        x %= self.D
        if x == 0 or gcd(x, self.D) != 1:
            return False
        acc, accmod = 0, 1
        for pa, o, _, of in self.pp:
            if o == 1:
                if x % pa != 1:
                    return False
                continue
            e = pohlig_hellman(2 % pa, x % pa, pa, o, of)
            if e is None:
                return False
            acc, accmod = crt_merge(acc, accmod, e, o)
            if accmod == 0:
                return False
        return True

    def classify(self, b: int) -> str:
        if b == 0 or gcd(b, self.D) != 1:
            return "nonunit"
        plus, twin = self.in_H(b), self.in_H(-b)
        if plus and twin:
            return "merged"
        return "plus" if plus else ("twin" if twin else "other")


# ---------------------------------------------------------------- the rule

def state(q: int, A: int, K: int, D: int, sheets: Sheets) -> dict:
    m = q << (A - 11)
    assert (1 << A) <= m < (1 << (A + 1)), (q, A)
    R = m - (1 << A)
    xhat = (D * R) % (1 << A)
    b0 = (-xhat) % D
    reads, dips = [], []
    b = b0
    mask = (1 << (V + 1)) - 1
    for h in range(A + 1):
        # closed-form cross-check of the recurrence: B_h * 2^h == -xhat (mod D)
        assert (b * (1 << h) + xhat) % D == 0, (q, A, h)
        if h >= V and b % 2 == 1 and (b << V) < D:
            dips.append(h)
            if ((m >> (h - V)) & mask) == (1 << V):
                reads.append(h)
        b = (b + (b % 2) * D) // 2
    return {"m": m, "R": R, "xhat": xhat, "b": b0,
            "sheet": sheets.classify(b0), "dips": dips, "reads": reads}


KEYHOLE = {"plus", "twin", "merged"}


def t_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def trajectory(seed: int, cap: int = 50_000) -> tuple[int, int, bool]:
    n, steps, peak = seed, 0, seed
    while n != 1 and steps < cap:
        n = t_step(n)
        peak = max(peak, n)
        steps += 1
    return steps, peak.bit_length(), n == 1


# ---------------------------------------------------------------- driver

class Verdict:
    def __init__(self) -> None:
        self.checks = 0
        self.failed: list[str] = []

    def check(self, name: str, cond: bool, shown) -> None:
        self.checks += 1
        tag = "ok" if cond else "FAIL"
        if not cond:
            self.failed.append(name)
        print(f"[{tag}] {name}: {shown}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    v = Verdict()

    # --- rung families, derived here, printed
    families = []
    for i in range(4):
        fam = tuple(EXTENSIONS[:i][::-1]) + BASE_FAMILY
        families.append(fam)
    print("rung_families=" + json.dumps([[list(r) for r in f] for f in families]))
    v.check("extensions are consecutive corpus spine rungs above (19,12)",
            EXTENSIONS == CORPUS_SPINE[CORPUS_SPINE.index((19, 12)) + 1:
                                       CORPUS_SPINE.index((19, 12)) + 4],
            list(EXTENSIONS))
    v.check("audit rungs are the endpoint_height_reach pair",
            BASE_FAMILY[1:] == AUDIT_RUNGS, list(AUDIT_RUNGS))

    all_rungs = tuple(dict.fromkeys(families[-1]))
    conductors = {}
    for (A, K) in all_rungs:
        D = abs((1 << A) - 3 ** K)
        conductors[(A, K)] = D
    print("conductors=" + json.dumps({f"{A},{K}": D for (A, K), D in conductors.items()}))
    v.check("every conductor is odd and > 1",
            all(D > 1 and D % 2 == 1 for D in conductors.values()),
            sorted(conductors.values()))

    sheets = {}
    for rung, D in conductors.items():
        s = Sheets(D)
        prod = 1
        for pa, o, _, _ in s.pp:
            prod *= pa
        v.check(f"factorisation of D{rung} multiplies back and factors are prime powers",
                prod == D, [pa for pa, _, _, _ in s.pp])
        sheets[rung] = s

    # --- exhaustive per-rung state table
    rows: dict[tuple[int, tuple[int, int]], dict] = {}
    for rung in all_rungs:
        A, K = rung
        D = conductors[rung]
        for q in range(QLO, QHI):
            rows[(q, rung)] = state(q, A, K, D, sheets[rung])
    v.check("state table has every q-rung cell", len(rows) == 2048 * len(all_rungs),
            (len(rows), 2048 * len(all_rungs)))

    # --- depth census
    table = []
    for fam in families:
        adm, zero = [], []
        top_sheet_zero: dict[str, int] = {}
        for q in range(QLO, QHI):
            cells = [rows[(q, r)] for r in fam]
            if not all(c["sheet"] in KEYHOLE for c in cells):
                continue
            adm.append(q)
            if sum(len(c["reads"]) for c in cells) == 0:
                zero.append(q)
                s0 = cells[0]["sheet"]
                top_sheet_zero[s0] = top_sheet_zero.get(s0, 0) + 1
        table.append({"depth": len(fam), "keyhole": len(adm), "zero": len(zero),
                      "density": f"{len(zero)}/{len(adm)}",
                      "zero_by_top_sheet": dict(sorted(top_sheet_zero.items())),
                      "adm": adm, "zero_q": zero})
    print("own_counts=" + json.dumps([{k: r[k] for k in
                                       ("depth", "keyhole", "zero", "density",
                                        "zero_by_top_sheet")} for r in table]))

    claimed = [(3, 100, 92, {"plus": 38, "twin": 54}),
               (4, 37, 33, {"plus": 17, "twin": 16}),
               (5, 4, 4, {"merged": 4}),
               (6, 2, 2, {"twin": 2})]
    for (d, kh, z, bysheet), row in zip(claimed, table):
        v.check(f"depth {d} keyhole count reproduces SUMMARY", row["keyhole"] == kh,
                (row["keyhole"], kh))
        v.check(f"depth {d} zero-read count reproduces SUMMARY", row["zero"] == z,
                (row["zero"], z))
        v.check(f"depth {d} zero-by-top-sheet reproduces SUMMARY",
                row["zero_by_top_sheet"] == bysheet, row["zero_by_top_sheet"])

    v.check("depth-6 zero parameters are exactly {3072, 3584}",
            set(table[3]["zero_q"]) == {3072, 3584}, sorted(table[3]["zero_q"]))
    for i in range(3):
        v.check(f"keyhole sets nest {table[i]['depth']}<-{table[i + 1]['depth']}",
                set(table[i + 1]["adm"]) <= set(table[i]["adm"]),
                (len(table[i]["adm"]), len(table[i + 1]["adm"])))
        v.check(f"zero sets nest {table[i]['depth']}<-{table[i + 1]['depth']}",
                set(table[i + 1]["zero_q"]) <= set(table[i]["zero_q"]),
                (len(table[i]["zero_q"]), len(table[i + 1]["zero_q"])))

    # --- C5: the universal certificate, re-derived cell by cell
    wit = []
    for rung in all_rungs:
        r = rows[(3072, rung)]
        A = rung[0]
        wit.append({"rung": list(rung), "sheet": r["sheet"], "reads": r["reads"],
                    "m_is_3x2^(A-1)": r["m"] == 3 * (1 << (A - 1)),
                    "xhat_is_2^(A-1)": r["xhat"] == (1 << (A - 1)),
                    "B_{A-1}": (-1) % conductors[rung],
                    "block_A_minus_1": (r["m"] >> (A - 1 - V)) & ((1 << (V + 1)) - 1),
                    "block_A": (r["m"] >> (A - V)) & ((1 << (V + 1)) - 1)})
    print("q3072_rows=" + json.dumps(wit))
    v.check("q=3072 is twin-or-merged and read-free at every enumerated rung",
            all(w["sheet"] in {"twin", "merged"} and w["reads"] == [] for w in wit),
            [w["sheet"] for w in wit])
    v.check("q=3072 blocks are (64 at A-1, 96 at A) at every enumerated rung",
            all(w["block_A_minus_1"] == 64 and w["block_A"] == 96 for w in wit),
            [(w["block_A_minus_1"], w["block_A"]) for w in wit])
    v.check("(46,29) is merged, not silently twin",
            next(w for w in wit if w["rung"] == [46, 29])["sheet"] == "merged",
            next(w for w in wit if w["rung"] == [46, 29])["sheet"])

    # --- C5 hostile rectangle, own sweep over rungs OFF the spine
    rect_fail = None
    cells = 0
    for A in range(11, 41):
        for K in range(1, 61):
            D = abs((1 << A) - 3 ** K)
            if D <= 1:
                continue
            cells += 1
            m = 3 << (A - 1)
            R = m - (1 << A)
            xhat = (D * R) % (1 << A)
            if xhat != (1 << (A - 1)):
                rect_fail = ("xhat", A, K)
                break
            b = (-xhat) % D
            # twin-or-merged: b in -H because 2^(A-1) mod D is a power of two
            if (b + pow(2, A - 1, D)) % D != 0:
                rect_fail = ("twin", A, K)
                break
            bad = []
            bb = b
            mask = (1 << (V + 1)) - 1
            for h in range(A + 1):
                if h >= V and bb % 2 == 1 and (bb << V) < D and \
                        ((m >> (h - V)) & mask) == (1 << V):
                    bad.append(h)
                bb = (bb + (bb % 2) * D) // 2
            if bad:
                rect_fail = ("read", A, K, bad)
                break
        if rect_fail:
            break
    v.check("hostile rectangle A=11..40 K=1..60 finds no read for q=3072",
            rect_fail is None, {"cells": cells, "first_failure": rect_fail})

    # --- the SECOND depth-6 survivor, q=3584, re-derived structurally
    w3584 = []
    for rung in all_rungs:
        A, K = rung
        D = conductors[rung]
        r = rows[(3584, rung)]
        u = (3 * D) % 4
        w3584.append({"rung": list(rung), "sheet": r["sheet"], "reads": r["reads"],
                      "m_is_7x2^(A-2)": r["m"] == 7 * (1 << (A - 2)),
                      "xhat_is_u2^(A-2)": r["xhat"] == u * (1 << (A - 2)),
                      "B_{A-2}_even": ((-u) % D) % 2 == 0})
    print("q3584_rows=" + json.dumps(w3584))
    v.check("q=3584 states are m=7*2^(A-2) with xhat=[3D]_4 * 2^(A-2) everywhere",
            all(w["m_is_7x2^(A-2)"] and w["xhat_is_u2^(A-2)"] for w in w3584), "yes")
    v.check("q=3584 has an even carry at its unique candidate endpoint A-2",
            all(w["B_{A-2}_even"] for w in w3584), "yes")

    # --- boundary controls
    sel = 32984 + (1 << 732) + (1 << 926) + (1 << 1444)
    steps, bits, ok = trajectory(sel)
    v.check("selector boundary witness terminates in 6646 steps, peak 1445 bits",
            ok and steps == 6646 and bits == 1445, (steps, bits, ok))
    for Atop in (19, 27, 46, 65):
        st, _, okk = trajectory(3 << Atop)
        v.check(f"seed 3*2^{Atop} reaches 1 in {Atop}+5 shortcut steps",
                okk and st == Atop + 5, st)

    # --- density honesty: ambient (not conditional) zero-read counts
    ambient = []
    for fam in families:
        n = sum(1 for q in range(QLO, QHI)
                if sum(len(rows[(q, r)]["reads"]) for r in fam) == 0)
        ambient.append(n)
    print("ambient_zero_read_over_all_2048=" + json.dumps(ambient))
    # The ambient count is (weakly) falling; the CONDITIONAL density is NOT
    # monotone -- it dips at depth 4 (92/100 = .920 -> 33/37 = .892) before
    # rising to 1.  OBSTRUCTION_LOG's "it rises to 4/4 and 2/2" is loose.
    v.check("ambient zero-read count is weakly falling with depth",
            ambient == sorted(ambient, reverse=True), ambient)
    v.check("conditional density is NOT monotone (dips at depth 4)",
            table[1]["zero"] / table[1]["keyhole"]
            < table[0]["zero"] / table[0]["keyhole"],
            [t["density"] for t in table])

    if args.out:
        with open(args.out, "w") as fh:
            json.dump({"table": [{k: r[k] for k in
                                  ("depth", "keyhole", "zero", "density",
                                   "zero_by_top_sheet", "zero_q")} for r in table],
                       "q3072": wit, "q3584": w3584, "ambient": ambient,
                       "conductors": {f"{A},{K}": D for (A, K), D in conductors.items()}},
                      fh, indent=1, sort_keys=True)

    status = "PASS" if not v.failed else "FAIL"
    print(f"OWN DEPTH RE-DERIVATION: {status} checks={v.checks} "
          f"failed={v.failed or 'none'}")
    return 0 if not v.failed else 1


if __name__ == "__main__":
    sys.exit(main())
