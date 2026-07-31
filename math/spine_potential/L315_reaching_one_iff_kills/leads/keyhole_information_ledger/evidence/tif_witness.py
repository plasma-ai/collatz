#!/usr/bin/env python3
"""Exact evidence for the cylinder-inhabitation clause (ledger section 4).

Construction W(pi): after the prescribed parity prefix pi (length A), append
blocks B_j = 1^{L_j} 0^{z_j} for j = 1, 2, ..., with run schedule
L_j = j + 2 and separator z_j in {1, 2} chosen by the diagonal rule against
the target integer n_j = j - 1: if word(n_j) still agrees with the built
word through position p_j (the letter after block j's mandatory zero), pick
z_j so the letters differ at p_j; otherwise z_j = 1.

Checked here, exactly and deterministically (stdlib only):

  wellformed   the built words have exactly the specified block layout;
  cylinder     W(pi)|A = pi, and the cylinder residues R (hence the
               canonical numerators Xhat) at every certified rung <= A
               equal the integer seed's;
  diagonal     for every handled n: a recorded kill position where W(pi)
               and word(n) differ (with full agreement before it when the
               diagonal fired) -- certifying nu(W(pi)) != n;
  pd_h1        exact pd decisions on the eligible range (built suffix
               maxima plus a proved future bound): run starts are pd, no
               tail zero is pd, every pd time in run j satisfies
               5*depth >= 3j + 9 - 2 z_j, and for V in {3,5,8} no pd time
               past block floor((5V-5)/3) has depth <= V -- the H1 shape;
  divstar      P_N (1 + S_N) strictly increases at block ends (exact
               rationals) and 3^{O_N} >= 2^{N + floor(N/5)} at the end;
  support      ones(R_N) at the final position (finite evidence only --
               the nonterminating claim rests on the diagonal, not this);
  exhaustive_8 all 256 cylinders at A = 8: cylinder, diagonal, pd checks;
  sampled_19   64 deterministic cylinders at A = 19: the same.

Exit 0 iff every named check passes.  ``--only`` runs one check (used by
the mutation audit).  Artifacts land beside this file by default; pass
``--output-dir`` to keep a verifier's rerun separate.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any, Callable

CERTIFIED_RUNGS = ((8, 5), (19, 12), (65, 41), (84, 53))

CHECK_RESULTS: list[dict[str, Any]] = []


class CheckFailure(AssertionError):
    pass


def require(name: str, condition: bool, payload: Any = None) -> None:
    status = "PASS" if condition else "FAIL"
    print(f"{name}: {status}")
    CHECK_RESULTS.append({"check": name, "status": status})
    if not condition:
        raise CheckFailure(f"{name}: FAIL  payload={payload!r}")


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def word_of(n: int, length: int) -> list[int]:
    w, x = [], n
    for _ in range(length):
        w.append(x % 2)
        x = T(x)
    return w


def run_length(j: int) -> int:
    return j + 2


def cylinder_residue(prefix: list[int]) -> int:
    """R_A = -C_A * 3^{-O_A} mod 2^A -- the unique residue realizing pi."""
    carry, ones = 0, 0
    for n, bit in enumerate(prefix):
        carry = (3 ** bit) * carry + bit * (1 << n)
        ones += bit
    modulus = 1 << len(prefix)
    return (-carry * pow(3 ** ones, -1, modulus)) % modulus


def build_witness(prefix: list[int], blocks: int,
                  first_target_agrees: bool = False) -> dict[str, Any]:
    """Build W(prefix) through `blocks` diagonal stages plus one closing run.

    Returns the word, the separator choices, the diagonal certificates
    (target n, kill position, whether the diagonal fired), and the block
    start positions.  With ``first_target_agrees`` the stage-1 target is
    the unique integer in [0, 2^{p_1}) realizing the built prefix (so the
    diagonal branch demonstrably fires); later stages resume n_j = j - 2,
    so every nonnegative integer is still covered by some stage.
    """
    w = list(prefix)
    run_starts: list[int] = []
    separators: list[int] = []
    certificates: list[dict[str, int | bool]] = []
    for j in range(1, blocks + 1):
        run_starts.append(len(w))
        w.extend([1] * run_length(j))
        w.append(0)  # the mandatory zero
        p = len(w)  # the free position this stage controls
        if first_target_agrees:
            n = cylinder_residue(w[:p]) if j == 1 else j - 2
        else:
            n = j - 1
        wn = word_of(n, p + 1)
        if wn[:p] == w[:p]:
            target = 1 - wn[p]
            z = 1 if target == 1 else 2
            kill_pos, fired = p, True
        else:
            z = 1
            kill_pos = next(i for i in range(p) if wn[i] != w[i])
            fired = False
        if z == 2:
            w.append(0)
        separators.append(z)
        certificates.append({"n": n, "kill_pos": kill_pos, "fired": fired})
    # closing run so every stage's free position is written
    run_starts.append(len(w))
    w.extend([1] * run_length(blocks + 1))
    w.append(0)
    return {
        "prefix_len": len(prefix),
        "word": w,
        "run_starts": run_starts,
        "separators": separators,
        "certificates": certificates,
        "blocks": blocks,
    }


def depths(word: list[int]) -> list[int]:
    """v_k = number of consecutive ones starting at k (within the build)."""
    v = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] == 1 else 0
        v[k] = run
    return v


def pd_flags(built: dict[str, Any]) -> tuple[list[bool], int]:
    """Exact pd decisions for the eligible range [0, eligible_end).

    pd(k) iff A_k >= A_l for every l > k, with A_l = 3 v_l - 2 l.  Beyond
    the built word, every score is <= UB = 3*L_{J+2} - 2*len(word): a future
    run j >= J+2 starts at position >= len(word), scores at consecutive
    future run starts drop by at least 2(L+1) - 3 > 0, and non-start
    positions score below their run's start.  Positions in the closing run
    need the unbuilt future, so eligibility stops at the closing run's
    start.  The decision is exact on the eligible range: we assert no
    eligible position falls in the undecidable gap.
    """
    w = built["word"]
    v = depths(w)
    scores = [3 * v[k] - 2 * k for k in range(len(w))]
    ub_future = 3 * run_length(built["blocks"] + 2) - 2 * len(w)
    eligible_end = built["run_starts"][-1]  # start of the closing run
    flags: list[bool] = [False] * eligible_end
    built_suffix = None  # max built score strictly after k
    undecided = 0
    for k in range(len(w) - 1, -1, -1):
        if k < eligible_end:
            if built_suffix is not None and scores[k] < built_suffix:
                pass  # definitively not pd
            elif scores[k] >= max(built_suffix or ub_future, ub_future):
                flags[k] = True  # definitively pd
            else:
                undecided += 1  # built_suffix <= A_k < ub_future
        built_suffix = scores[k] if built_suffix is None else max(
            built_suffix, scores[k])
    if undecided:
        raise CheckFailure(f"pd decision undecidable at {undecided} positions")
    return flags, eligible_end


def block_of(built: dict[str, Any], k: int) -> int:
    """1-based block index whose run contains or precedes position k
    (0 for the prefix region)."""
    starts = built["run_starts"]
    lo, hi = 0, len(starts)
    while lo < hi:
        mid = (lo + hi) // 2
        if starts[mid] <= k:
            lo = mid + 1
        else:
            hi = mid
    return lo


FEATURED = (
    ("seed1_A19", 1, 19, 80, False),
    ("seed1_A84", 1, 84, 60, False),
    ("seed27_A19", 27, 19, 60, False),
    ("zeros_A8", 0, 8, 40, False),
    ("fired_A8", 1, 8, 40, True),
)


def featured_builds() -> dict[str, dict[str, Any]]:
    builds = {}
    for name, seed, A, blocks, fta in FEATURED:
        prefix = word_of(seed, A)
        builds[name] = {
            "seed": seed, "A": A,
            "build": build_witness(prefix, blocks, first_target_agrees=fta),
        }
    return builds


def check_wellformed(data: dict[str, Any]) -> None:
    rows = []
    ok = True
    for name, item in featured_builds().items():
        built, A = item["build"], item["A"]
        w = built["word"]
        pos = A
        for j in range(1, built["blocks"] + 1):
            L = run_length(j)
            block_ok = (
                built["run_starts"][j - 1] == pos
                and all(w[pos + i] == 1 for i in range(L))
                and w[pos + L] == 0
                and built["separators"][j - 1] in (1, 2)
                and (built["separators"][j - 1] == 1
                     or w[pos + L + 1] == 0)
            )
            ok &= block_ok
            pos += L + built["separators"][j - 1]
        rows.append({"name": name, "length": len(w),
                     "separators_two": built["separators"].count(2)})
    require("CHK-TIF-CONSTRUCTION-WELLFORMED", ok, rows)
    data["wellformed"] = rows


def check_cylinder(data: dict[str, Any]) -> None:
    rows = []
    ok = True
    for name, item in featured_builds().items():
        built, A, seed = item["build"], item["A"], item["seed"]
        w = built["word"]
        prefix_match = w[:A] == word_of(seed, A)
        rungs = []
        for (Aj, Kj) in CERTIFIED_RUNGS:
            if Aj > A:
                continue
            m = 1 << Aj
            D = abs(2 ** Aj - 3 ** Kj)
            R = cylinder_residue(w[:Aj])
            same = R == seed % m
            xhat = (D * R) % m
            rungs.append({"rung": [Aj, Kj], "R": R, "Xhat": xhat,
                          "equals_seed_residue": same})
            ok &= same
        ok &= prefix_match
        rows.append({"name": name, "prefix_match": prefix_match,
                     "rungs": rungs})
    require("CHK-TIF-PREFIX-CYLINDER", ok, rows)
    data["cylinder"] = rows


def certificates_ok(built: dict[str, Any]) -> bool:
    w = built["word"]
    for cert in built["certificates"]:
        n, kill, fired = cert["n"], cert["kill_pos"], cert["fired"]
        wn = word_of(n, kill + 1)
        if wn[kill] == w[kill]:
            return False
        if fired and wn[:kill] != w[:kill]:
            return False
    return True


def check_diagonal(data: dict[str, Any]) -> None:
    rows = []
    ok = True
    for name, item in featured_builds().items():
        built = item["build"]
        good = certificates_ok(built)
        ok &= good
        fired = sum(1 for c in built["certificates"] if c["fired"])
        if name == "fired_A8":
            ok &= fired >= 1  # the forced-agreement stage must fire
        rows.append({
            "name": name,
            "integers_excluded_through": built["blocks"] - 1,
            "diagonal_fired": fired,
            "natural_disagreement": built["blocks"] - fired,
            "first_five": built["certificates"][:5],
        })
    require("CHK-TIF-DIAGONAL-CERTIFICATES", ok, rows)
    data["diagonal"] = rows


def pd_h1_report(built: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
    w = built["word"]
    v = depths(w)
    flags, eligible_end = pd_flags(built)
    starts = built["run_starts"]
    seps = built["separators"]
    ok = True
    # (a) run starts are pd
    for j in range(1, built["blocks"] + 1):
        s = starts[j - 1]
        if s < eligible_end:
            ok &= flags[s]
    # (b) no tail zero position is pd; (c) the necessity inequality
    min_depth_by_block: dict[int, int] = {}
    for k in range(built["prefix_len"], eligible_end):
        if not flags[k]:
            continue
        j = block_of(built, k)
        if w[k] == 0:
            ok = False
        if j >= 2 and w[k] == 1:
            d = v[k]
            z = seps[j - 1] if j - 1 < len(seps) else 1
            if 5 * d < 3 * j + 9 - 2 * z:
                ok = False
            min_depth_by_block[j] = min(min_depth_by_block.get(j, d), d)
    # (d) the H1 shape at V in {3, 5, 8}
    h1_rows = []
    for V in (3, 5, 8):
        jv = (5 * V - 5) // 3
        cutoff = starts[jv] if jv < len(starts) else eligible_end
        shallow = [
            k for k in range(cutoff, eligible_end)
            if flags[k] and v[k] <= V and block_of(built, k) > jv
        ]
        h1_rows.append({"V": V, "past_block": jv,
                        "shallow_pd_times": len(shallow)})
        ok &= not shallow
    tail = {j: d for j, d in sorted(min_depth_by_block.items())[-6:]}
    return ok, {"h1": h1_rows, "min_pd_depth_last_blocks": tail,
                "pd_count": sum(flags)}


def check_pd_h1(data: dict[str, Any]) -> None:
    rows = []
    ok = True
    for name, item in featured_builds().items():
        good, report = pd_h1_report(item["build"])
        ok &= good
        report["name"] = name
        rows.append(report)
    require("CHK-TIF-PD-H1", ok, rows)
    data["pd_h1"] = rows


def check_divstar(data: dict[str, Any]) -> None:
    rows = []
    ok = True
    for name, item in featured_builds().items():
        built = item["build"]
        w = built["word"]
        block_ends = [built["run_starts"][j] for j in
                      range(1, len(built["run_starts"]))]
        values = []
        P = Fraction(1)
        S = Fraction(0)
        ones = 0
        ends = set(block_ends)
        for N, bit in enumerate(w):
            if N in ends:
                values.append(P * (1 + S))
            if bit:
                ones += 1
                S += Fraction(1 << N, 3 ** ones)
            P = P * (3 if bit else 1) / 2 if bit else P / 2
        increasing = all(b > a for a, b in zip(values, values[1:]))
        Nf = len(w)
        margin = 3 ** ones >= 1 << (Nf + Nf // 5)
        ok &= increasing and margin
        rows.append({
            "name": name, "block_end_values": len(values),
            "strictly_increasing": increasing,
            "final_log2_approx": (3 ** ones).bit_length() - Nf,
            "margin_3O_ge_2_N_plus_N5": margin,
        })
    require("CHK-TIF-DIVSTAR", ok, rows)
    data["divstar"] = rows


def check_support(data: dict[str, Any]) -> None:
    rows = []
    ok = True
    for name, item in featured_builds().items():
        w = item["build"]["word"]
        N = len(w)
        R = cylinder_residue(w)
        ones = bin(R).count("1")
        ok &= ones >= N // 8
        rows.append({"name": name, "N": N, "ones_R_N": ones,
                     "note": "finite evidence only; the nonterminating "
                             "claim rests on the diagonal certificates"})
    require("CHK-TIF-SUPPORT-EVIDENCE", ok, rows)
    data["support"] = rows


def sweep(prefixes: list[tuple[int, list[int]]], blocks: int) -> tuple[
        bool, dict[str, Any]]:
    ok = True
    fired_total = 0
    for expected_residue, prefix in prefixes:
        built = build_witness(prefix, blocks)
        w = built["word"]
        A = len(prefix)
        ok &= w[:A] == prefix
        ok &= cylinder_residue(w[:A]) == expected_residue
        ok &= certificates_ok(built)
        good, _ = pd_h1_report(built)
        ok &= good
        fired_total += sum(1 for c in built["certificates"] if c["fired"])
    return ok, {"cylinders": len(prefixes), "blocks": blocks,
                "integers_excluded_each": blocks,
                "diagonal_fired_total": fired_total}


def check_oneinf_general_a(data: dict[str, Any]) -> None:
    """Section 4's general-A mixing pair: for every prefix, the 1^inf
    extension has nu = -(2^A + C_A)/3^{O_A} < 0 (the extension's state at A
    is the odd-branch fixed point -1), so its tape never terminates, while
    the integer R_A realizes the same prefix."""
    rows = []
    ok = True
    for seed in (1, 27, 703):
        for A in (8, 19, 65, 84):
            prefix = word_of(seed, A)
            carry, ones = 0, 0
            for n, bit in enumerate(prefix):
                carry = (3 ** bit) * carry + bit * (1 << n)
                ones += bit
            nu = Fraction(-((1 << A) + carry), 3 ** ones)
            identity = Fraction(-(1 << A)) == 3 ** ones * nu + carry
            negative = nu < 0
            ok &= identity and negative
            rows.append({"seed": seed, "A": A, "negative": negative,
                         "identity": identity})
    require("CHK-TIF-ONEINF-GENERAL-A", ok and len(rows) == 12, rows)
    data["oneinf_general_a"] = rows


def check_exhaustive_8(data: dict[str, Any]) -> None:
    prefixes = [(n, word_of(n, 8)) for n in range(256)]
    ok, row = sweep(prefixes, 20)
    require("CHK-TIF-EXHAUSTIVE-8", ok and row["cylinders"] == 256, row)
    data["exhaustive_8"] = row


def check_sampled_19(data: dict[str, Any]) -> None:
    m = 1 << 19
    seeds = sorted({(2654435761 * i + 1) % m for i in range(64)})
    prefixes = [(n, word_of(n, 19)) for n in seeds]
    ok, row = sweep(prefixes, 20)
    require("CHK-TIF-SAMPLED-19", ok and row["cylinders"] == 64, row)
    data["sampled_19"] = row


CHECKS: list[tuple[str, Callable[[dict[str, Any]], None]]] = [
    ("wellformed", check_wellformed),
    ("cylinder", check_cylinder),
    ("diagonal", check_diagonal),
    ("pd_h1", check_pd_h1),
    ("divstar", check_divstar),
    ("support", check_support),
    ("oneinf", check_oneinf_general_a),
    ("exhaustive_8", check_exhaustive_8),
    ("sampled_19", check_sampled_19),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output"),
        help="artifact destination (default: output/ beside this script)",
    )
    parser.add_argument(
        "--only",
        choices=[name for name, _ in CHECKS],
        help="run one named check (used by the mutation audit)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    data: dict[str, Any] = {
        "arithmetic": "exact Python integers and fractions; no floats",
        "construction": "blocks 1^{j+2} 0^{z_j}, z_j in {1,2} by the "
                        "diagonal rule against n_j = j-1",
        "scope": {
            "exhaustive": [[8, 5]],
            "sampled": [[19, 12]],
            "featured_deep": [[65, 41], [84, 53]],
        },
    }
    try:
        for short_name, function in CHECKS:
            if args.only and short_name != args.only:
                continue
            function(data)
    except CheckFailure as exc:
        print(exc)
        return 1
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "tif_witness.json").write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n"
    )
    print(f"WROTE {args.output_dir}")
    executed = len(CHECK_RESULTS)
    print(f"ALL {executed} EXECUTED CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
