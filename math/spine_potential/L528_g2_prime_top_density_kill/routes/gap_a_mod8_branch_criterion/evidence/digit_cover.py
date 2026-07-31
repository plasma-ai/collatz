#!/usr/bin/env python3
"""Exact finite evidence for the COVER seed-window partition.

The proof is combinatorial and lives in COVER_PROOF.md.  This driver freshly
recomputes shortcut-map cylinder minima over every corner reset word at a
stated depth and checks the N1 digit split.  Integers only; stdlib only.

Usage:
    python3 digit_cover.py [--reset-depth 10] [--output PATH]

The output defaults beside this script, so a verifier can redirect it without
touching the preserved artifact.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent


def parity_of_blocks(blocks: list[int]) -> list[int]:
    out: list[int] = []
    for d in blocks:
        assert d in (1, 2)
        out.extend([1] * d)
        out.append(0)
    return out


def blocks_from_resets(resets: list[int]) -> list[int]:
    """C-code with both endpoint depth-2 anchors included."""
    out = [2]
    for r in resets:
        assert r in (0, 1)
        out.extend([1] * r)
        out.append(2)
    return out


def carry_data(parity: list[int]) -> tuple[int, int, int]:
    """Return (D,c,N) in 2^N x_N = 3^D n + c."""
    D = c = 0
    for k, w in enumerate(parity):
        if w:
            c = 3 * c + (1 << k)
            D += 1
    return D, c, len(parity)


def cylinder_min(parity: list[int]) -> tuple[int, int, int, int, int]:
    """Least positive representative of the parity-prefix cylinder."""
    D, c, N = carry_data(parity)
    if N == 0:
        return 1, 0, D, c, 0
    mod = 1 << N
    residue = (-c * pow(pow(3, D, mod), -1, mod)) % mod
    n = residue if residue else mod
    assert (pow(3, D) * n + c) % mod == 0
    return n, N, D, c, residue


def scan(reset_depth: int) -> dict[str, Any]:
    words = transitions = tail_checks = 0
    max_t = {1: 0, 2: 0}
    t_values = {1: set(), 2: set()}
    trap: dict[str, int] | None = None

    # Mutation witnesses.  A tooth passes only when the mutated statement is
    # actually falsified by a state in this same exhaustive census.
    bad_stacked_is_t: dict[str, int] | None = None
    bad_gap_starts_left: dict[str, int] | None = None
    bad_omit_gap: dict[str, int] | None = None

    for mask in range(1 << reset_depth):
        resets = [(mask >> i) & 1 for i in range(reset_depth)]
        blocks = blocks_from_resets(resets)
        full_parity = parity_of_blocks(blocks)
        n_full, N_full, *_ = cylinder_min(full_parity)
        words += 1

        # The first block is a harmless finite prefix.  Every later transition
        # is tested, and their windows must partition [N_1,N_final).
        N_first = len(parity_of_blocks(blocks[:1]))
        covered: list[int] = []
        rows: list[tuple[int, int, int, int, int]] = []
        for j in range(1, len(blocks)):
            pre = parity_of_blocks(blocks[:j])
            nxt = parity_of_blocks(blocks[: j + 1])
            n0, N, D, c, _ = cylinder_min(pre)
            n1, N1, *_ = cylinder_min(nxt)
            d, g = blocks[j], 1
            assert N1 == N + d + g
            assert n1 >= n0 and (n1 - n0) % (1 << N) == 0
            u = (n1 - n0) >> N
            t = u & ((1 << d) - 1)
            s = u >> d
            assert 0 <= t < (1 << d) and 0 <= s < (1 << g)

            # N1: the two integers are exactly the seed's two adjacent windows.
            assert t == ((n_full >> N) & ((1 << d) - 1))
            assert s == ((n_full >> (N + d)) & ((1 << g) - 1))

            # DICT: the literal +1 is load-bearing.
            x_num = pow(3, D) * n0 + c
            assert x_num % (1 << N) == 0
            x_min = x_num >> N
            mod = 1 << d
            t_dict = (-(x_min + 1) * pow(pow(3, D, mod), -1, mod)) % mod
            assert t == t_dict

            odd_window = list(range(N, N + d))
            gap_window = list(range(N + d, N1))
            covered.extend(odd_window + gap_window)
            rows.append((N, N1, t, s, u))
            transitions += 1
            t_values[d].add(t)
            max_t[d] = max(max_t[d], t)

            if u != t and bad_stacked_is_t is None:
                bad_stacked_is_t = {"mask": mask, "block": j, "t": t,
                                    "s": s, "stacked_lift": u}
            # Shift the gap start left by one: the last odd-run bit is then
            # falsely read as the gap digit whenever that bit differs.
            wrong_s = (n_full >> (N + d - 1)) & 1
            if wrong_s != s and bad_gap_starts_left is None:
                bad_gap_starts_left = {"mask": mask, "block": j,
                                       "true_s": s, "mutated_s": wrong_s}
            if gap_window and bad_omit_gap is None:
                bad_omit_gap = {"mask": mask, "block": j,
                                "missing_position": gap_window[0]}

        assert covered == list(range(N_first, N_full))

        # Every finite-tail instance of COVER, not just the full union.
        for q, (N, _, _, _, _) in enumerate(rows):
            all_zero_windows = all(t == 0 and s == 0 for _, _, t, s, _ in rows[q:])
            seed_tail_zero = (n_full >> N) == 0
            assert all_zero_windows == seed_tail_zero
            tail_checks += 1

        # The constant-reset word exposes the coordinate warning exactly.
        if mask == 0:
            for j, (N, _, t, s, u) in enumerate(rows):
                if j >= 1 and (t, s, u) == (3, 1, 7):
                    trap = {"block": j + 1, "clock": N, "dict_shift": t,
                            "gap_digit": s, "stacked_return_lift": u}
                    break

    mutations = {
        "stacked_return_lift_is_dict_shift": bad_stacked_is_t,
        "gap_window_starts_one_bit_left": bad_gap_starts_left,
        "gap_window_has_zero_width": bad_omit_gap,
    }
    assert all(v is not None for v in mutations.values())
    assert trap is not None
    assert t_values[1] == {0, 1}
    assert t_values[2] == {0, 1, 2, 3}
    return {
        "arithmetic": "exact Python integers; no floating point",
        "reset_depth": reset_depth,
        "reset_words": words,
        "block_transitions": transitions,
        "finite_tail_equivalences": tail_checks,
        "dict_shift_values": {str(k): sorted(v) for k, v in t_values.items()},
        "constant_reset_coordinate_trap": trap,
        "mutations_refuted": mutations,
        "claim_checked": "odd-run and gap windows partition every seed tail; t=s=0 on a tail iff that tail has no 1-digits",
        "pass": True,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reset-depth", type=int, default=10)
    ap.add_argument("--output", type=Path, default=HERE / "digit_cover.json")
    args = ap.parse_args()
    if args.reset_depth < 2:
        ap.error("--reset-depth must be at least 2")
    result = scan(args.reset_depth)
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end="")
    print("COVER CENSUS PASS: "
          f"{result['reset_words']} reset words, "
          f"{result['block_transitions']} block transitions, "
          f"{result['finite_tail_equivalences']} tail equivalences; "
          f"{len(result['mutations_refuted'])}/3 coordinate mutations refuted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

