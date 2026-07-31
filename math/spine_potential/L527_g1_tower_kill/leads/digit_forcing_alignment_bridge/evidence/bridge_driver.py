#!/usr/bin/env python3
"""Exact checks for the 1.20 digit-forcing/alignment dictionary.

All arithmetic is Python integer arithmetic.  The output destination is an
optional positional argument and defaults beside this driver.
"""

from __future__ import annotations

import hashlib
import json
import random
import sys
from pathlib import Path


def orbit_word(seed: int, length: int) -> list[int]:
    x = seed
    out: list[int] = []
    for _ in range(length):
        b = x & 1
        out.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return out


def runs_with_exit(w: list[int]) -> list[tuple[int, int]]:
    """Return maximal 1-runs (start, positive depth) having a visible exit."""
    out: list[tuple[int, int]] = []
    n = len(w)
    t = 0
    while t < n:
        if w[t] == 1 and (t == 0 or w[t - 1] == 0):
            e = t
            while e < n and w[e] == 1:
                e += 1
            if e < n:
                out.append((t, e - t))
            t = e
        else:
            t += 1
    return out


def states_at(w: list[int], marks: set[int]) -> dict[int, tuple[int, int, int, int]]:
    """At each mark return (O_n, C_n, R_n, y_n), exactly.

    C_{n+1}=3^{w_n} C_n+w_n 2^n,
    R_n=(-C_n 3^{-O_n}) mod 2^n, and
    y_n=(3^{O_n}R_n+C_n)/2^n.
    """
    assert all(0 <= m <= len(w) for m in marks)
    O = 0
    C = 0
    p3 = 1
    out: dict[int, tuple[int, int, int, int]] = {}
    for n in range(len(w) + 1):
        if n in marks:
            if n == 0:
                R = 0
                y = 0
            else:
                mod = 1 << n
                R = (-C * pow(3, -O, mod)) % mod
                numerator = p3 * R + C
                assert numerator % mod == 0
                y = numerator // mod
            out[n] = (O, C, R, y)
        if n == len(w):
            break
        if w[n]:
            C = 3 * C + (1 << n)
            O += 1
            p3 *= 3
    assert set(out) == marks
    return out


def lift_data(
    st: dict[int, tuple[int, int, int, int]], t: int, D: int
) -> dict[str, int | bool | None]:
    O, C, Rt, yt = st[t]
    _, _, RN, _ = st[t + D]
    assert RN >= Rt and (RN - Rt) % (1 << t) == 0
    F = (RN - Rt) >> t
    modD = 1 << D
    predF = (-(yt + 1) * pow(3, -O, modD)) % modD
    modN = 1 << (t + D)
    predR = (-(C + (1 << t)) * pow(3, -O, modN)) % modN
    return {
        "F": F,
        "predF": predF,
        "predR": predR,
        "R_t": Rt,
        "R_N": RN,
        "y_t": yt,
        "O_t": O,
        "formula_ok": F == predF and RN == predR,
        "zero_iff_depth": (F == 0) == ((yt + 1) % modD == 0),
        "v2_F": None if F == 0 else (F & -F).bit_length() - 1,
        "top_F": F.bit_length() - 1,
        "popcount_F": F.bit_count(),
    }


def build_window(L: int, kappa: int) -> tuple[list[int], int, int, int]:
    assert kappa >= 8 and 3 * L > kappa
    depths: list[int] = []
    u = 3 * L
    while u > kappa:
        D = (u - 3) // 5
        assert D >= 1
        depths.append(D)
        u = u - 2 * D - 2
    pattern = [0]
    for D in reversed(depths):
        pattern.extend([1] * D)
        pattern.append(0)
    q = sum(depths)
    r = len(depths)
    assert 3 * L - 2 * q == u + 2 * r
    return pattern, q, r, u


def build_tower(blocks: int) -> tuple[list[int], list[dict[str, int]]]:
    w: list[int] = []
    recs: list[dict[str, int]] = []
    for i in range(1, blocks + 1):
        L = 2 ** (i + 4)
        kappa = 25 * (i + 1)
        n = len(w)
        window, q, r, u = build_window(L, kappa)
        w.extend(window)
        t = len(w)
        w.extend([1] * L)
        recs.append(
            {"i": i, "n": n, "t": t, "L": L, "N": t + L,
             "q": q, "r": r, "u": u}
        )
    return w, recs


def build_rent_schedule(blocks: int) -> tuple[list[int], list[dict[str, int]]]:
    """Literal alternating-run reading of the route's displayed w_R data."""
    w: list[int] = []
    recs: list[dict[str, int]] = []
    d = 8
    for i in range(1, blocks + 1):
        t = len(w)
        w.extend([1] * d)
        N = len(w)
        g = (3 * d + 9) // 10
        recs.append({"i": i, "t": t, "D": d, "N": N, "g": g})
        w.extend([0] * g)
        d = (6 * d + 4) // 5
    return w, recs


def main(outpath: Path) -> int:
    checks: list[dict[str, object]] = []
    failures: list[str] = []

    def check(name: str, ok: bool, detail: object = None) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            failures.append(name)

    # 1. Abstract words: both coordinates agree on every visible maximal run.
    rng = random.Random(120_2026)
    abstract_words: list[list[int]] = []
    for _ in range(24):
        w = [rng.randrange(2) for _ in range(512)]
        # Deterministically inject several exact runs, without trusting them
        # as the only test cases.
        for t, D in ((17, 3), (91, 7), (233, 19), (401, 31)):
            w[t - 1] = 0
            w[t:t + D] = [1] * D
            w[t + D] = 0
        abstract_words.append(w)
    abstract_runs = 0
    abstract_bad = 0
    for w in abstract_words:
        runs = runs_with_exit(w)
        marks = {m for t, D in runs for m in (t, t + D)}
        st = states_at(w, marks)
        for t, D in runs:
            dat = lift_data(st, t, D)
            abstract_runs += 1
            abstract_bad += int(not (dat["formula_ok"] and dat["zero_iff_depth"]))
    check("abstract_words:two_coordinate_dictionary", abstract_bad == 0,
          {"words": len(abstract_words), "runs": abstract_runs, "bad": abstract_bad})

    exhaustive_runs = 0
    exhaustive_bad = 0
    for length in range(2, 11):
        for mask in range(1 << length):
            w = [(mask >> j) & 1 for j in range(length)]
            runs = runs_with_exit(w)
            if not runs:
                continue
            marks = {m for t, D in runs for m in (t, t + D)}
            st = states_at(w, marks)
            for t, D in runs:
                dat = lift_data(st, t, D)
                exhaustive_runs += 1
                exhaustive_bad += int(not (dat["formula_ok"] and dat["zero_iff_depth"]))
    check("abstract_words:exhaustive_lengths_2_through_10",
          exhaustive_bad == 0,
          {"words": sum(1 << n for n in range(2, 11)),
           "runs": exhaustive_runs, "bad": exhaustive_bad})

    # Independent small-cylinder implementation: enumerate seeds, run T, and
    # invert the observed word table without using the carry formula.
    brute_bad = 0
    brute_rows = 0
    for length in range(1, 11):
        inverse: dict[tuple[int, ...], int] = {}
        for seed in range(1 << length):
            key = tuple(orbit_word(seed, length))
            if key in inverse:
                brute_bad += 1
            inverse[key] = seed
        if len(inverse) != (1 << length):
            brute_bad += 1
        for key, seed in inverse.items():
            st = states_at(list(key), {length})
            brute_bad += int(st[length][2] != seed)
            brute_rows += 1
    check("cylinders:independent_bruteforce_bijection_through_length_10",
          brute_bad == 0,
          {"word_seed_pairs": brute_rows, "bad": brute_bad})

    # Same advertised triple (t,D,O_t), different strict past/carry: even the
    # zero-versus-nonzero verdict is not a function of that triple alone.
    same_triple_rows = []
    for prefix in ([1, 0], [0, 1]):
        w = list(prefix) + [1, 0]
        local = states_at(w, {2, 3})
        dat = lift_data(local, 2, 1)
        same_triple_rows.append({
            "prefix": "".join(map(str, prefix)), "t": 2, "D": 1,
            "O_t": local[2][0], "C_t": local[2][1], "y_t": local[2][3],
            "F": dat["F"],
        })
    check("exact_gap:t_D_O_do_not_determine_forced_data",
          same_triple_rows[0]["O_t"] == same_triple_rows[1]["O_t"] == 1 and
          same_triple_rows[0]["F"] == 0 and same_triple_rows[1]["F"] == 1,
          same_triple_rows)

    # 2. Generated positive-integer orbits: the quotient of M above t is
    # exactly F mod 2^D, and all windows beyond M's support have F=0.
    orbit_runs = 0
    quotient_bad = 0
    late_runs = 0
    late_nonzero = 0
    for M in range(1, 129):
        w = orbit_word(M, 384)
        runs = runs_with_exit(w)
        marks = {m for t, D in runs for m in (t, t + D)}
        st = states_at(w, marks)
        for t, D in runs:
            dat = lift_data(st, t, D)
            Rt = int(dat["R_t"])
            if (M - Rt) % (1 << t) != 0:
                quotient_bad += 1
            else:
                h = (M - Rt) // (1 << t)
                if h % (1 << D) != int(dat["F"]):
                    quotient_bad += 1
            orbit_runs += 1
            if t >= M.bit_length():
                late_runs += 1
                late_nonzero += int(dat["F"] != 0)
    check("integer_orbits:fixed_seed_lift_quotient", quotient_bad == 0,
          {"seeds": 128, "runs": orbit_runs, "bad": quotient_bad})
    check("integer_orbits:finite_support_amortizes_all_late_tolls",
          late_runs > 0 and late_nonzero == 0,
          {"late_runs": late_runs, "late_nonzero": late_nonzero})

    # 3. Explicit separation witness: M=1, w=(10)^infinity.  The alignment
    # recurs at unbounded positions, but every late forced lift is zero.
    cyc = orbit_word(1, 258)
    cyc_runs = [(t, D) for t, D in runs_with_exit(cyc) if t >= 2]
    cyc_marks = {m for t, D in cyc_runs for m in (t, t + D)}
    cyc_st = states_at(cyc, cyc_marks)
    cyc_zero = sum(lift_data(cyc_st, t, D)["F"] == 0 for t, D in cyc_runs)
    check("separation_witness:M1_recurring_alignment_no_new_digits",
          len(cyc_runs) >= 100 and cyc_zero == len(cyc_runs),
          {"windows": len(cyc_runs), "zero_lifts": cyc_zero,
           "largest_start": cyc_runs[-1][0]})

    # 4. The first nine w* blocks, plus a tenth block so every ninth anchor
    # has a visible exit for the off-schedule mutation.
    wstar, recs_all = build_tower(10)
    recs = recs_all[:9]
    marks: set[int] = set()
    for rec in recs:
        t, D, n, N = rec["t"], rec["L"], rec["n"], rec["N"]
        marks.update((n, t, N, t + 1, N + 1))
    st = states_at(wstar, marks)
    expected_N = [64, 190, 470, 1061, 2282, 4772, 9807, 19945, 40302]
    expected_beta = [63, 189, 464, 1058, 2281, 4771, 9806, 19943, 40300]
    tower_rows: list[dict[str, int | None]] = []
    formula_bad = 0
    carry_mutations_caught = 0
    sign_mutations_caught = 0
    shift_mutations_caught = 0
    block_decomp_bad = 0
    previous_N = 0
    for idx, rec in enumerate(recs):
        t, D, n, N = rec["t"], rec["L"], rec["n"], rec["N"]
        dat = lift_data(st, t, D)
        formula_bad += int(not (dat["formula_ok"] and dat["zero_iff_depth"]))
        O, C, Rt, yt = st[t]
        RN = st[N][2]
        F = int(dat["F"])

        # Flip the low carry bit.  Its odd difference cannot disappear
        # modulo 2^(t+D).
        modN = 1 << N
        bad_carry_R = (-((C ^ 1) + (1 << t)) * pow(3, -O, modN)) % modN
        carry_mutations_caught += int(bad_carry_R != RN)

        # Delete the +1 (therefore +2^t) at the sign-site.
        no_plus_R = (-C * pow(3, -O, modN)) % modN
        sign_mutations_caught += int(no_plus_R != RN)

        # Shift one position into the run but retain length D.  This window
        # contains its even exit, so the all-ones formula must fail.
        Os, Cs, _, _ = st[t + 1]
        mod_shift = 1 << (N + 1)
        shifted_all_ones = (-(Cs + (1 << (t + 1))) *
                            pow(3, -Os, mod_shift)) % mod_shift
        shift_mutations_caught += int(shifted_all_ones != st[N + 1][2])

        # Exact partition of the block's new seed bits into the pre-anchor
        # window A_i and anchor lift F_i.
        Rprev = st[previous_N][2]
        assert n == previous_N
        A = (Rt - Rprev) >> previous_N
        recomposed = Rprev + (A << previous_N) + (F << t)
        block_decomp_bad += int(recomposed != RN)
        tower_rows.append({
            "i": rec["i"], "n": n, "t": t, "D": D, "N": N,
            "beta_N": RN.bit_length() - 1,
            "pre_anchor_lift_nonzero": int(A != 0),
            "anchor_lift_nonzero": int(F != 0),
            "anchor_F_v2": dat["v2_F"], "anchor_F_top": dat["top_F"],
            "anchor_F_popcount": dat["popcount_F"],
        })
        previous_N = N
    check("wstar:dictionary_all_anchors", formula_bad == 0,
          {"anchors": len(recs), "bad": formula_bad})
    check("wstar:beta_table_unchanged",
          [r["N"] for r in tower_rows] == expected_N and
          [r["beta_N"] for r in tower_rows] == expected_beta,
          tower_rows)
    check("wstar:block_lift_decomposition", block_decomp_bad == 0,
          {"blocks": len(recs), "bad": block_decomp_bad})
    check("mutation:one_carry_bit_breaks_congruence",
          carry_mutations_caught == len(recs),
          {"caught": carry_mutations_caught, "attempted": len(recs)})
    check("mutation:delete_plus_one_breaks_forcing",
          sign_mutations_caught == len(recs),
          {"caught": sign_mutations_caught, "attempted": len(recs)})
    check("mutation:shift_off_run_includes_exit_and_breaks_formula",
          shift_mutations_caught == len(recs),
          {"caught": shift_mutations_caught, "attempted": len(recs)})

    # 5. Route-specified rent schedule w_R, under the literal alternating
    # 1^d 0^g interpretation.  This is calibration only, never an asymptotic
    # assertion or proof.
    wr, wr_recs = build_rent_schedule(25)
    wr_marks = {m for r in wr_recs for m in (r["t"], r["N"])}
    wr_st = states_at(wr, wr_marks)
    wr_rows: list[dict[str, int | None]] = []
    wr_bad = 0
    for rec in wr_recs:
        dat = lift_data(wr_st, rec["t"], rec["D"])
        wr_bad += int(not dat["formula_ok"])
        RN = wr_st[rec["N"]][2]
        wr_rows.append({
            "i": rec["i"], "t": rec["t"], "D": rec["D"],
            "g": rec["g"], "N": rec["N"],
            "anchor_lift_nonzero": int(dat["F"] != 0),
            "anchor_F_v2": dat["v2_F"], "anchor_F_top": dat["top_F"],
            "anchor_F_popcount": dat["popcount_F"],
            "beta_N": RN.bit_length() - 1,
        })
    check("wR:dictionary_25_anchors", wr_bad == 0,
          {"anchors": len(wr_recs), "bad": wr_bad})
    check("wR:sampled_anchor_lifts_nonzero",
          all(r["anchor_lift_nonzero"] for r in wr_rows), wr_rows)

    report = {
        "driver": "bridge_driver",
        "arithmetic": "exact Python integers; deterministic seed 1202026",
        "scope": {
            "abstract_words": 24,
            "abstract_word_length": 512,
            "integer_seeds": [1, 128],
            "integer_orbit_length": 384,
            "wstar_blocks_reported": 9,
            "wR_blocks": 25,
        },
        "wstar_word_prefix_sha256": hashlib.sha256(
            bytes(wstar[:recs[-1]["N"]])
        ).hexdigest(),
        "wstar_rows": tower_rows,
        "wR_rows": wr_rows,
        "checks": checks,
        "n_checks": len(checks),
        "failures": failures,
    }
    outpath.parent.mkdir(parents=True, exist_ok=True)
    outpath.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        f"{'PASS' if not failures else 'FAIL'} bridge_driver "
        f"CHECKS={len(checks)} FAILURES={len(failures)} "
        f"abstract_runs={abstract_runs} orbit_runs={orbit_runs}"
    )
    print("w* beta:", " ".join(str(r["beta_N"]) for r in tower_rows))
    print("w_R nonzero anchor lifts:", sum(r["anchor_lift_nonzero"] for r in wr_rows),
          "/", len(wr_rows))
    if failures:
        print("failures:", ", ".join(failures))
    return 0 if not failures else 1


if __name__ == "__main__":
    default = Path(__file__).with_name("bridge_report.json")
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    if len(sys.argv) > 2:
        raise SystemExit("usage: bridge_driver.py [OUTPUT.json]")
    raise SystemExit(main(destination))
