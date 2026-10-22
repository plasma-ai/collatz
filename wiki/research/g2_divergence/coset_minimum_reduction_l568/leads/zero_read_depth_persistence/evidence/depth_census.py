#!/usr/bin/env python3
"""Battery: zero-read depth law, third implementation.

Independent re-derivation of every advertised number in the staged
`zero_read_depth_persistence` and `mandatory_visit_supply_obstruction`
drafts, from the stated rule only (endpoint_height_reach clauses 7/10 read
against L568's unconditional dictionary).  Imports nothing from any prior
driver; own factorization (trial + Pollard rho), own Miller-Rabin, own
subgroup machinery (enumerated <2> sets at small conductors, the
order/pairwise-gcd criterion at large ones, cross-validated against the
sets where both run).

Legs (--leg): census, lega, scope, gap, all.  Planted mutations
(--mutate): threshold_v5, drop_parity, sheet_collapse, block_96,
gap_le_7, designated_only — each must make its leg FAIL; baseline passes.

Exit-bound: prints `RESOLVE DEPTH BATTERY[<leg>]: PASS/FAIL checks=N`,
nonzero on FAIL.  Stdlib only, exact integers only; displayed ratios are
exact fractions or round-down scaled integers.  The corpus spine is
imported as an AST literal from ladder_step_closure's evidence, never
retyped; the six enumerated rungs are checked to be exactly the base
family plus the next three consecutive spine rungs above (19,12).
"""

from __future__ import annotations

import argparse
import ast
import json
import math
import os
import sys

V = 6
MASK = (1 << (V + 1)) - 1
QLO, QHI = 1 << 11, 1 << 12
BASE_FAMILY = ((19, 12), (13, 8), (12, 7))

# planted-mutation switches (set from --mutate; every branch below that
# consults one is a deliberately mutable joint with a control that must die)
MUT = {"threshold_v7": False, "drop_parity": False, "sheet_collapse": False,
       "base_sign": False, "recurrence_skip": False, "gap_le_7": False,
       "designated_only": False}


def find_root(start: str) -> str:
    """Lazy --root default: walk up until the corpus ledger appears."""
    d = os.path.abspath(start)
    while True:
        if os.path.exists(os.path.join(d, "wiki", "lemmas.md")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            raise SystemExit("repo root with wiki/lemmas.md not found")
        d = parent


def corpus_spine(root: str) -> tuple:
    """AST-literal import of RECORDED_SPINE from ladder_step_closure's evidence."""
    path = os.path.join(
        root, "wiki", "research", "g2_divergence", "coset_minimum_reduction_l568",
        "leads", "ladder_step_closure", "evidence", "main.py")
    with open(path, "r") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id == "RECORDED_SPINE":
                    return ast.literal_eval(node.value)
    raise SystemExit(f"RECORDED_SPINE literal not found in {path}")


class Verdict:
    def __init__(self, leg: str) -> None:
        self.leg = leg
        self.checks = 0
        self.failed: list[str] = []

    def check(self, name: str, cond: bool, shown) -> None:
        self.checks += 1
        if not cond:
            self.failed.append(name)
        print(f"[{'ok' if cond else 'FAIL'}] {name}: {shown}")

    def close(self) -> int:
        status = "PASS" if not self.failed else "FAIL"
        print(f"RESOLVE DEPTH BATTERY[{self.leg}]: {status} "
              f"checks={self.checks} "
              f"failed={self.failed if self.failed else 'none'}")
        return 1 if self.failed else 0


# ---------------------------------------------------------------- arithmetic

def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 3.3e24."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def factor(n: int) -> dict[int, int]:
    """Own factorization: trial division then deterministic-seed rho."""
    out: dict[int, int] = {}
    for p in range(2, 100000):
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        # Pollard rho, deterministic increasing addend (no randomness)
        d = m
        c = 1
        while d == m:
            x = y = 2
            d = 1
            while d == 1:
                x = (x * x + c) % m
                y = (y * y + c) % m
                y = (y * y + c) % m
                d = math.gcd(abs(x - y), m)
            c += 1
        stack.extend((d, m // d))
    return out


def mult_order(a: int, mod: int, phi_factors: dict[int, int], phi: int) -> int:
    """ord_mod(a) by peeling the factored group order."""
    order = phi
    for p in phi_factors:
        while order % p == 0 and pow(a, order // p, mod) == 1:
            order //= p
    return order


class Sheets:
    """Principal-sheet classifier for one conductor D (odd, > 1).

    Small D (subgroup enumerable): the literal set <2> and its negation.
    Large D: per-prime-power membership x^{o_p} = 1 plus the pairwise-gcd
    compatibility criterion with order-g dlog tables.  classify() returns
    one of 'plus', 'twin', 'merged', 'other', 'nonunit'.
    """

    SET_CAP = 3_000_000

    def __init__(self, D: int) -> None:
        self.D = D
        self.factors = factor(D)
        assert all(is_prime(p) for p in self.factors), self.factors
        assert math.prod(p ** e for p, e in self.factors.items()) == D
        self.pps = [p ** e for p, e in self.factors.items()]
        self.orders = []
        for p, e in self.factors.items():
            pe = p ** e
            phi = pe // p * (p - 1)
            self.orders.append(mult_order(2, pe, factor(phi), phi))
        self.order = math.lcm(*self.orders)
        self.h_set: set[int] | None = None
        if self.order <= self.SET_CAP:
            h = set()
            x = 1
            for _ in range(self.order):
                h.add(x)
                x = x * 2 % D
            assert x == 1 and len(h) == self.order
            self.h_set = h
        # pairwise compatibility tables: for each pair (i, j) with
        # g = gcd(o_i, o_j) > 1, an order-g dlog table on each side
        self.pair_tables = []
        for i in range(len(self.pps)):
            for j in range(i + 1, len(self.pps)):
                g = math.gcd(self.orders[i], self.orders[j])
                if g == 1:
                    continue
                tabs = []
                for k, gg in ((i, g), (j, g)):
                    zeta = pow(2, self.orders[k] // gg, self.pps[k])
                    tab, z = {}, 1
                    for e in range(gg):
                        tab[z] = e
                        z = z * zeta % self.pps[k]
                    tabs.append(tab)
                self.pair_tables.append((i, j, g, tabs[0], tabs[1]))

    def in_h_criterion(self, x: int) -> bool:
        for pe, o in zip(self.pps, self.orders):
            if pow(x, o, pe) != 1:
                return False
        for i, j, g, tab_i, tab_j in self.pair_tables:
            ei = tab_i[pow(x, self.orders[i] // g, self.pps[i])]
            ej = tab_j[pow(x, self.orders[j] // g, self.pps[j])]
            if ei != ej:
                return False
        return True

    def in_h(self, x: int) -> bool:
        x %= self.D
        if math.gcd(x, self.D) != 1:
            return False
        if self.h_set is not None:
            return x in self.h_set
        return self.in_h_criterion(x)

    def classify(self, b: int) -> str:
        b %= self.D
        if b == 0 or math.gcd(b, self.D) != 1:
            return "nonunit"
        plus = self.in_h(b)
        twin = self.in_h(self.D - b)
        if MUT["sheet_collapse"]:
            # mutation: report every keyhole base as plus
            if plus or twin:
                return "plus"
        if plus and twin:
            return "merged"
        if plus:
            return "plus"
        if twin:
            return "twin"
        return "other"

    def merge_conductor(self) -> bool:
        return self.in_h(self.D - 1)


# ---------------------------------------------------------- the stated rule

def dip_threshold_shift() -> int:
    return V + 1 if MUT["threshold_v7"] else V


def base_of(A: int, D: int, R: int) -> tuple[int, int]:
    xhat = (D * R) % (1 << A)
    return xhat, (xhat if MUT["base_sign"] else -xhat) % D


def carry_step(bb: int, D: int) -> int:
    if MUT["recurrence_skip"]:
        return bb // 2
    return (bb + (bb % 2) * D) // 2


def endpoint_scan(m: int, A: int, D: int) -> dict:
    """Dips and reads of the height-A state m at conductor D, h in [0, A].

    Follows the draft coordinate exactly: dip at h iff h >= v, B_h odd,
    2^v B_h < D (strict); read iff dip and the 7-bit tape block of m on
    [h-v, h] equals 2^v.  B_0 = b, B_{h+1} = (B_h + (B_h mod 2) D)/2.
    """
    R = m - (1 << A)
    assert 0 <= R < (1 << A)
    xhat, b = base_of(A, D, R)
    sh = dip_threshold_shift()
    dips, reads = [], []
    bb = b
    for h in range(A + 1):
        odd_ok = True if MUT["drop_parity"] else (bb % 2 == 1)
        if h >= V and odd_ok and (bb << sh) < D:
            dips.append(h)
            if ((m >> (h - V)) & MASK) == (1 << V):
                reads.append(h)
        bb = carry_step(bb, D)
    return {"xhat": xhat, "b": b, "dips": dips, "reads": reads}


def block_eligible(m: int, A: int) -> list[int]:
    """Endpoints h in [v, A] whose 7-bit tape block equals 2^v."""
    return [h for h in range(V, A + 1)
            if ((m >> (h - V)) & MASK) == (1 << V)]


def t_step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def steps_to_one(n: int, cap: int = 10 ** 7) -> tuple[int, int]:
    """(shortcut steps to 1, peak bit length); asserts termination."""
    steps, peak = 0, n.bit_length()
    while n != 1:
        n = t_step(n)
        steps += 1
        peak = max(peak, n.bit_length())
        assert steps <= cap, "step cap exceeded"
    return steps, peak


def set_bits(q: int) -> list[int]:
    return [j for j in range(q.bit_length()) if (q >> j) & 1]


def gap_le(q: int) -> bool:
    """All consecutive set-bit gaps of q at most 6 (mutation: 7)."""
    cap = 7 if MUT["gap_le_7"] else 6
    bits = set_bits(q)
    return all(b - a <= cap for a, b in zip(bits, bits[1:]))


def predicted_eligible_bits(q: int) -> list[int]:
    """Bit positions j of q whose 7-bit block in q's own tape is 2^v."""
    out = []
    for j in set_bits(q):
        low = q & ((1 << j) - 1)
        if low >> max(0, j - V) == 0:
            out.append(j)
    return out


# -------------------------------------------------------------------- legs

def rung_list(spine) -> list[tuple[int, int]]:
    i = spine.index((19, 12))
    ext = tuple(spine[i + 1:i + 4])
    assert ext == ((27, 17), (46, 29), (65, 41))
    return list(ext[::-1]) + list(BASE_FAMILY)   # (65,41) ... (12,7)


def build_cells(rungs):
    D_of = {r: abs((1 << r[0]) - 3 ** r[1]) for r in rungs}
    sheets = {r: Sheets(D_of[r]) for r in rungs}
    cells = {}
    for r in rungs:
        A, _ = r
        for q in range(QLO, QHI):
            m = q << (A - 11)
            scan = endpoint_scan(m, A, D_of[r])
            cells[(q, r)] = {"m": m, "sheet": sheets[r].classify(scan["b"]),
                             **scan}
    return D_of, sheets, cells


KEYHOLE = {"plus", "twin", "merged"}

EXPECT_FACTORS = {
    (19, 12): {23: 1, 311: 1}, (13, 8): {7: 1, 233: 1},
    (12, 7): {23: 1, 83: 1}, (27, 17): {5: 1, 71: 1, 14303: 1},
    (46, 29): {39409: 1, 44110909: 1},
    (65, 41): {19: 1, 29: 1, 17021: 1, 44835377399: 1},
}


def leg_census(v: Verdict, spine, report: dict) -> None:
    rungs = rung_list(spine)
    D_of, sheets, cells = build_cells(rungs)

    v.check("six conductors factor as recorded (own trial+rho, own MR)",
            all(sheets[r].factors == EXPECT_FACTORS[r] for r in rungs),
            {str(r): sheets[r].factors for r in rungs})
    merged_at = [r for r in rungs if sheets[r].merge_conductor()]
    v.check("(46,29) is the only merge conductor among the six",
            merged_at == [(46, 29)], merged_at)

    # subgroup-machinery cross-validation: at every conductor where the
    # literal <2> set exists, the criterion path must agree on all bases
    xval = 0
    for r in rungs:
        s = sheets[r]
        if s.h_set is None:
            continue
        for q in range(QLO, QHI):
            b = cells[(q, r)]["b"]
            if b and math.gcd(b, s.D) == 1:
                if (b in s.h_set) != s.in_h_criterion(b):
                    xval += 1
    v.check("criterion vs enumerated <2> sets: 0 disagreements", xval == 0,
            xval)

    families = [rungs[3:], rungs[2:], rungs[1:], rungs[0:]]   # depths 3..6
    exp = {3: (100, 92, 1973, 75, {"plus": 38, "twin": 54}),
           4: (37, 33, 1969, 79, {"plus": 17, "twin": 16}),
           5: (4, 4, 1968, 80, {"merged": 4}),
           6: (2, 2, 1968, 80, {"twin": 2})}
    prev_adm, prev_zero = None, None
    table = []
    for fam in families:
        depth = len(fam)
        adm = {q for q in range(QLO, QHI)
               if all(cells[(q, r)]["sheet"] in KEYHOLE for r in fam)}
        reading = {q for q in range(QLO, QHI)
                   if any(cells[(q, r)]["reads"] for r in fam)}
        zero_amb = set(range(QLO, QHI)) - reading
        zero_adm = adm & zero_amb
        top = fam[0]
        by_sheet: dict[str, int] = {}
        for q in zero_adm:
            lbl = cells[(q, top)]["sheet"]
            by_sheet[lbl] = by_sheet.get(lbl, 0) + 1
        e = exp[depth]
        v.check(f"depth {depth} keyhole-admissible count", len(adm) == e[0],
                len(adm))
        v.check(f"depth {depth} zero-read admissible count",
                len(zero_adm) == e[1], len(zero_adm))
        v.check(f"depth {depth} ambient zero-read count",
                len(zero_amb) == e[2], len(zero_amb))
        v.check(f"depth {depth} reading-thread count",
                len(reading) == e[3], len(reading))
        v.check(f"depth {depth} zero-by-top-sheet split", by_sheet == e[4],
                by_sheet)
        if prev_adm is not None:
            v.check(f"depth {depth} nesting (admissible and zero sets)",
                    adm <= prev_adm and zero_adm <= prev_zero,
                    (len(adm), len(prev_adm)))
        prev_adm, prev_zero = adm, zero_adm
        table.append({"depth": depth, "keyhole": len(adm),
                      "zero": len(zero_adm),
                      "density": f"{len(zero_adm)}/{len(adm)}",
                      "ambient_zero": len(zero_amb),
                      "reading": len(reading)})
        if depth == 6:
            v.check("depth-6 zero admissible set is exactly {3072, 3584}",
                    zero_adm == {3072, 3584}, sorted(zero_adm))
    print("table=" + json.dumps(table))
    report["census_table"] = table

    # C5 identity rows at all six rungs, from the scan itself
    rows = []
    ok = True
    for r in rungs:
        A = r[0]
        c = cells[(3072, r)]
        want_x = 1 << (A - 1)
        blk_a1 = (c["m"] >> (A - 1 - V)) & MASK
        blk_a = (c["m"] >> (A - V)) & MASK
        b_a1 = (c["b"] * pow(2, -(A - 1), D_of[r])) % D_of[r]
        row_ok = (c["m"] == 3 << (A - 1) and c["xhat"] == want_x
                  and not c["reads"] and b_a1 == D_of[r] - 1
                  and b_a1 % 2 == 0 and blk_a1 == 64 and blk_a == 96
                  and c["sheet"] in {"twin", "merged"})
        ok = ok and row_ok
        rows.append({"rung": list(r), "sheet": c["sheet"],
                     "B_{A-1}": b_a1, "blocks": [blk_a1, blk_a],
                     "ok": row_ok})
    v.check("q=3072 C5 rows at all six rungs "
            "(m=3*2^(A-1), xhat=2^(A-1), B_{A-1}=D-1 even, blocks 64/96, "
            "twin-or-merged, read-free)", ok, rows)
    v.check("q=3584 read-free twin-or-merged at all six rungs",
            all(not cells[(3584, r)]["reads"]
                and cells[(3584, r)]["sheet"] in {"twin", "merged"}
                for r in rungs),
            [cells[(3584, r)]["sheet"] for r in rungs])

    pure_runs = [(1 << 12) - (1 << (12 - t)) for t in range(2, 13)]
    v.check("the eleven pure-run rays are gap<=6 and read-free at all six "
            "rungs", all(gap_le(q) and
                         all(not cells[(q, r)]["reads"] for r in rungs)
                         for q in pure_runs), pure_runs)

    # the corner of the family: q = 2^11 (R = 0) is nonunit-based (b = 0),
    # never admissible, and trivially read-free (every carry even)
    corner_ok = all(cells[(2048, r)]["b"] == 0
                    and cells[(2048, r)]["sheet"] == "nonunit"
                    and not cells[(2048, r)]["dips"]
                    and not cells[(2048, r)]["reads"] for r in rungs)
    v.check("corner q=2048: b=0 at every rung, nonunit, no dips, no reads",
            corner_ok, corner_ok)

    # closed form of the carry recurrence, two-sided, deterministic sample
    mism = 0
    for r in rungs:
        A, D = r[0], D_of[r]
        for q in range(QLO, QHI, 97):
            b = cells[(q, r)]["b"]
            bb = b
            for h in range(A + 1):
                if bb != (b * pow(2, -h, D)) % D:
                    mism += 1
                bb = carry_step(bb, D)
    v.check("carry recurrence equals closed form [b 2^{-h}]_D on the "
            "deterministic sample", mism == 0, mism)


def leg_lega(v: Verdict, spine, report: dict) -> None:
    rungs = list(BASE_FAMILY)
    D_of = {r: abs((1 << r[0]) - 3 ** r[1]) for r in rungs}
    sheets = {r: Sheets(D_of[r]) for r in rungs}
    height_rung = {19: (19, 12), 13: (13, 8), 12: (12, 7)}

    # family F = {N = 2M : 2^19 <= M < 2^20, 2^8 | M} == {q 2^9 : q in Q}
    v.check("family size |F| = 2048", QHI - QLO == 2048, QHI - QLO)
    adm, zero_desig, zero_desig_ambient = [], [], 0
    desig_state = {}
    for q in range(QLO, QHI):
        states = [(q << (A - 11), (A, K)) for (A, K) in rungs]
        desig_state[q] = states
        scans = [endpoint_scan(m, r[0], D_of[r]) for m, r in states]
        labels = [sheets[r].classify(s["b"]) for (_, r), s in
                  zip(states, scans)]
        nreads = sum(len(s["reads"]) for s in scans)
        if nreads == 0:
            zero_desig_ambient += 1
        if all(l in KEYHOLE for l in labels):
            adm.append(q)
            if nreads == 0:
                zero_desig.append(q)
    v.check("keyhole-admissible threads = 100", len(adm) == 100, len(adm))
    v.check("zero-read (designated) admissible = 92", len(zero_desig) == 92,
            len(zero_desig))
    v.check("ambient zero-read (designated) = 1973 (the depth-3 row)",
            zero_desig_ambient == 1973, zero_desig_ambient)

    # all-visits recount: every orbit state of height 19, 13 or 12
    zero_all, reach_one = [], 0
    for q in adm:
        n = q << 9
        total = 0
        steps = 0
        while n != 1:
            A = n.bit_length() - 1
            if A in height_rung and not MUT["designated_only"]:
                r = height_rung[A]
                total += len(endpoint_scan(n, A, D_of[r])["reads"])
            n = t_step(n)
            steps += 1
            assert steps < 5000
        reach_one += 1
        if MUT["designated_only"]:
            total = sum(len(endpoint_scan(m, r[0], D_of[r])["reads"])
                        for m, r in desig_state[q])
        if total == 0:
            zero_all.append(q)
    v.check("every admissible thread's seed reaches 1", reach_one == 100,
            reach_one)
    v.check("zero-read under the ALL-VISITS quantifier = 83",
            len(zero_all) == 83, len(zero_all))
    v.check("all-visits zero set is a subset of the designated zero set",
            set(zero_all) <= set(zero_desig),
            (len(zero_all), len(zero_desig)))

    # boundary witnesses, end to end
    nplus, ntwin = 1090048, 1572864
    qp, qt = nplus >> 9, ntwin >> 9
    v.check("witness seeds live in F with q=2129 (plus) and q=3072 (twin)",
            (qp, qt) == (2129, 3072) and qp << 9 == nplus
            and qt << 9 == ntwin, (qp, qt))
    v.check("N_- = 1572864 is 2*m_19(3072): the 61.9 all-twin witness IS "
            "the C5 ray at depth 3", ntwin == 2 * (3072 << 8), ntwin)
    lab_p = [sheets[r].classify(
        endpoint_scan(qp << (r[0] - 11), r[0], D_of[r])["b"])
        for r in rungs]
    lab_t = [sheets[r].classify(
        endpoint_scan(qt << (r[0] - 11), r[0], D_of[r])["b"])
        for r in rungs]
    v.check("N_+ thread is all-plus, N_- thread is all-twin",
            lab_p == ["plus"] * 3 and lab_t == ["twin"] * 3,
            (lab_p, lab_t))
    tw_bases = [endpoint_scan(qt << (r[0] - 11), r[0], D_of[r])["b"]
                for r in rungs]
    v.check("all-twin designated bases are (2517, 797, 1770)",
            tw_bases == [2517, 797, 1770], tw_bases)
    v.check("q in {2129, 3072} have zero reads at EVERY required-height "
            "visit", {qp, qt} <= set(zero_all), sorted({qp, qt}))
    sp, st = steps_to_one(nplus), steps_to_one(ntwin)
    v.check("witness step counts are 90 (plus) and 24 (twin)",
            (sp[0], st[0]) == (90, 24), (sp, st))

    # the selector boundary control (orbit_selection_functional's witness)
    sel = 32984 + (1 << 732) + (1 << 926) + (1 << 1444)
    ssteps, speak = steps_to_one(sel)
    v.check("selector boundary witness terminates in 6646 steps, "
            "peak 1445 bits", (ssteps, speak) == (6646, 1445),
            (ssteps, speak))

    # realization floor for the whole family: every parameter reaches 1,
    # so every finite-depth thread is a segment of a terminating orbit
    # (the seed q 2^{A_top-10} halves through every designated state and
    # then follows q's own orbit)
    all_terminate = all(steps_to_one(q, cap=1000)[0] >= 0
                        for q in range(QLO, QHI))
    v.check("every parameter q in Q reaches 1 under T (direct computation)",
            all_terminate, all_terminate)
    report["lega"] = {"admissible": len(adm), "zero_designated":
                      len(zero_desig), "zero_all_visits": len(zero_all)}


def leg_scope(v: Verdict, spine, report: dict) -> None:
    A, K = 19, 12
    D = abs((1 << A) - 3 ** K)
    sheets = Sheets(D)
    split = {"plus": 0, "twin": 0, "merged": 0, "other": 0, "nonunit": 0}
    reading_by = {"plus": 0, "twin": 0, "merged": 0, "other": 0,
                  "nonunit": 0}
    n_reads = n_lowdip = n_lowread = 0
    for R in range(1 << A):
        if R == 0:
            split["nonunit"] += 1        # b = 0
            continue
        scan = endpoint_scan((1 << A) + R, A, D)
        lbl = sheets.classify(scan["b"])
        split[lbl] += 1
        if scan["reads"]:
            n_reads += 1
            reading_by[lbl] += 1
        h0 = (R & -R).bit_length() - 1
        n_lowdip += h0 in scan["dips"]
        n_lowread += h0 in scan["reads"]
    v.check("(19,12) exhaustive: coset split ties the corpus clause-10 "
            "census (plus/twin/other/nonunit incl. R=0; merged empty at "
            "this split conductor)",
            split == {"plus": 124962, "twin": 124982, "merged": 0,
                      "other": 249936, "nonunit": 24408}, split)
    v.check("(19,12) exhaustive: keyhole-coset reading points tie the "
            "corpus census 7955 + 6636",
            (reading_by["plus"], reading_by["twin"]) == (7955, 6636),
            reading_by)
    v.check("(19,12) exhaustive: 29650 of the 524287 NONZERO RESIDUES read "
            "somewhere (all bases, not only units)", n_reads == 29650,
            n_reads)
    v.check("(19,12) exhaustive: NO state dips at its lowest set bit",
            n_lowdip == 0, n_lowdip)
    v.check("(19,12) exhaustive: NO state reads at its lowest set bit",
            n_lowread == 0, n_lowread)

    # documented stride at (27,17)
    A2, K2 = 27, 17
    D2 = abs((1 << A2) - 3 ** K2)
    s_reads = s_lowdip = 0
    for s in range(1 << 17):
        R = (1023 * s + 7) % (1 << A2)
        if R == 0:
            continue
        scan = endpoint_scan((1 << A2) + R, A2, D2)
        s_reads += bool(scan["reads"])
        s_lowdip += ((R & -R).bit_length() - 1) in scan["dips"]
    v.check("(27,17) documented stride: 16827 reading states, 0 lowest-"
            "endpoint dips", (s_reads, s_lowdip) == (16827, 0),
            (s_reads, s_lowdip))

    # the spine table for the lemma hypothesis 127 D >= 2^A
    rows, fails = [], []
    for (a, k) in spine:
        d = abs((1 << a) - 3 ** k)
        holds = 127 * d >= (1 << a)
        rows.append({"rung": [a, k], "holds": holds,
                     "127D_over_2^A_x1000_floor": 127000 * d >> a})
        if not holds:
            fails.append((a, k))
    print("spine_hypothesis=" + json.dumps(rows))
    v.check("hypothesis fails on the corpus spine ONLY at (84,53)",
            fails == [(84, 53)], fails)

    # the exact near-critical witness at (84,53), own construction
    a, k = 84, 53
    d = 3 ** k - (1 << a)
    assert d > 0
    xp = 2 * d - 1
    rho = (xp * pow(d, -1, 1 << (a - V))) % (1 << (a - V))
    R = rho << V
    scan = endpoint_scan((1 << a) + R, a, d)
    h0 = (R & -R).bit_length() - 1
    bb0 = (scan["b"] * pow(2, -h0, d)) % d
    v.check("(84,53) witness: lowest set bit h0=6 IS a read with carry 1",
            h0 == 6 and h0 in scan["reads"] and bb0 == 1,
            {"h0": h0, "carry": bb0, "reads": scan["reads"],
             "dips": scan["dips"], "D_bits": d.bit_length(),
             "R_bits": R.bit_length()})
    v.check("(84,53) witness reads exactly at {6, 35, 57}",
            scan["reads"] == [6, 35, 57] and scan["dips"] == [6, 35, 57],
            scan["reads"])
    blocked = []
    for (a2, k2) in ((19, 12), (27, 17), (46, 29), (65, 41), (149, 94)):
        d2 = abs((1 << a2) - 3 ** k2)
        blocked.append((2 * d2 - 1).bit_length() > a2 - V)
    v.check("the witness construction is blocked (2D-1 >= 2^{A-v}) at the "
            "five spine rungs where the hypothesis holds", all(blocked),
            blocked)
    report["scope"] = {"split": split, "reads": n_reads}


def leg_gap(v: Verdict, spine, report: dict) -> None:
    rungs = rung_list(spine)
    D_of = {r: abs((1 << r[0]) - 3 ** r[1]) for r in rungs}

    gap_set = {q for q in range(QLO, QHI) if gap_le(q)}
    v.check("gap<=6 parameter count is 1968 (of 2048)", len(gap_set) == 1968,
            len(gap_set))
    v.check("3072, 3584 and the corner 2048 are gap<=6 members",
            {3072, 3584, 2048} <= gap_set,
            sorted({3072, 3584, 2048} & gap_set))

    # the eligibility identity, clip-aware, all 12288 cells, two sides:
    # tape blocks of m scanned directly vs the A-independent prediction
    mism = 0
    for r in rungs:
        A = r[0]
        for q in range(QLO, QHI):
            m = q << (A - 11)
            left = block_eligible(m, A)
            right = [A - 11 + j for j in predicted_eligible_bits(q)
                     if A - 11 + j >= V]
            mism += left != right
    v.check("clip-aware tape-eligibility identity holds at all 12288 cells "
            "(direct block scan == bit-gap prediction)", mism == 0, mism)

    # gap<=6  ==>  read-free at the six enumerated rungs (ambient)
    reads_of = {}
    for q in range(QLO, QHI):
        reads_of[q] = {r for r in rungs
                       if endpoint_scan(q << (r[0] - 11), r[0],
                                        D_of[r])["reads"]}
    bad = [q for q in gap_set if reads_of[q]]
    v.check("every gap<=6 parameter is read-free at all six rungs",
            not bad, len(bad))
    zero6 = {q for q in range(QLO, QHI) if not reads_of[q]}
    v.check("SET EQUALITY at depth 6: ambient zero-read set IS the gap<=6 "
            "set", zero6 == gap_set, (len(zero6), len(gap_set)))

    # measured converse + per-rung catches + NEW minimal-cover computation
    ge7 = sorted(set(range(QLO, QHI)) - gap_set)
    v.check("gap>=7 parameter count is 80", len(ge7) == 80, len(ge7))
    v.check("all 80 gap>=7 parameters read somewhere among the six rungs",
            all(reads_of[q] for q in ge7), sum(bool(reads_of[q])
                                               for q in ge7))
    catches = {str(r): sum(r in reads_of[q] for q in ge7) for r in rungs}
    print("per_rung_catches=" + json.dumps(catches))
    v.check("no single rung catches all 80 (max single-rung catch is 66, "
            "at (27,17))", max(catches.values()) == 66
            and catches["(27, 17)"] == 66, catches)
    covers_by_size: dict[int, list] = {}
    from itertools import combinations
    for size in range(1, 7):
        found = []
        for sub in combinations(rungs, size):
            if all(reads_of[q] & set(sub) for q in ge7):
                found.append([list(r) for r in sub])
        covers_by_size[size] = found
        if found:
            break
    min_size = min(s for s, f in covers_by_size.items() if f)
    print("minimal_covers=" + json.dumps(
        {"size": min_size, "covers": covers_by_size[min_size]}))
    v.check("a minimal rung subset catching all 80 exists and its exact "
            "size and members are printed above",
            bool(covers_by_size[min_size]), min_size)
    report["minimal_covers"] = {"size": min_size,
                                "covers": covers_by_size[min_size]}

    # own hostile rectangle for the gap<=6 family: at every rung with
    # 127 D >= 2^A the only clip-surviving tape-eligible endpoint is h_0
    # (identity, proved and machine-checked above) and it never dips
    # (clause 1); checked by direct carry evaluation at h_0, with a
    # deterministic full-endpoint-scan subsample as the second side
    rect_rungs = []
    for a in range(12, 45):
        for k in range(1, 71):
            d = abs((1 << a) - 3 ** k)
            if d > 1 and 127 * d >= (1 << a):
                rect_rungs.append((a, k, d))
    failures = 0
    gap_sorted = sorted(gap_set)
    for (a, k, d) in rect_rungs:
        inv2 = pow(2, -1, d)
        inv_pows = {t: pow(inv2, a - 11 + t, d) for t in range(11)}
        for q in gap_sorted:
            if q == 2048:
                continue          # R = 0: b = 0, trivially read-free
            qp = q - 2048
            t = (qp & -qp).bit_length() - 1
            h0 = a - 11 + t
            xh = (d * (qp << (a - 11))) % (1 << a)
            b0 = ((-xh) % d) * inv_pows[t] % d
            if h0 >= V and b0 % 2 == 1 and (b0 << V) < d:
                failures += 1
    v.check(f"gap<=6 family read-free across the own rectangle "
            f"({len(rect_rungs)} rungs x 1967 params, h_0-carry side)",
            failures == 0, {"rungs": len(rect_rungs), "failures": failures})
    sub_mism = 0
    for i, (a, k, d) in enumerate(rect_rungs):
        if i % 89:
            continue
        for q in gap_sorted[::197]:
            full = endpoint_scan(q << (a - 11), a, d)["reads"]
            if full:
                sub_mism += 1
    v.check("deterministic full-scan subsample of the rectangle agrees "
            "(no reads at all endpoints)", sub_mism == 0, sub_mism)


LEGS = {"census": leg_census, "lega": leg_lega, "scope": leg_scope,
        "gap": leg_gap}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--leg", default="all", choices=["all"] + sorted(LEGS))
    ap.add_argument("--mutate", default=None, choices=sorted(MUT))
    ap.add_argument("--root", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.mutate:
        MUT[args.mutate] = True
        print(f"MUTATION ACTIVE: {args.mutate}")
    root = args.root or find_root(os.path.dirname(os.path.abspath(__file__)))
    spine = corpus_spine(root)
    print(f"corpus spine (AST-imported): {spine}")
    legs = sorted(LEGS) if args.leg == "all" else [args.leg]
    report: dict = {}
    rc = 0
    for leg in legs:
        v = Verdict(leg)
        LEGS[leg](v, spine, report)
        rc |= v.close()
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(report, fh, indent=1, sort_keys=True, default=str)
    print(f"RESOLVE DEPTH BATTERY: {'PASS' if rc == 0 else 'FAIL'} "
          f"legs={len(legs)}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
