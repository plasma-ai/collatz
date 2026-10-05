#!/usr/bin/env python3
"""Exact finite evidence for THEOREM S: the sparse sub-critical witness.

RESOLVE's own product (138.1).  Builds an explicit corner word in L528's shape
at V = 3 whose depth<=3 pd gaps are unbounded (runs R_i -> infinity force the
gaps past (3/2)(R_i - 3), THEOREM A) and which is nonetheless sub-critical
(each filler stretch is grown until floor(rho) >= 2 R_i before the insertion,
so hat_delta >= R_i at every insertion window and -> infinity overall): the
fourth cell of the gap-geometry x deficit-sign table, complementing the
bounded-run family (dense sub-critical) and CONVERGE's sparse super-critical
witness.  Bounded-gap super-critical is empty by THEOREM C.

Notation is the corpus's: for a word w, d_k is the length of the run of ones
starting at k (0 at a zero), a_k = 3 d_k - 2k, and k is pd when a_k >= a_j for
every j >= k (`reanchor_realizer_pinch`, Notation).  Block words are L647's:
(d_j, g_j), D_j = sum d_i, N_j = sum (d_i+g_i), carry
c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j}(3^{d_{j+1}} - 2^{d_{j+1}}), and the window
scalars are bridge N1's at (t,L) = (N_j, d_{j+1}).

Usage:  python sparse_subcritical_driver.py [OUTPUT_JSON]

Stdlib only, exact int/Fraction (Decimal only as an independent second route
for floor computations).  Every asserted check is exit-determining: the first
false predicate writes a FAIL report and returns nonzero.  Three mutation
controls rebuild the object and require a named predicate to fail.
"""

from __future__ import annotations

import json
import platform
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
from typing import Sequence


V_CAP = 3               # the depth bound the L528 shape is tested at
STAGES = 8
R_SEQ = [4 * (i + 2) for i in range(STAGES)]        # 8, 12, ..., 36: unbounded
BURN_IN = 8
RHO_MARGIN = Fraction(2)          # grow filler until floor(rho) >= 2 R_i
MIN_FILLER = Fraction(3, 2)       # and at least ceil((3/2) R_i) filler blocks

getcontext().prec = 200


class GateFailure(Exception):
    def __init__(self, name: str, detail: str):
        super().__init__(f"{name}: {detail}")
        self.name = name
        self.detail = detail


class Gate:
    def __init__(self) -> None:
        self.checks: list[dict[str, object]] = []

    def require(self, name: str, condition: bool, detail: str = "") -> None:
        if not condition:
            raise GateFailure(name, detail)
        self.checks.append({"name": name, "status": "PASS", "detail": detail})


# ---------------------------------------------------------------- primitives
def parity_word(blocks: Sequence[tuple[int, int]]) -> list[int]:
    out: list[int] = []
    for d, g in blocks:
        out += [1] * d + [0] * g
    return out


def run_depths(word: Sequence[int]) -> list[int]:
    """d_k: the length of the run of ones starting at k."""
    depths = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        depths[k] = run
    return depths


def pd_times(depths: Sequence[int]) -> list[int]:
    """k pd iff a_k = 3 d_k - 2k is >= a_j for every j >= k."""
    a = [3 * depths[k] - 2 * k for k in range(len(depths))]
    out: list[int] = []
    best: int | None = None
    for k in range(len(a) - 1, -1, -1):
        if best is None or a[k] >= best:
            best = a[k]
            out.append(k)
    return sorted(out)


def carry_rows(blocks: Sequence[tuple[int, int]]) -> list[tuple[int, int, int]]:
    D = N = c = 0
    rows = [(D, N, c)]
    for d, g in blocks:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
        rows.append((D, N, c))
    return rows


def rho_floor(D: int, N: int) -> int:
    """floor(rho) = floor(D log2 3) - N, exactly."""
    return (3**D).bit_length() - 1 - N


def window_scalars(blocks, rows, j: int) -> tuple[int, int]:
    """(delta_j, hat_delta_j) -- bridge N1's window scalars at (N_j, d_{j+1})."""
    D, N, c = rows[j]
    L = blocks[j][0]
    return (3**D + c).bit_length() - 1 - N - L, rho_floor(D, N) - L


def n1_bound_below_half(rows, blocks, j: int) -> bool:
    """N1(1)'s unconditional bound is < 1/2 (so it forces no digit)."""
    D, N, c = rows[j]
    L = blocks[j][0]
    numerator = (1 << (N + L)) - (1 << N) - c
    return numerator <= 0 or 2 * numerator < 3**D


def shadow_violation(depths: Sequence[int], *, slope_num: int = 2, slope_den: int = 3,
                     starts: Sequence[int] | None = None) -> tuple[int, int] | None:
    """First (k,m) with d_m > d_k + (slope)(m-k) over the given start times."""
    if starts is None:
        starts = pd_times(depths)
    for k in starts:
        for m in range(k + 1, len(depths)):
            if slope_den * depths[m] > slope_den * depths[k] + slope_num * (m - k):
                return k, m
    return None


def forward_orbit_depths(seed: int, length: int) -> tuple[list[int], list[int], int]:
    x = seed
    bits, depths = [], []
    for _ in range(length):
        bits.append(x & 1)
        depths.append(((x + 1) & -(x + 1)).bit_length() - 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return bits, depths, x


def cylinder_min(D: int, N: int, c: int) -> int:
    mod = 1 << N
    r = (-c * pow(pow(3, D, mod), -1, mod)) % mod
    return r or mod


# ------------------------------------------------------------------ the word
def sparse_subcritical_witness(
    stages: int,
    r_seq: Sequence[int],
    *,
    rho_margin: Fraction = RHO_MARGIN,
    min_filler: Fraction = MIN_FILLER,
) -> tuple[list[tuple[int, int]], list[tuple[int, int]], list[int]]:
    """Filler stretches of (2,1), each grown until floor(rho) >= rho_margin*R_i
    AND the stretch has at least ceil(min_filler*R_i) blocks, closed by one
    insertion block (R_i, 1).

    The margin inverts CONVERGE's sparse witness: there the record run is sized
    to outrun the accumulated rho (super-critical by design); here the filler
    is grown until rho outruns twice the coming run (sub-critical by design).
    `rho_margin` below 1 is mutation MS1; `r_seq` capped at V is mutation MS2.
    """
    blocks: list[tuple[int, int]] = [(2, 1)] * BURN_IN
    D = N = 0
    for d, g in blocks:
        D += d
        N += d + g
    spans: list[tuple[int, int]] = []
    ins_idx: list[int] = []
    for R in r_seq[:stages]:
        first, k = len(blocks), 0
        while k < -(-(min_filler * R).numerator // (min_filler * R).denominator) \
                or rho_floor(D, N) < rho_margin * R:
            blocks.append((2, 1))
            D += 2
            N += 3
            k += 1
        spans.append((first, k))
        ins_idx.append(len(blocks))
        blocks.append((R, 1))
        D += R
        N += R + 1
    return blocks, spans, ins_idx


def stage_time_span(rows, first_block: int, filler_blocks: int) -> tuple[int, int]:
    return rows[first_block][1], rows[first_block + filler_blocks][1]


def decimal_rho_floor(D: int, N: int) -> int:
    """Independent second route: floor(D log2 3) - N via 200-digit Decimal."""
    log2_3 = Decimal(3).ln() / Decimal(2).ln()
    return int((Decimal(D) * log2_3).to_integral_value(rounding="ROUND_FLOOR")) - N


def decimal_delta(D: int, N: int, c: int, L: int) -> int:
    """Independent second route: floor(log2(3^D + c)) - N - L via Decimal."""
    lam = Decimal(3**D + c)
    val = lam.ln() / Decimal(2).ln()
    return int(val.to_integral_value(rounding="ROUND_FLOOR")) - N - L


# ------------------------------------------------------------------------ run
def run(output: Path) -> int:
    gate = Gate()
    report: dict[str, object] = {
        "status": "RUNNING",
        "python": platform.python_version(),
        "arithmetic": "Python exact int + fractions.Fraction (+ Decimal second route)",
        "scope": "finite identity, stratum and realization checks only; no L528 conclusion",
        "parameters": {"V_cap": V_CAP, "stages": STAGES, "R_seq": R_SEQ,
                       "burn_in": BURN_IN, "rho_margin": str(RHO_MARGIN),
                       "min_filler": str(MIN_FILLER)},
    }

    try:
        wit, spans, ins_idx = sparse_subcritical_witness(STAGES, R_SEQ)
        rows = carry_rows(wit)
        word = parity_word(wit)
        depths = run_depths(word)
        wpd = pd_times(depths)
        bd_pd = [k for k in wpd if depths[k] <= V_CAP]

        # -- corner-word membership (NT, ledger, H2_3 cofinal) ---------------
        # per-block growth factor >= 9/8 exactly: 8*3^d >= 9*2^{d+g}, strict
        # rho increase from 3^d > 2^{d+g}.
        gate.require(
            "S:block-factor-all",
            all(8 * 3**d >= 9 * 2**(d + g) and 3**d > 2**(d + g) for d, g in wit),
            "8*3^d >= 9*2^{d+g} and 3^d > 2^{d+g} at every block",
        )
        # global exact NT certificate: 3^{D_j} * 8^j >= 2^{N_j} * 9^j at all j.
        gate.require(
            "S:nt-exact",
            all(3**D * 8**j >= (1 << N) * 9**j for j, (D, N, _) in enumerate(rows)),
            "rho_j >= j log2(9/8) in exact integer form",
        )
        floors = [rho_floor(D, N) for D, N, _ in rows[1:]]
        gate.require("S:rho-trend", floors[-1] > floors[len(floors) // 2] > floors[8],
                     f"floor(rho) trend {floors[8]} -> {floors[len(floors)//2]} -> {floors[-1]}")
        ledger_tail = sum(Fraction(1, 2 ** max(0, r)) for r in floors[len(floors) // 2:])
        gate.require("S:ledger-tail", ledger_tail < Fraction(1, 100),
                     f"tail sum of 2^-floor(rho) = {float(ledger_tail):.3e}")
        h2 = sum(1 for j in range(len(wit) - 1)
                 if 3 * wit[j + 1][0] <= 2 * wit[j][1] + 5 * V_CAP)
        gate.require("S:h2-cofinal", h2 >= len(wit) - 1 - STAGES,
                     f"H2_{V_CAP} at {h2}/{len(wit)-1} indices (fails only before insertions)")

        # -- sub-criticality (the deficit escapes upward everywhere) ---------
        J0 = next(j for j in range(len(rows)) if rho_floor(rows[j][0], rows[j][1]) >= 4)
        scal = [window_scalars(wit, rows, j) for j in range(len(wit))]
        gate.require(
            "S:subcritical-tail",
            all(hat >= 1 for _, hat in scal[J0:]),
            f"hat_delta >= 1 for every window j >= J0 = {J0}",
        )
        gate.require(
            "S:delta-ge-hat",
            all(delta >= hat for delta, hat in scal),
            "delta >= hat_delta at every window (Gamma >= 0)",
        )
        margins = [scal[j][1] for j in ins_idx]
        gate.require(
            "S:insertion-margin",
            all(m >= R for m, R in zip(margins, R_SEQ))
            and all(b > a for a, b in zip(margins, margins[1:])),
            f"hat_delta at insertion windows = {margins} >= R_i = {R_SEQ}, strictly increasing",
        )
        gate.require(
            "S:n1-vacuous-tail",
            all(n1_bound_below_half(rows, wit, j) for j in range(J0, len(wit))),
            "N1(1) bound < 1/2 for every window j >= J0, insertions included",
        )
        gate.require(
            "S:no-supercritical-window",
            max(-delta for delta, _ in scal[J0:]) <= -1,
            f"max Delta_j past J0 = {max(-d for d, _ in scal[J0:])}; overall max = {max(-d for d, _ in scal)}",
        )

        # -- shape at V = 3 and sparsity --------------------------------------
        gate.require("S:shadow-cap", shadow_violation(depths) is None,
                     "THEOREM A holds on the witness word")
        stage_hits = []
        for first, k in spans:
            t0, t1 = stage_time_span(rows, first, k)
            stage_hits.append(any(t0 <= m < t1 for m in bd_pd))
        gate.require(
            "S:bd-pd-per-stage",
            all(stage_hits[:-1]),
            f"depth<={V_CAP} pd time per stage filler: {stage_hits} (last stage horizon-affected)",
        )
        straddle = []
        for i, j in enumerate(ins_idx[:-1]):
            s = rows[j][1]                                   # insertion run start
            prior = max(k for k in bd_pd if k <= s)
            nxt = min(k for k in bd_pd if k > s)
            need = Fraction(3, 2) * (R_SEQ[i] - V_CAP)
            gate.require(
                f"S:straddle-gap:{i}",
                s - prior >= need and nxt - prior >= need,
                f"R={R_SEQ[i]}: run-start clearance {s - prior}, gap {nxt - prior}, need {float(need):.1f}",
            )
            straddle.append(nxt - prior)
        gate.require(
            "S:gap-growth",
            all(b > a for a, b in zip(straddle, straddle[1:])),
            f"straddling depth<={V_CAP} pd gaps strictly increase: {straddle}",
        )

        # -- transfer identity, two independent routes -----------------------
        for j in sorted(set(ins_idx + [J0, len(wit) // 2, len(wit) - 1])):
            D, N, c = rows[j]
            L = wit[j][0]
            gate.require(
                f"S:two-route-hat:{j}",
                rho_floor(D, N) == decimal_rho_floor(D, N),
                f"floor(rho) = {rho_floor(D, N)} by bit_length and Decimal",
            )
            gate.require(
                f"S:identity3:{j}",
                scal[j][0] == decimal_delta(D, N, c, L),
                f"delta = {scal[j][0]} by bit_length and Decimal(log2 Lambda)",
            )

        # -- realization data (actual orbit, not a cylinder count) ------------
        Dw, Nw, cw = rows[-1]
        seed = cylinder_min(Dw, Nw, cw)
        bits, odepths, x_end = forward_orbit_depths(seed, Nw)
        gate.require("S:actual-realizer", bits == word, f"seed_bits={seed.bit_length()}")
        gate.require("S:orbit-depths", odepths == depths,
                     "v2(T^k(n)+1) equals the word's run depths at every position")
        gate.require("S:orbit-pd-match", pd_times(odepths) == wpd,
                     f"pd inventory identical on the orbit ({len(wpd)} pd times)")
        gate.require("S:master", (1 << Nw) * x_end == 3**Dw * seed + cw,
                     "2^N x_N = 3^D n + c at the endpoint")
        # anchors: closed form (3^d x + 3^d - 2^d)/2^{d+1} matches the orbit
        # and strictly increases (divergence certificate, coefficient >= 9/8).
        x = seed
        anchors_ok = mono_ok = True
        for d, g in wit:
            x_next_num = 3**d * x + (3**d - 2**d)
            if x_next_num % 2**(d + 1):
                anchors_ok = False
                break
            x_next = x_next_num // 2**(d + 1)
            y = x
            for _ in range(d):
                y = (3 * y + 1) // 2
            for _ in range(g):
                y //= 2
            anchors_ok = anchors_ok and (y == x_next)
            mono_ok = mono_ok and (x_next > x)
            x = x_next
        gate.require("S:anchor-closed-form", anchors_ok,
                     "block map (3^d x + 3^d - 2^d)/2^{d+1} matches the orbit at every block")
        gate.require("S:anchor-monotone", mono_ok,
                     "anchors strictly increase (coefficient 3^d/2^{d+1} >= 9/8)")
        # A1 instance and Phi monotone on realizer-known prefixes.
        phis = []
        for j in sorted(set(ins_idx + [len(wit)])):
            D, N, c = rows[j]
            rep = (c * pow(pow(2, N, 3**D), -1, 3**D)) % (3**D) or 3**D
            n_min = cylinder_min(D, N, c)
            gate.require(
                f"S:a1:{j}",
                rep * (1 << N) == 3**D * n_min + c,
                f"rep * 2^N = 3^D n_min + c at block {j}",
            )
            phis.append(Fraction(rep * (1 << N), 3**D))
        phi_log2 = phis[-1].numerator.bit_length() - phis[-1].denominator.bit_length()
        gate.require("S:phi-increasing", all(b > a for a, b in zip(phis, phis[1:])),
                     f"Phi strictly increases over checked prefixes; "
                     f"log2(final Phi) ~ {phi_log2} (unbounded-looking, as an unrealized word demands)")

        # -- mutation controls -------------------------------------------------
        # MS1: the 2R rho-margin is load-bearing -- grown only to R/2 the
        # insertion windows go super-critical (S:subcritical-tail fails).
        m1_wit, _, m1_ins = sparse_subcritical_witness(
            STAGES, R_SEQ, rho_margin=Fraction(1, 2), min_filler=Fraction(1))
        m1_rows = carry_rows(m1_wit)
        m1_J0 = next(j for j in range(len(m1_rows))
                     if rho_floor(m1_rows[j][0], m1_rows[j][1]) >= 4)
        m1_bad = [j for j in m1_ins
                  if j >= m1_J0 and window_scalars(m1_wit, m1_rows, j)[1] <= -2]
        gate.require("MS1:starved-filler-rejected", bool(m1_bad),
                     f"insertion windows past J0 with hat_delta <= -2: blocks {m1_bad}")

        # MS2: unbounded runs are load-bearing -- R_i capped at V the straddling
        # gaps never reach the true thresholds (S:straddle-gap fails).
        m2_wit, _, _ = sparse_subcritical_witness(STAGES, [V_CAP] * STAGES)
        m2_depths = run_depths(parity_word(m2_wit))
        m2_pd = pd_times(m2_depths)
        m2_bd = [k for k in m2_pd if m2_depths[k] <= V_CAP]
        m2_max_gap = max(b - a for a, b in zip(m2_bd, m2_bd[1:]))
        gate.require(
            "MS2:bounded-runs-rejected",
            m2_max_gap < Fraction(3, 2) * (R_SEQ[0] - V_CAP),
            f"max depth<={V_CAP} pd gap with runs capped at {V_CAP}: {m2_max_gap} "
            f"< first true threshold {float(Fraction(3, 2) * (R_SEQ[0] - V_CAP)):.1f}",
        )

        # MS3: the +1 deposit is load-bearing -- deleted from the carry
        # recursion, MASTER fails on the actual realizer (S:master fails).
        c_mut = 0
        for d, g in wit:
            c_mut = 3**d * c_mut          # deposit 2^N(3^d - 2^d) deleted
        gate.require("MS3:plus-deletion-rejected",
                     (1 << Nw) * x_end != 3**Dw * seed + c_mut,
                     "MASTER fails against the deposit-free carry")

        report.update({
            "status": "PASS",
            "checks": gate.checks,
            "counts": {
                "exit_determining_checks": len(gate.checks),
                "mutation_controls_rejected": 3,
            },
            "witness": {
                "blocks": len(wit),
                "word_length": Nw,
                "max_depth": max(depths),
                "insertion_runs": R_SEQ,
                "floor_rho_final": floors[-1],
                "J0": J0,
                "insertion_hat_delta_margins": margins,
                "max_Delta_overall": max(-d for d, _ in scal),
                "bounded_depth_pd_times": len(bd_pd),
                "straddling_bd_pd_gaps": straddle,
                "gap_thresholds": [float(Fraction(3, 2) * (R - V_CAP)) for R in R_SEQ[:-1]],
                "seed_bits": seed.bit_length(),
                "final_phi_log2_approx": phi_log2,
            },
        })
        output.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n")
        print(
            f"SPARSE SUBCRITICAL DRIVER PASS: {len(gate.checks)} exit-determining checks, "
            f"3/3 mutations rejected\n"
            f"  witness: {len(wit)} blocks, word length {Nw}, max depth {max(depths)}, "
            f"insertion hat_delta margins {margins}\n"
            f"  straddling depth<={V_CAP} pd gaps {straddle} vs thresholds "
            f"{[float(Fraction(3, 2) * (R - V_CAP)) for R in R_SEQ[:-1]]}"
        )
        print(f"REPORT {output}")
        return 0

    except GateFailure as exc:
        report.update({"status": "FAIL", "failed": {"name": exc.name, "detail": exc.detail},
                       "checks": gate.checks})
        output.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n")
        print(f"SPARSE SUBCRITICAL DRIVER FAIL at {exc.name}: {exc.detail}")
        return 1


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name(
        "sparse_subcritical_report.json")
    sys.exit(run(out))
