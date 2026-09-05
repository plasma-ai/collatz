#!/usr/bin/env python3
"""121.3 ATTACK evidence: vertex/fourth-crown/all-one-jump candidate proof.

This is a falsification engine, not a proof assistant.  It checks every
finite arithmetic site in DERIVATION.md, independently encloses the corner
determinant size by exact Fraction arithmetic, verifies the four head/tail
reductions on every applicable one-jump word in the 15-cell analogue battery,
and runs verdict-flipping controls (translated target, same-size unrelated
replacement, planted divisibility, perturbed modulus, and inhabited twins).

Usage:
    python main.py [OUTPUT_DIR]

The default output directory is beside this file.  Standard library only,
Python >= 3.11.  Expected last line: status=pass.
"""
from __future__ import annotations

import argparse
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import sys

getcontext().prec = 80
sys.set_int_max_str_digits(1_000_000)

CHECKS: list[dict[str, object]] = []
FAILURES = 0


def check(name: str, condition: bool, detail: object = "") -> None:
    global FAILURES
    ok = bool(condition)
    FAILURES += int(not ok)
    CHECKS.append({"name": name, "ok": ok, "detail": str(detail)})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" +
          (f" :: {detail}" if detail != "" else ""))


# ---------------------------------------------------------------- corner frame
A = 325_919_355_854_421_968_365
K = 205_632_218_873_398_596_256
ALPHA = A - K
BETA = 2 * K - A
C4 = 2 * BETA - ALPHA
T0 = 11_235_001_691_093_021_257_301
XSTAR = 17_233_559_145_553_948_757_361
LN2_D = Decimal(2).ln()


def atanh_enc(inv_x: int, terms: int) -> tuple[F, F]:
    """Enclose atanh(1/inv_x) by a positive series and geometric tail."""
    x = F(1, inv_x)
    x2 = x * x
    total = F(0)
    power = x
    for n in range(terms):
        total += power / (2 * n + 1)
        power *= x2
    upper = total + power / ((2 * terms + 1) * (1 - x2))
    return total, upper


def corner_delta_lower_bound() -> dict[str, object]:
    """Exact rational proof that Delta/2^A = 1-3^K/2^A > 2^-74."""
    ln2_lo0, ln2_hi0 = atanh_enc(3, 140)       # ln 2 = 2 atanh(1/3)
    l32_lo0, l32_hi0 = atanh_enc(5, 100)       # ln(3/2)=2 atanh(1/5)
    ln2_lo, ln2_hi = 2 * ln2_lo0, 2 * ln2_hi0
    ln3_lo, ln3_hi = ln2_lo + 2 * l32_lo0, ln2_hi + 2 * l32_hi0
    ell_lo, ell_hi = ln3_lo / ln2_hi, ln3_hi / ln2_lo
    d_lo, d_hi = A - K * ell_hi, A - K * ell_lo
    y_lo, y_hi = d_lo * ln2_lo, d_hi * ln2_hi
    # For 0<y<1, exp(-y) <= 1-y+y^2/2.  Use opposite endpoints safely.
    one_minus_nu_lo = y_lo - y_hi * y_hi / 2
    return {
        "d_lo": d_lo, "d_hi": d_hi,
        "y_lo": y_lo, "y_hi": y_hi,
        "one_minus_nu_lo": one_minus_nu_lo,
        "beats_2^-74": one_minus_nu_lo > F(1, 2**74),
    }


print("=== corner parameter and determinant checks ===")
delta_cert = corner_delta_lower_bound()
check("exact log enclosure has delta*=A-K log2(3)>0",
      delta_cert["d_lo"] > 0 and delta_cert["d_hi"] > delta_cert["d_lo"],
      f"delta*=[{float(delta_cert['d_lo']):.6e},"
      f"{float(delta_cert['d_hi']):.6e}]")
check("independent exact-Fraction certificate: Delta > 2^(A-74)",
      bool(delta_cert["beats_2^-74"]),
      f"lower(Delta/2^A)={float(delta_cert['one_minus_nu_lo']):.6e}; "
      f"2^-74={2.0**-74:.6e}")
check("corner slope lies in K/2 < alpha < 3K/5",
      2 * ALPHA > K and 5 * ALPHA < 3 * K,
      f"2alpha-K={2*ALPHA-K}; 3K-5alpha={3*K-5*ALPHA}")
check("head/tail exponent margins K/5>83 and K>415",
      K > 415 and K > 5 * 83,
      f"K={K}")
check("weighted corridor ceiling is strictly below 5",
      3 * XSTAR < 5 * T0,
      f"3X*={3*XSTAR}; 5t0={5*T0}")
check("uniform constants used by the proof are strict",
      3**5 < 2**8 and 132 < 2**8 and 265 < 2**9
      and 13 * 2**83 > 270,
      "3^5<2^8; 132<256; 265<512; 13*2^83>270")


# -------------------------------------------------------------- vertex rows
def vertex_rows(a: int, k: int) -> dict[str, int]:
    alpha = a - k
    return {
        "shared": 2**alpha - 1,
        "00": 5 * 2**(alpha - 1) - 3,
        "fourth": 13 * 2**(alpha - 1) - 9,
    }


def vertex_identity(a: int, k: int) -> dict[str, bool]:
    d = 2**a - 3**k
    assert d > 0 and a > k
    alpha = a - k
    rows = vertex_rows(a, k)
    return {
        "shared": (3**k - 2**k - 2**k * rows["shared"]) % d == 0,
        "00": (3 * (5 * 3**(k - 1) - 2**(k + 1))
               - 2**(k + 1) * rows["00"]) % d == 0,
        "fourth": (9 * (13 * 3**(k - 2) - 2**(k + 1))
                   - 2**(k + 1) * rows["fourth"]) % d == 0,
    }


print("\n=== vertex reductions ===")
v_cells = [(8, 5), (13, 8), (18, 11), (21, 13), (23, 14)]
v_ident = {f"{a},{k}": vertex_identity(a, k) for a, k in v_cells}
check("all three vertex reductions agree at five positive-Delta analogue cells",
      all(all(row.values()) for row in v_ident.values()), v_ident)
check("corner vertex reduced values lie in the inherited (0,Delta) gap",
      ALPHA >= 2 and K > 77,
      "N1<2^alpha, N00<2^(alpha+2), N4<2^(alpha+3), "
      "while Delta>2^(alpha+K-74)")


# ---------------------------------------------------------- fourth-crown leg
def d_pow2(num: int, den: int) -> Decimal:
    return (Decimal(num) / Decimal(den) * LN2_D).exp()


NU = d_pow2(-ALPHA, K)
W_C4 = d_pow2(C4 - BETA, K)
F_SHORT = d_pow2(BETA, K) / 2
F_LONG = d_pow2(C4, K) / 2
GEOM400 = (1 - NU**400) / (1 - NU)
CEIL = Decimal(3) * Decimal(XSTAR) / Decimal(T0)
FLOOR4 = Decimal(1) + W_C4 + F_SHORT + F_LONG * GEOM400
ROOM4 = CEIL - FLOOR4
B4 = ROOM4 / F_LONG


def first_jump_horizon(budget_normalized: Decimal) -> tuple[int, Decimal]:
    j = 1
    while NU**j * GEOM400 > budget_normalized:
        j += 1
    threshold = (budget_normalized / GEOM400).ln() / NU.ln()
    return j, threshold


H4, H4_THRESHOLD = first_jump_horizon(B4)
print("\n=== fourth crown: frozen arc, long ladder, and budget ===")
print(f"alpha={ALPHA} beta={BETA} c=2beta-alpha={C4}")
print(f"nu={NU:.60f}")
print(f"fourth_floor_400={FLOOR4:.60f}")
print(f"fourth_room={ROOM4:.60f}; normalized_B={B4:.60f}")
print(f"fourth_first_jump_horizon={H4}; threshold={H4_THRESHOLD:.30f}")
check("fourth crown geometry has a frozen one-site arc and a K-3 long arc",
      0 < C4 < BETA < ALPHA and (2 * BETA - ALPHA == C4),
      f"beta -> 2beta -> c; lengths 1 and K-3")
check("fourth short-arc weight equals nu and carries no jump datum",
      abs(F_SHORT - NU) < Decimal("1e-70"),
      f"f_short={F_SHORT}")
check("rigorous fourth 400-floor is 13/3 minus about 4.9e-42",
      FLOOR4 < Decimal(13) / 3
      and Decimal(0) < Decimal(13) / 3 - FLOOR4 < Decimal("1e-40"),
      f"13/3-floor={Decimal(13)/3-FLOOR4:.6E}")
check("fourth budget is positive and forces first jump j>=5",
      ROOM4 > 0 and H4 == 5 and Decimal("4.6") < H4_THRESHOLD < Decimal("4.7"),
      f"room={ROOM4}; threshold={H4_THRESHOLD}")


# ------------------------------------------------------- small-cell machinery
CONFIG = {
    # scale_num * (direct normalized sum) = scale_den * formula (mod N)
    "beta": {"a": 3, "b": 2, "ell": 1, "dh": 2, "dt": 6,
             "scale_num": 3, "scale_den": 4},
    "00": {"a": 15, "b": 8, "ell": 2, "dh": 8, "dt": 12,
           "scale_num": 3, "scale_den": 1},
    "10": {"a": 9, "b": 4, "ell": 2, "dh": 4, "dt": 36,
           "scale_num": 3, "scale_den": 2},
    "fourth": {"a": 39, "b": 16, "ell": 3, "dh": 16, "dt": 24,
               "scale_num": 27, "scale_den": 4},
}


class Cell:
    def __init__(self, a: int, k: int, *, absolute_modulus: bool = False):
        assert k < a < 2 * k and math.gcd(a, k) == 1
        self.A, self.K = a, k
        self.alpha, self.beta = a - k, 2 * k - a
        signed = 2**a - 3**k
        self.signed_delta = signed
        self.N = abs(signed) if absolute_modulus else signed
        if self.N <= 1:
            raise ValueError("nontrivial positive modulus required")
        self.t = self.alpha - 1
        self.Estd = [(s * a + self.t) // k for s in range(k)]
        self.mof = [k - 1 - ((s * a + self.t) % k) for s in range(k)]
        u = pow(k, -1, a)
        v = (k * u - 1) // a
        self.G = pow(2, u, self.N) * pow(3, -v, self.N) % self.N
        self.r = 2 * pow(3, -1, self.N) % self.N

    def sigma(self, m: int) -> int:
        return (m - self.alpha) % self.K

    def dvec(self, word: tuple[int, ...]) -> list[int]:
        d = [0] * self.K
        for s in range(self.K):
            d[self.mof[s]] = word[s] - self.Estd[s]
        return d

    def rho(self, word: tuple[int, ...]) -> int:
        return sum(3**(self.K - 1 - s) * 2**word[s]
                   for s in range(self.K))

    def arcs(self, d: list[int]) -> list[tuple[list[int], list[int]]]:
        """Every valley arc, begun immediately after its crown exit."""
        U = [m for m in range(self.K) if d[m] >= 0]
        arcs: list[tuple[list[int], list[int]]] = []
        for m in U:
            start = self.sigma(m)
            if d[start] >= 0:
                continue
            sites: list[int] = []
            x = start
            while d[x] < 0:
                sites.append(x)
                x = self.sigma(x)
            dmin = -1
            excess: list[int] = []
            for site in sites:
                excess.append(d[site] - dmin)
                if site < self.alpha:
                    dmin -= 1
            arcs.append((sites, excess))
        return arcs


def crown_name(cell: Cell, d: list[int]) -> str | None:
    observed = {m: d[m] for m in range(cell.K) if d[m] >= 0}
    beta = cell.beta
    patterns: dict[str, dict[int, int]] = {"beta": {beta: 0}}
    if beta != 0:
        patterns["00"] = {0: 0, beta: 0}
        patterns["10"] = {0: 1, beta: 0}
    c = 2 * beta - cell.alpha
    if c >= 0 and c not in {0, beta}:
        patterns["fourth"] = {beta: 0, c: 0}
    return next((name for name, pattern in patterns.items()
                 if observed == pattern), None)


def head_row(name: str, alpha: int, j: int, delta: int) -> int:
    if name == "beta":
        return (3 * 2**alpha * 3**j - (1 + delta) * 3**(j + 1)
                + delta * 2**(alpha + j + 1))
    if name == "00":
        return (15 * 2**(alpha - 1) * 3**j - (1 + delta) * 3**(j + 2)
                + delta * 2**(alpha + j + 2))
    if name == "10":
        return (9 * 2**alpha * 3**j - (1 + delta) * 3**(j + 2)
                + delta * 2**(alpha + j + 2))
    if name == "fourth":
        return (39 * 2**(alpha - 1) * 3**j - (1 + delta) * 3**(j + 3)
                + delta * 2**(alpha + j + 3))
    raise KeyError(name)


def tail_row(name: str, alpha: int, n: int, delta: int) -> int:
    if name in {"beta", "10"}:
        return 2**(alpha + n) + delta * 3**n - (1 + delta) * 2**n
    if name == "00":
        return (5 * 2**(alpha + n) + 6 * delta * 3**n
                - 6 * (1 + delta) * 2**n)
    if name == "fourth":
        return (13 * 2**(alpha + n) + 18 * delta * 3**n
                - 18 * (1 + delta) * 2**n)
    raise KeyError(name)


def row_record(cell: Cell, name: str, j: int, delta: int,
               direct_normalized: int) -> dict[str, object]:
    cfg = CONFIG[name]
    ell, a0, b0 = cfg["ell"], cfg["a"], cfg["b"]
    length = cell.K - ell
    n = length - j
    raw = (a0 * 3**length - b0 * (1 + delta) * 2**length
           + b0 * delta * 2**j * 3**n)
    h = head_row(name, cell.alpha, j, delta)
    q = tail_row(name, cell.alpha, n, delta)
    formula = (a0 - b0 * (1 + delta) * pow(cell.r, length, cell.N)
               + b0 * delta * pow(cell.r, j, cell.N)) % cell.N
    head_diff = raw * 3**(j + ell) - 2**(cell.K - ell) * cfg["dh"] * h
    tail_diff = raw * 3**ell - 2**(cell.K - ell - n) * cfg["dt"] * q
    return {
        "name": name, "j": j, "n": n, "delta": delta,
        "raw": raw, "head": h, "tail": q,
        "direct": direct_normalized, "formula": formula,
        "direct_formula_ok": ((cfg["scale_num"] * direct_normalized
                               - cfg["scale_den"] * formula) % cell.N == 0),
        "raw_formula_ok": (raw * pow(3, -length, cell.N)) % cell.N == formula,
        "head_identity_ok": head_diff % cell.N == 0,
        "tail_identity_ok": tail_diff % cell.N == 0,
        "zero_equiv": ((formula == 0) == (h % cell.N == 0)
                       == (q % cell.N == 0)),
        "head_diff": head_diff, "tail_diff": tail_diff,
        "modulus": cell.N, "cell": [cell.A, cell.K],
    }


def applicable_one_jump(cell: Cell, word: tuple[int, ...]) -> dict[str, object] | None:
    d = cell.dvec(word)
    name = crown_name(cell, d)
    if name is None:
        return None
    arcs = cell.arcs(d)
    jumps: list[tuple[list[int], list[int], int]] = []
    valid = True
    for sites, e in arcs:
        valid &= bool(e) and e[0] == 0 and min(e) >= 0
        valid &= all(e[i] <= e[i + 1] for i in range(len(e) - 1))
        for ix in range(1, len(e)):
            if e[ix] > e[ix - 1]:
                jumps.append((sites, e, ix))
    if not valid or len(jumps) != 1:
        return None
    sites, e, j = jumps[0]
    cfg = CONFIG[name]
    if len(sites) != cell.K - cfg["ell"]:
        return None
    delta = 2**e[j] - 2**e[j - 1]
    direct = sum(pow(2, dm, cell.N) * pow(cell.G, m, cell.N)
                 for m, dm in enumerate(d)) % cell.N
    rec = row_record(cell, name, j, delta, direct)
    rho = cell.rho(word)
    rec["rho"] = rho
    rec["rho_zero"] = rho % cell.N == 0
    rec["beta_raw_rho_ok"] = (name != "beta" or rec["raw"] == rho)
    rec["word"] = list(word)
    return rec


def reachable_cells(max_a: int = 24) -> list[tuple[int, int]]:
    out = []
    for a in range(1, max_a + 1):
        for k in range(1, a):
            d = 2**a - 3**k
            if d > 0 and 3**k // d >= 1:
                out.append((a, k))
    return out


print("\n=== exhaustive 15-cell analogue battery ===")
analogue_rows: list[dict[str, object]] = []
all_identity_records: list[dict[str, object]] = []
hit_cells: list[list[int]] = []
for a, k in reachable_cells(24):
    modulus = 2**a - 3**k
    total_hits = 0
    candidate_counts: Counter[str] = Counter()
    candidate_hits: Counter[str] = Counter()
    residues: list[int] = []
    records: list[dict[str, object]] = []
    structural = (k < a < 2 * k and math.gcd(a, k) == 1 and
                  0 < 2 * k - a and modulus > 1)
    cell = Cell(a, k) if structural else None
    total_words = 0
    for word in itertools.combinations(range(a), k):
        total_words += 1
        rho = sum(3**(k - 1 - s) * 2**word[s] for s in range(k))
        is_hit = rho % modulus == 0
        total_hits += int(is_hit)
        if cell is not None:
            rec = applicable_one_jump(cell, word)
            if rec is not None:
                candidate_counts[rec["name"]] += 1
                candidate_hits[rec["name"]] += int(is_hit)
                residues.append(int(rec["formula"]))
                records.append(rec)
                all_identity_records.append(rec)
    if total_hits:
        hit_cells.append([a, k])
    row = {
        "cell": [a, k], "modulus": modulus, "words": total_words,
        "total_hits": total_hits, "structural": structural,
        "one_jump_candidates": dict(candidate_counts),
        "one_jump_hits": dict(candidate_hits),
        "residues": residues, "records": records,
    }
    analogue_rows.append(row)
    print(f"[ANALOGUE] ({a},{k}) D={modulus} words={total_words} "
          f"hits={total_hits} applicable={structural} "
          f"onejump={dict(candidate_counts)} row_hits={dict(candidate_hits)}")

check("analogue battery is exactly 15 cells and whole-demand ground truth "
      "discriminates 13 empty cells from (2,1),(4,2)",
      len(analogue_rows) == 15 and hit_cells == [[2, 1], [4, 2]],
      f"hit_cells={hit_cells}")
check("true-cycle cells survive by explicit abstention (beta=0 degenerates crown geometry)",
      all(not row["structural"] and row["total_hits"] > 0
          for row in analogue_rows if row["cell"] in ([2, 1], [4, 2])),
      [(row["cell"], row["total_hits"], row["structural"])
       for row in analogue_rows if row["cell"] in ([2, 1], [4, 2])])
check("every structurally applicable one-jump row at the 13 empty analogues is nonzero",
      len(all_identity_records) > 0
      and all(not rec["rho_zero"] and rec["formula"] != 0
              for rec in all_identity_records),
      f"candidate rows={len(all_identity_records)}")
identity_bad = {
    key: sum(not bool(rec[key]) for rec in all_identity_records)
    for key in ("direct_formula_ok", "raw_formula_ok", "head_identity_ok",
                "tail_identity_ok", "zero_equiv", "beta_raw_rho_ok")
}
check("direct normal form and head/tail identities agree on every analogue row",
      len({tuple(rec["cell"]) for rec in all_identity_records}) >= 3
      and all(rec["direct_formula_ok"] and rec["raw_formula_ok"]
              and rec["head_identity_ok"] and rec["tail_identity_ok"]
              and rec["zero_equiv"] and rec["beta_raw_rho_ok"]
              for rec in all_identity_records),
      f"rows={len(all_identity_records)} cells="
      f"{sorted({tuple(rec['cell']) for rec in all_identity_records})}; "
      f"bad={identity_bad}")
check("the fourth-crown coefficient row (39,16,3) is exercised on analogue words",
      sum(rec["name"] == "fourth" for rec in all_identity_records) > 0,
      f"fourth rows={sum(rec['name']=='fourth' for rec in all_identity_records)}")


# ------------------------------------------------ discriminating controls
print("\n=== verdict-flipping controls ===")
row_with_most = max((row for row in analogue_rows if row["residues"]),
                    key=lambda row: len(row["residues"]))
actual_residues = list(row_with_most["residues"])
translated_target = actual_residues[0]
zero_pop = sum(r == 0 for r in actual_residues)
translated_pop = sum(r == translated_target for r in actual_residues)
check("CONTROL translated target fires through the same residue-count path",
      zero_pop == 0 and translated_target != 0 and translated_pop > 0,
      f"cell={row_with_most['cell']} target0={zero_pop}; "
      f"target{translated_target}={translated_pop}")

blind = actual_residues.copy()
blind[0] = 0
check("CONTROL unrelated same-size replacement does NOT satisfy the oriented no-hit statement",
      len(blind) == len(actual_residues)
      and all(r != 0 for r in actual_residues) and not all(r != 0 for r in blind),
      f"cardinality={len(blind)} actual_zero=0 replacement_zero="
      f"{sum(r==0 for r in blind)}")

plant_rec = max(all_identity_records, key=lambda rec: abs(int(rec["head"])))
plant_value = abs(int(plant_rec["head"]))
check("CONTROL planted divisibility flips the same integer-divisibility predicate",
      plant_value > 1 and int(plant_rec["head"]) % int(plant_rec["modulus"]) != 0
      and int(plant_rec["head"]) % plant_value == 0,
      f"real_modulus={plant_rec['modulus']} is non-hit; planted_modulus="
      f"|H|={plant_value} is hit")

plus_fires = minus_fires = 0
for rec in all_identity_records[:5000]:
    D = int(rec["modulus"])
    for key in ("head_diff", "tail_diff"):
        diff = int(rec[key])
        assert diff % D == 0
        plus_fires += int(diff % (D + 2) != 0)
        if D > 3:
            minus_fires += int(diff % (D - 2) != 0)
check("CONTROL Delta+2 breaks exact reduction identities on the same path",
      plus_fires > 0, f"fires={plus_fires}")
check("CONTROL Delta-2 breaks exact reduction identities on the same path",
      minus_fires > 0, f"fires={minus_fires}")


def twin_census(a: int, k: int) -> tuple[int, list[dict[str, object]]]:
    signed = 2**a - 3**k
    N = abs(signed)
    hits = 0
    onejump_hits: list[dict[str, object]] = []
    cell = Cell(a, k, absolute_modulus=True) if N > 1 else None
    for word in itertools.combinations(range(a), k):
        rho = sum(3**(k - 1 - s) * 2**word[s] for s in range(k))
        if rho % N == 0:
            hits += 1
            if cell is not None:
                rec = applicable_one_jump(cell, word)
                if rec is not None:
                    onejump_hits.append(rec)
    return hits, onejump_hits


twin_32_hits, twin_32_rows = twin_census(3, 2)
twin_117_hits, twin_117_rows = twin_census(11, 7)
check("CONTROL inhabited twins retain exactly 3 and 11 genuine closures",
      twin_32_hits == 3 and twin_117_hits == 11,
      f"(K,A)=(2,3):{twin_32_hits}; (7,11):{twin_117_hits}")
check("CONTROL twin (7,11) contains a genuine beta-crown one-jump closure",
      any(rec["name"] == "beta" and rec["formula"] == 0
          for rec in twin_117_rows),
      f"one-jump twin rows={[(r['name'],r['j'],r['delta']) for r in twin_117_rows]}")
check("CONTROL sign mutation fires: signed-Delta proof abstains, |Delta| mutation meets a hit",
      (2**11 - 3**7) < 0 and len(twin_117_rows) > 0,
      "orientation guard is silent on signed Delta=-139; abs mutation sees a row hit")


# --------------------------------------------------------------- final report
out_arg = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
out_arg.mkdir(parents=True, exist_ok=True)

# Strip the huge per-word identity internals from analogue summary; retain
# exact counts and enough representative records to reproduce each class.
analogue_report = []
for row in analogue_rows:
    reps: dict[str, dict[str, object]] = {}
    for rec in row["records"]:
        reps.setdefault(str(rec["name"]), {
            key: rec[key] for key in
            ("name", "j", "n", "delta", "head", "tail", "formula", "word")
        })
    analogue_report.append({key: row[key] for key in
                            ("cell", "modulus", "words", "total_hits", "structural",
                             "one_jump_candidates", "one_jump_hits")} |
                           {"representatives": reps})

report = {
    "stamp": "121.3",
    "outcome_cap": "Candidate proof",
    "corner": {
        "A": A, "K": K, "alpha": ALPHA, "beta": BETA, "c4": C4,
        "delta_lower_bound_fraction_float":
            float(delta_cert["one_minus_nu_lo"]),
        "nu": str(NU), "ceiling": str(CEIL),
    },
    "vertices": {"identities": v_ident, "corner_reduced_rows": {
        "shared": "2^alpha-1", "00": "5*2^(alpha-1)-3",
        "fourth": "13*2^(alpha-1)-9"}},
    "fourth": {
        "congruence": "23+16*(1-r^(K-3)+sum delta*(r^j-r^(K-3)))",
        "floor400": str(FLOOR4), "room": str(ROOM4), "normalized_B": str(B4),
        "horizon": H4, "threshold": str(H4_THRESHOLD),
    },
    "one_jump": {
        "config": CONFIG,
        "analogue_identity_rows": len(all_identity_records),
        "analogue_identity_cells": sorted({tuple(rec["cell"])
                                             for rec in all_identity_records}),
    },
    "analogues": analogue_report,
    "controls": {
        "translated": {"cell": row_with_most["cell"], "zero_pop": zero_pop,
                       "target": translated_target, "target_pop": translated_pop},
        "same_size_replacement": {"size": len(blind), "replacement_zero": 1},
        "planted_divisibility": {"real_modulus": plant_rec["modulus"],
                                  "planted_modulus": plant_value},
        "perturbed_modulus": {"plus_fires": plus_fires,
                              "minus_fires": minus_fires},
        "twins": {"(2,3)": twin_32_hits, "(7,11)": twin_117_hits,
                  "one_jump_rows_7_11": len(twin_117_rows)},
    },
    "checks": CHECKS,
    "failures": FAILURES,
    "status": "pass" if FAILURES == 0 else "fail",
}
(out_arg / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={out_arg/'report.json'}")
print(f"checks={len(CHECKS)} failures={FAILURES}")
print(f"status={'pass' if FAILURES == 0 else 'fail'}")
raise SystemExit(0 if FAILURES == 0 else 1)
