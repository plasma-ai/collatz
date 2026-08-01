#!/usr/bin/env python3
"""Exact finite evidence for the pd-shadow dichotomy on L528's enemy shape.

CONVERGE's own product (138.1).  Checks THEOREM A (the forward pd shadow cap),
THEOREM B (every bounded-run corner word is sub-critical and eventually
N1-vacuous), THEOREM C (bounded pd gaps => bounded depths => immunity), and
THEOREM D (the gap threshold a super-critical window needs), and exhibits the
two strata: the bounded-run stratum (immune) and an explicit sparse witness
(super-critical, hence killed by the transferred instrument) that still carries
cofinally many depth<=3 pd times.

Notation is the corpus's: for a word w, d_k is the length of the run of ones
starting at k (0 at a zero), a_k = 3 d_k - 2k, and k is pd when a_k >= a_j for
every j >= k (`reanchor_realizer_pinch`, Notation).  Block words are L647's:
(d_j, g_j), D_j = sum d_i, N_j = sum (d_i+g_i), carry
c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j}(3^{d_{j+1}} - 2^{d_{j+1}}), and the window
scalars are bridge N1's at (t,L) = (N_j, d_{j+1}).

Usage:  python pd_shadow_driver.py [OUTPUT_JSON]

Stdlib only, exact int/Fraction.  Every asserted check is exit-determining: the
first false predicate writes a FAIL report and returns nonzero.  Five mutation
controls rebuild the object and require a named predicate to fail.
"""

from __future__ import annotations

import json
import platform
import sys
from fractions import Fraction
from pathlib import Path
from typing import Sequence


V_CAP = 3               # the depth bound the L528 shape is tested at
SPARSE_STAGES = 5
RANDOM_TRIALS = 40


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


def forward_orbit_depths(seed: int, length: int) -> tuple[list[int], list[int]]:
    x = seed
    bits, depths = [], []
    for _ in range(length):
        bits.append(x & 1)
        depths.append(((x + 1) & -(x + 1)).bit_length() - 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return bits, depths


def cylinder_min(D: int, N: int, c: int) -> int:
    mod = 1 << N
    r = (-c * pow(pow(3, D, mod), -1, mod)) % mod
    return r or mod


def lcg(state: int):
    def nxt(bound: int) -> int:
        nonlocal state
        state = (1103515245 * state + 12345) % (1 << 31)
        return state % bound
    return nxt


# ------------------------------------------------------------------ the strata
def bounded_run_family(code: Sequence[int]) -> list[tuple[int, int]]:
    """The attack's stratum member: (d_j, g_j) = (2 + eps_j, 1)."""
    return [(2 + int(b), 1) for b in code]


def sparse_witness(stages: int, *, filler_factor: Fraction = Fraction(3, 2),
                   slack: int = 12) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    """Filler stretches of (2,1) closed by one record run per stage.

    Stage i grows the (2,1) filler until 2*3k >= 3*d_i + slack, i.e. until the
    filler's first run start escapes the record run's score shadow
    (a_{t_0} >= a_{t_rec} needs t_rec - t_0 >= (3/2)(d_i - 2)), then appends the
    record block (d_i, 1) with d_i = floor(rho) + 8 + 2i measured AT the record
    position -- so the run outruns the accumulated growth surplus by a margin
    growing with i.  `filler_factor` below 3/2 is mutation M4.
    """
    blocks: list[tuple[int, int]] = [(2, 1)] * 8
    spans: list[tuple[int, int]] = []
    for i in range(stages):
        first, k = len(blocks), 0
        while True:
            D, N, _ = carry_rows(blocks)[-1]
            d_rec = max(2, rho_floor(D, N) + 8 + 2 * i)
            if 3 * k >= filler_factor * d_rec + slack:
                break
            blocks.append((2, 1))
            k += 1
        spans.append((first, k))
        blocks.append((d_rec, 1))
    return blocks, spans


def stage_time_span(blocks, first_block: int, filler_blocks: int) -> tuple[int, int]:
    return (
        carry_rows(blocks[:first_block])[-1][1],
        carry_rows(blocks[: first_block + filler_blocks])[-1][1],
    )


# ------------------------------------------------------------------------ run
def run(output: Path) -> int:
    gate = Gate()
    report: dict[str, object] = {
        "status": "RUNNING",
        "python": platform.python_version(),
        "arithmetic": "Python exact int + fractions.Fraction",
        "scope": "finite identity, cap and stratum checks only; no L528 conclusion",
        "parameters": {"V_cap": V_CAP, "sparse_stages": SPARSE_STAGES,
                       "random_trials": RANDOM_TRIALS},
    }

    try:
        rnd = lcg(20260731)

        # -- THEOREM A: the forward pd shadow cap --------------------------
        # (i) random block words
        for trial in range(RANDOM_TRIALS):
            bl = [(1 + rnd(9), 1 + rnd(4)) for _ in range(1 + rnd(30))]
            depths = run_depths(parity_word(bl))
            gate.require(
                f"A:word:{trial}",
                shadow_violation(depths) is None,
                f"blocks={len(bl)} len={len(depths)} pd={len(pd_times(depths))}",
            )
        # (ii) actual T-orbits of integers
        for n in range(3, 400, 7):
            _, depths = forward_orbit_depths(n, 120)
            gate.require(
                f"A:orbit:{n}", shadow_violation(depths) is None, "cap over 120 steps"
            )

        # -- THEOREM B: bounded-run corner words are sub-critical ----------
        bounded_run_tails: list[dict[str, object]] = []
        for M in (3, 5, 8):
            for trial in range(4):
                bl = [(1 + rnd(M), 1) for _ in range(400)]
                rows = carry_rows(bl)
                tail = [window_scalars(bl, rows, j) for j in range(len(bl) - 40, len(bl))]
                gate.require(
                    f"B:hat-escape:{M}:{trial}",
                    all(hat >= 1 for _, hat in tail),
                    f"min hat_delta on tail = {min(h for _, h in tail)}",
                )
                gate.require(
                    f"B:full-ge-hat:{M}:{trial}",
                    all(delta >= hat for delta, hat in tail),
                    "delta >= hat_delta (Gamma >= 0)",
                )
                gate.require(
                    f"B:n1-vacuous:{M}:{trial}",
                    all(n1_bound_below_half(rows, bl, j) for j in range(len(bl) - 40, len(bl))),
                    "N1(1) bound < 1/2 on the tail",
                )
                bounded_run_tails.append({"max_run": M, "last": list(tail[-1])})

        # -- THEOREM C: the attack's bounded-run stratum member ------------
        code = [rnd(2) for _ in range(600)]
        fam = bounded_run_family(code)
        fam_rows = carry_rows(fam)
        fam_word = parity_word(fam)
        fam_depths = run_depths(fam_word)
        fam_pd = pd_times(fam_depths)
        bd_pd = [k for k in fam_pd if fam_depths[k] <= V_CAP]
        fam_gaps = [b - a for a, b in zip(bd_pd, bd_pd[1:])]
        G = max(fam_gaps)
        gate.require(
            "C:gap-implies-depth-cap",
            max(fam_depths) <= V_CAP + Fraction(2, 3) * G,
            f"max depth={max(fam_depths)} <= V + (2/3)G with V={V_CAP} G={G}",
        )
        gate.require(
            "C:stratum-subcritical",
            all(window_scalars(fam, fam_rows, j)[1] >= 1 for j in range(30, len(fam))),
            "hat_delta >= 1 from block 30 on",
        )
        gate.require(
            "C:stratum-n1-vacuous",
            all(n1_bound_below_half(fam_rows, fam, j) for j in range(30, len(fam))),
            "N1(1) bound < 1/2 from block 30 on",
        )
        # realization data, not a cylinder count: the least member of the
        # 300-block cylinder runs forward under T onto the word.
        pref = fam[:300]
        prows = carry_rows(pref)
        Dp, Np, cp = prows[-1]
        seed = cylinder_min(Dp, Np, cp)
        bits, odepths = forward_orbit_depths(seed, Np)
        gate.require("C:actual-realizer", bits == parity_word(pref), f"seed_bits={seed.bit_length()}")
        gate.require("C:orbit-pd-depth", max(odepths[k] for k in pd_times(odepths)) <= V_CAP,
                     f"max pd depth on the orbit = {max(odepths[k] for k in pd_times(odepths))}")

        # -- THEOREM D + the sparse stratum --------------------------------
        wit, spans = sparse_witness(SPARSE_STAGES)
        wrows = carry_rows(wit)
        wword = parity_word(wit)
        wdepths = run_depths(wword)
        wpd = pd_times(wdepths)
        wbd = [k for k in wpd if wdepths[k] <= V_CAP]
        records = [j for j, (d, _) in enumerate(wit) if d > V_CAP]
        margins = [-window_scalars(wit, wrows, j)[0] for j in records]
        gate.require(
            "D:records-supercritical",
            all(m >= 2 for m in margins) and margins[-1] > margins[0],
            f"-delta at record windows = {margins}",
        )
        gate.require("D:shadow-cap-holds", shadow_violation(wdepths) is None, "THEOREM A on the witness")
        stage_hits = []
        for first, k in spans:
            t0, t1 = stage_time_span(wit, first, k)
            stage_hits.append(any(t0 <= m < t1 for m in wbd))
        gate.require(
            "D:bounded-depth-pd-per-stage",
            all(stage_hits[:-1]),
            f"depth<={V_CAP} pd time per stage: {stage_hits} (last stage horizon-affected)",
        )
        gap_needs = []
        for j in records:
            D, N, _ = wrows[j]
            prior = [k for k in wbd if k <= N]
            need = Fraction(3, 2) * (rho_floor(D, N) + 2 - V_CAP)
            gate.require(
                f"D:gap-threshold:{j}",
                bool(prior) and N - max(prior) >= need,
                f"gap={N - max(prior) if prior else None} need={float(need):.1f}",
            )
            gap_needs.append([N - max(prior), float(need)])
        rhos = [rho_floor(D, N) for D, N, _ in wrows[1:]]
        gate.require("D:witness-NT", rhos[-1] > rhos[len(rhos) // 2] > rhos[3],
                     f"rho trend {rhos[3]} -> {rhos[len(rhos)//2]} -> {rhos[-1]}")
        ledger_tail = sum(Fraction(1, 2 ** max(0, r)) for r in rhos[len(rhos) // 2:])
        gate.require("D:witness-ledger", ledger_tail < Fraction(1, 100),
                     f"tail sum of 2^-rho = {float(ledger_tail):.3e}")
        h2 = sum(1 for j in range(len(wit) - 1) if 3 * wit[j + 1][0] <= 2 * wit[j][1] + 5 * V_CAP)
        gate.require("D:witness-h2-cofinal", h2 >= len(wit) - len(records) - 2,
                     f"H2_{V_CAP} at {h2}/{len(wit)-1} indices (fails only at record blocks)")

        # -- THEOREM E: the dense stratum in the z = x+1 coordinate ---------
        # An odd step is z -> (3/2)z and an even step z -> (z+1)/2 (THEOREM N2's
        # coordinate), so a (d,1) block is exactly z -> ((3/2)^d z + 1)/2, and
        # the family's admissibility is v2(z) in {2,3} at every anchor.
        z = seed + 1
        z_rows = []
        for j, (d, _) in enumerate(pref[:120]):
            gate.require(
                f"E:valuation:{j}",
                ((z & -z).bit_length() - 1) == d and 2 <= d <= 3,
                f"v2(z)={((z & -z).bit_length() - 1)} d={d}",
            )
            z_next = (Fraction(3, 2) ** d * z + 1) / 2
            gate.require(
                f"E:z-recursion:{j}",
                z_next.denominator == 1,
                f"z_{{j+1}} not integral: {z_next}",
            )
            z_rows.append(int(z_next))
            z = int(z_next)
        # cross-check against the forward orbit: z_j = x_{N_j} + 1
        x = seed
        anchors = []
        for d, g in pref[:120]:
            for _ in range(d):
                x = (3 * x + 1) // 2
            for _ in range(g):
                x //= 2
            anchors.append(x + 1)
        gate.require("E:z-matches-orbit", z_rows == anchors, f"anchors compared={len(anchors)}")

        # -- mutation controls ---------------------------------------------
        # M0: the +1 sign-site in the z recursion is load-bearing -- deleting
        # the deposit must break integrality or the orbit match.
        z = seed + 1
        z_mut = []
        for d, _ in pref[:120]:
            z = (Fraction(3, 2) ** d * z) / 2
            z_mut.append(z)
        gate.require(
            "M0:plus-deletion-rejected",
            any(zz.denominator != 1 for zz in z_mut)
            or [int(zz) for zz in z_mut] != anchors,
            "deposit-free z recursion still matched the orbit",
        )

        # M1: the cap's slope 2/3 is load-bearing -- 1/2 must break.
        m1 = shadow_violation(wdepths, slope_num=1, slope_den=2)
        gate.require("M1:slope-half-rejected", m1 is not None, f"first violation at (k,m)={m1}")

        # M2: the pd restriction is load-bearing -- starting from non-pd times
        # the same cap must break.
        non_pd = [k for k in range(len(wdepths)) if k not in set(wpd)]
        m2 = shadow_violation(wdepths, starts=non_pd)
        gate.require("M2:non-pd-start-rejected", m2 is not None, f"first violation at (k,m)={m2}")

        # M3: THEOREM B's bounded-run hypothesis is load-bearing -- rebuilt with
        # the witness's record runs, sub-criticality must fail.
        m3_bad = [j for j in records if window_scalars(wit, wrows, j)[1] >= 1]
        gate.require("M3:unbounded-run-rejected", not m3_bad,
                     f"record windows with hat_delta >= 1: {m3_bad}")

        # M4: the (3/2) shadow threshold is load-bearing -- rebuild the witness
        # with a shortened filler and the per-stage bounded-depth pd time dies.
        short, short_spans = sparse_witness(SPARSE_STAGES, filler_factor=Fraction(1, 2), slack=0)
        sdepths = run_depths(parity_word(short))
        spd = set(pd_times(sdepths))
        sbd = [k for k in spd if sdepths[k] <= V_CAP]
        short_hits = []
        for first, k in short_spans:
            t0, t1 = stage_time_span(short, first, k)
            short_hits.append(any(t0 <= m < t1 for m in sbd))
        gate.require("M4:short-filler-rejected", not all(short_hits[:-1]),
                     f"per-stage depth<={V_CAP} pd hits with filler_factor=1/2: {short_hits}")

        report.update({
            "status": "PASS",
            "checks": gate.checks,
            "counts": {
                "exit_determining_checks": len(gate.checks),
                "mutation_controls_rejected": 5,
            },
            "bounded_run_stratum": {
                "family_blocks": len(fam),
                "max_depth": max(fam_depths),
                "bounded_depth_pd_times": len(bd_pd),
                "max_bounded_depth_pd_gap": G,
                "final_delta_hat_delta": list(window_scalars(fam, fam_rows, len(fam) - 1)),
                "realizer_prefix_blocks": 300,
                "realizer_seed_bits": seed.bit_length(),
                "random_bounded_run_tails": bounded_run_tails,
            },
            "sparse_stratum": {
                "witness_blocks": len(wit),
                "word_length": len(wword),
                "max_depth": max(wdepths),
                "record_windows": len(records),
                "supercritical_margins": margins,
                "bounded_depth_pd_times": len(wbd),
                "gap_vs_threshold": gap_needs,
                "rho_trend": [rhos[3], rhos[len(rhos) // 2], rhos[-1]],
            },
            "mutations": {
                "plus_deletion": "deposit-free z recursion leaves the orbit",
                "slope_half": "shadow cap with slope 1/2 violated",
                "non_pd_start": "cap from non-pd start times violated",
                "unbounded_runs": "hat_delta >= 1 fails at every record window",
                "short_filler": "a stage loses its depth<=V pd time",
            },
        })
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(
            f"PD SHADOW DRIVER PASS: {len(gate.checks)} exit-determining checks, "
            "5/5 mutations rejected"
        )
        print(
            "  bounded-run stratum: max depth "
            f"{max(fam_depths)}, max bounded-depth pd gap {G}, final (delta,hat) "
            f"{list(window_scalars(fam, fam_rows, len(fam)-1))}"
        )
        print(
            f"  sparse witness: {len(wit)} blocks, max depth {max(wdepths)}, "
            f"-delta margins {margins}"
        )
        print(f"REPORT {output}")
        return 0
    except GateFailure as exc:
        report.update({
            "status": "FAIL",
            "failed_check": exc.name,
            "failure_detail": exc.detail,
            "checks_before_failure": gate.checks,
        })
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(f"PD SHADOW DRIVER FAIL: {exc.name}: {exc.detail}", file=sys.stderr)
        return 1


def main(argv: Sequence[str]) -> int:
    default = Path(__file__).with_name("pd_shadow_report.json")
    if len(argv) > 2:
        print(f"usage: {argv[0]} [OUTPUT_JSON]", file=sys.stderr)
        return 2
    return run(Path(argv[1]) if len(argv) >= 2 else default)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
