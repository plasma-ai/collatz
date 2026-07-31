#!/usr/bin/env python3
"""Exact evidence for the 4.11 canonical-representative parity law.

The driver uses Python integers only.  It checks the new law against the
independently recomputed carry recurrence on three named live corner words and
two adaptive adversarial words.  Every reported word has more than 200 checked
law transitions.

Usage:
    python parity_transfer.py
    python parity_transfer.py --output /tmp/parity_transfer.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path


def least_positive(a: int, modulus: int) -> int:
    residue = a % modulus
    return residue if residue else modulus


def block_b(m: int) -> str:
    return "10" + "110" * m


P_BLOCK = block_b(3) + block_b(4)
Q_BLOCK = block_b(4) + block_b(3)


def parse_parity(parity: str) -> tuple[list[int], list[int]]:
    """Parse 1^d0 0^g0 1^d1 0^g1 ... into its positive run lengths."""
    assert parity and parity[0] == "1" and parity[-1] == "0"
    depths: list[int] = []
    gaps: list[int] = []
    i = 0
    while i < len(parity):
        j = i
        while j < len(parity) and parity[j] == "1":
            j += 1
        depths.append(j - i)
        i = j
        while j < len(parity) and parity[j] == "0":
            j += 1
        gaps.append(j - i)
        i = j
    assert all(d in (1, 2) for d in depths)
    assert all(g == 1 for g in gaps)
    return depths, gaps


def blocks_to_depths(blocks: list[str]) -> list[int]:
    parity = "".join(P_BLOCK if symbol == "P" else Q_BLOCK for symbol in blocks)
    depths, gaps = parse_parity(parity)
    assert len(depths) == len(gaps)
    return depths


def member_c_blocks(count: int) -> list[str]:
    """The filed member-c macro word, truncated to ``count`` blocks."""
    result = list("PQQQPQPPPPPP")
    run = 3
    while len(result) < count:
        result.extend("P" * run)
        result.append("Q")
        run += 1
    return result[:count]


@dataclass(frozen=True)
class State:
    """Carry state at anchor N >= 1, including the current depth d_N."""

    N: int
    D: int
    H: int
    C: int
    d: int
    b: int


def first_state(depths: list[int]) -> State:
    """Build N=1 directly from D_0=H_0=C_0=0 and gap g_0=1."""
    assert len(depths) >= 2
    D = depths[0]
    H = 1 + depths[1]
    C = 1
    P = 3**D
    Q = 1 << H
    b = least_positive(C * pow(Q, -1, P), P)
    return State(1, D, H, C, depths[1], b)


def direct_advance(state: State, d_next: int) -> State:
    """Advance the original carry recurrence, without using the new law."""
    assert d_next in (1, 2)
    D = state.D + state.d
    H = state.H + 1 + d_next
    C = 3**state.d * state.C + (1 << state.H)
    P = 3**D
    Q = 1 << H
    b = least_positive(C * pow(Q, -1, P), P)
    return State(state.N + 1, D, H, C, d_next, b)


def parity_law(state: State, d_next: int) -> dict[str, int | bool]:
    """Predict b_{N+1} and its parity solely through the correction lifts."""
    e = 1 + d_next
    D_next = state.D + state.d
    P_next = 3**D_next
    A = 3**state.d * state.b + 1

    modulus = 1 << e
    j = (-A * pow(P_next, -1, modulus)) % modulus
    numerator = A + j * P_next
    predicted, remainder = divmod(numerator, modulus)
    assert remainder == 0

    extra_modulus = 1 << (e + 1)
    j_hat = (-A * pow(P_next, -1, extra_modulus)) % extra_modulus
    assert j_hat in (j, j + modulus)
    eta = j_hat // modulus
    assert eta in (0, 1)

    # The exact bounded state advertised in the proof.
    order = 2 if e + 1 == 3 else 4
    reduced_A = (3**state.d * (state.b % extra_modulus) + 1) % extra_modulus
    reduced_P = pow(3, D_next % order, extra_modulus)
    reduced_j_hat = (
        -reduced_A * pow(reduced_P, -1, extra_modulus)
    ) % extra_modulus
    eta_from_state = reduced_j_hat // modulus
    assert eta_from_state == eta

    return {
        "e": e,
        "A": A,
        "j": j,
        "j_hat": j_hat,
        "eta": eta,
        "predicted": predicted,
        "preserves": eta == state.b % 2,
        "state_order": order,
    }


def simple_b_sequence(depths: list[int]) -> list[int]:
    """Canonical representatives, for adversary scoring only."""
    state = first_state(depths)
    result = [state.b]
    for d_next in depths[2:]:
        state = direct_advance(state, d_next)
        result.append(state.b)
    return result


def adaptive_blocks(objective: str, count: int) -> list[str]:
    """Choose each next P/Q block by its nine new canonical parities."""
    assert objective in {"dodge_even", "force_even"}
    blocks = ["P"]
    while len(blocks) < count:
        scores: dict[str, int] = {}
        for candidate in ("P", "Q"):
            representatives = simple_b_sequence(
                blocks_to_depths(blocks + [candidate])
            )
            scores[candidate] = sum(b % 2 == 0 for b in representatives[-9:])
        if objective == "dodge_even":
            choice = "P" if scores["P"] <= scores["Q"] else "Q"
        else:
            choice = "P" if scores["P"] >= scores["Q"] else "Q"
        blocks.append(choice)
    return blocks


def transition_eta(d: int, d_next: int, b: int, D_next: int) -> int:
    """Finite-state version of the top correction bit."""
    e = 1 + d_next
    modulus = 1 << (e + 1)
    A = (3**d * b + 1) % modulus
    P = pow(3, D_next, modulus)
    return ((-A * pow(P, -1, modulus)) % modulus) >> e


EXPECTED_DEAD_ODD = {
    (1, 0): [5, 15],
    (1, 1): [3, 5],
    (2, 0): [5, 7],
    (2, 1): [1, 7],
}


def local_tables() -> dict[str, object]:
    """Exhaust the exact parity carrier and the two-choice dead cylinders."""
    rows: list[dict[str, int]] = []
    for d in (1, 2):
        for d_next in (1, 2):
            e = 1 + d_next
            modulus = 1 << (e + 1)
            order = 2 if modulus == 8 else 4
            for D_class in range(order):
                for b_class in range(modulus):
                    rows.append(
                        {
                            "d": d,
                            "d_next": d_next,
                            "D_next_mod_order": D_class,
                            "b_modulus": modulus,
                            "b_class": b_class,
                            "eta": transition_eta(d, d_next, b_class, D_class),
                        }
                    )

    dead: dict[str, list[int]] = {}
    for d in (1, 2):
        for parity_D in (0, 1):
            bad = []
            for b_class in range(1, 16, 2):
                outcomes_by_representative = [
                    [
                        transition_eta(d, d_next, b_class, D_representative)
                        for d_next in (1, 2)
                    ]
                    for D_representative in (parity_D, parity_D + 2)
                ]
                # For odd b the apparent mod-4 phase collapses to parity;
                # this assertion is load-bearing in the four-row dead table.
                assert (
                    outcomes_by_representative[0]
                    == outcomes_by_representative[1]
                )
                outcomes = outcomes_by_representative[0]
                if outcomes == [0, 0]:
                    bad.append(b_class)
            assert bad == EXPECTED_DEAD_ODD[(d, parity_D)]
            dead[f"d={d},D_next_mod_2={parity_D}"] = bad
    return {"carrier_rows": rows, "all_odd_dead_cylinders_mod_16": dead}


def analyze_word(name: str, depths: list[int], kind: str) -> dict[str, object]:
    assert len(depths) >= 203
    assert set(depths) <= {1, 2}
    state = first_state(depths)
    law_hops = 0
    destination_even = 0
    preserve = 0
    flip = 0
    upper = 0
    lower = 0
    low_lift = 0
    high_lift = 0
    omitted_deposit_mutations = 0
    wrong_conductor_mutations = 0
    twin_checks = 0

    for d_next in depths[2:]:
        direct = direct_advance(state, d_next)
        law = parity_law(state, d_next)
        assert law["predicted"] == direct.b
        assert law["eta"] == direct.b % 2
        assert 1 <= direct.b < 3**direct.D
        assert 0 < law["A"] < 3**direct.D

        law_hops += 1
        destination_even += direct.b % 2 == 0
        preserve += bool(law["preserves"])
        flip += not bool(law["preserves"])
        upper += law["eta"] == 1
        lower += law["eta"] == 0

        # Low/high lift is independently reconstructed from the 2-adic
        # cylinder representative.
        P = 3**direct.D
        Q = 1 << direct.H
        r_bar = (-direct.C * pow(P, -1, Q)) % Q
        a, remainder = divmod(P * r_bar + direct.C, Q)
        assert remainder == 0 and a > 0
        if a < P:
            low_lift += 1
            assert a == direct.b
        else:
            high_lift += 1

        # Twin orientation: replace C by -C and +1 by -1.  Its canonical
        # representative is P-b, and obeys the corresponding exact law.
        P_old = 3**state.D
        b_twin = P_old - state.b
        b_twin_next = P - direct.b
        e = 1 + d_next
        modulus = 1 << e
        A_twin = 3**state.d * b_twin - 1
        assert 0 < A_twin < P
        j_twin = (-A_twin * pow(P, -1, modulus)) % modulus
        q_twin, rem_twin = divmod(A_twin + j_twin * P, modulus)
        assert rem_twin == 0 and q_twin == b_twin_next
        modulus_hat = modulus << 1
        j_twin_hat = (
            -A_twin * pow(P, -1, modulus_hat)
        ) % modulus_hat
        assert (j_twin_hat // modulus) == (b_twin_next % 2)
        twin_checks += 1

        # Firing mutations.  The first deletes the +1 deposit; the second
        # uses the old conductor exponent in the correction lift.
        A_without_plus_one = 3**state.d * state.b
        mutated_eta = (
            (
                -A_without_plus_one
                * pow(P, -1, 1 << (e + 1))
            )
            % (1 << (e + 1))
        ) >> e
        omitted_deposit_mutations += mutated_eta != direct.b % 2

        wrong_P = 3**state.D
        wrong_eta = (
            (-law["A"] * pow(wrong_P, -1, 1 << (e + 1)))
            % (1 << (e + 1))
        ) >> e
        wrong_conductor_mutations += wrong_eta != direct.b % 2

        state = direct

    assert law_hops >= 200
    assert preserve + flip == law_hops
    assert upper + lower == law_hops
    assert destination_even == lower
    assert twin_checks == law_hops
    assert omitted_deposit_mutations > 0
    assert wrong_conductor_mutations > 0

    depth_bytes = "".join(map(str, depths)).encode()
    return {
        "kind": kind,
        "depth_count": len(depths),
        "law_hops_checked": law_hops,
        "depth_sha256": hashlib.sha256(depth_bytes).hexdigest(),
        "destination_even": destination_even,
        "destination_odd": law_hops - destination_even,
        "even_fraction_exact": f"{destination_even}/{law_hops}",
        "preserve": preserve,
        "flip": flip,
        "upper_extra_bit_lifts": upper,
        "lower_extra_bit_lifts": lower,
        "low_lift_states": low_lift,
        "high_lift_states": high_lift,
        "twin_law_checks": twin_checks,
        "omit_plus_one_mutations_fired": omitted_deposit_mutations,
        "wrong_conductor_mutations_fired": wrong_conductor_mutations,
        "final_D": state.D,
        "final_H": state.H,
        "final_b_bits": state.b.bit_length(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("out") / "parity_transfer.json",
    )
    parser.add_argument("--blocks", type=int, default=36)
    args = parser.parse_args()
    assert args.blocks >= 24  # 24*9 depths already gives >200 law hops.

    live_blocks = {
        "member_c": member_c_blocks(args.blocks),
        "all_P": ["P"] * args.blocks,
        "PQ_alternating": (["P", "Q"] * args.blocks)[: args.blocks],
    }
    adversarial_blocks = {
        "adaptive_dodge_even": adaptive_blocks("dodge_even", args.blocks),
        "adaptive_force_even": adaptive_blocks("force_even", args.blocks),
    }

    words: dict[str, object] = {}
    for name, blocks in live_blocks.items():
        words[name] = analyze_word(name, blocks_to_depths(blocks), "live")
        words[name]["blocks"] = "".join(blocks)
    for name, blocks in adversarial_blocks.items():
        words[name] = analyze_word(
            name, blocks_to_depths(blocks), "adaptive_adversarial"
        )
        words[name]["blocks"] = "".join(blocks)

    assert sum(row["kind"] == "live" for row in words.values()) >= 3
    assert (
        sum(row["kind"] == "adaptive_adversarial" for row in words.values())
        >= 2
    )

    report = {
        "arithmetic": "Python arbitrary-precision integers; no floats",
        "law": (
            "b_next parity = top bit of the unique correction modulo "
            "2^(e+1), e=1+d_next"
        ),
        "words": words,
        "local_state": local_tables(),
        "verdict": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PARITY TRANSFER PASS: "
        f"{len(words)} words, "
        f"{sum(row['law_hops_checked'] for row in words.values())} "
        "exact law transitions"
    )
    print(f"artifact: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
