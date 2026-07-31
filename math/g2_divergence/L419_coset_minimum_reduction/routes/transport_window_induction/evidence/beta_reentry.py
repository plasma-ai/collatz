#!/usr/bin/env python3
"""Exhaust the finite beta-indexed one-sided predecessor inventory.

For a nonseed spine pair ``v -> current`` with predecessor ``r``, write

``D = |E(current)|, Dp = |E(v)|, Dpp = |E(r)|`` and use the page's
cap-selected comparison window

``T = min(32, bit_length(D)-1, bit_length(Dp)-1)``.

A *one-sided predecessor representation cell* is a tuple

``(sigma, beta, sigma_p, beta_p, phase)``

such that both strict one-sided guards hold,

``3**beta * 2**T < D`` and
``3**beta_p * 2**(phase+T) < Dp``,

and the transported current base equals the predecessor hover base:

```
-sigma*eps*3**(beta-Kp)*(eprime**-1)
  == sigma_p*3**beta_p*2**phase*(Dpp**-1)       (mod Dp).
```

The enumeration is exhaustive because each positive exponent is increased
from zero only while its strict guard holds.  It establishes the finite
inventory claimed on the route page: no current-beta-zero window re-enters;
over all admissible current betas there are 2,0,0,0,0,0,34 cells on the seven
pairs.  All arithmetic is exact integers; no factorization or discrete log is
used.

Because the total is an artifact of the declared cap in
``T = min(32, bit_length(D)-1, bit_length(Dp)-1)``, the run also sweeps the
cap over {8, 12, 16, 20, 24, 28, 31, 32, 33, 36, 40} and checks the route
page's cap-relativity quote: totals 74 down to 26, the middle pair
``(27,17)->(46,29)`` inhabited exactly at caps 8 and 12 (8 and 4 cells), and
zero current-beta-zero cells at every cap.  It also checks the two
structural-degeneracy identities behind the inhabited pairs: the first pair's
rung-two-back conductor is the degenerate ``Dpp = 1`` with step error
``e' = -1``, and the last pair's step error equals ``+Dpp`` identically, so
its cells all carry ``sigma_p = -sigma``, ``phase = 0``,
``beta_p = beta - 53``.

The driver takes an output directory so it can be rerun without overwriting
preserved artifacts.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)
EXPECTED_COUNTS = (2, 0, 0, 0, 0, 0, 34)
# cap -> (total cells, inhabited pairs, current-beta-zero cells)
EXPECTED_CAP_SWEEP = {
    8: (74, 3, 0),
    12: (66, 3, 0),
    16: (56, 2, 0),
    20: (52, 2, 0),
    24: (46, 2, 0),
    28: (42, 2, 0),
    31: (38, 2, 0),
    32: (36, 2, 0),
    33: (34, 2, 0),
    36: (32, 2, 0),
    40: (26, 2, 0),
}
# cap -> cell count at the middle pair (27,17)->(46,29) (index 3)
EXPECTED_MIDDLE_PAIR = {8: 8, 12: 4}


def error(rung: tuple[int, int]) -> int:
    a, k = rung
    return (1 << a) - 3**k


def sign(value: int) -> int:
    return 1 if value > 0 else -1


def guarded_betas(conductor: int, window: int) -> list[int]:
    betas: list[int] = []
    beta = 0
    power = 1
    while power * (1 << window) < conductor:
        betas.append(beta)
        beta += 1
        power *= 3
    return betas


def predecessor_inventory(
    conductor: int, anchor: int, window: int
) -> dict[int, list[dict[str, int]]]:
    """Map each residue base to every guard-admissible representation."""

    inverse_anchor = pow(anchor, -1, conductor)
    inventory: dict[int, list[dict[str, int]]] = {}
    beta = 0
    power_three = 1
    while power_three * (1 << window) < conductor:
        phase = 0
        power = power_three
        while power * (1 << window) < conductor:
            for sigma in (1, -1):
                base = sigma * power * inverse_anchor % conductor
                inventory.setdefault(base, []).append(
                    {
                        "sigma_previous": sigma,
                        "beta_previous": beta,
                        "phase": phase,
                    }
                )
            phase += 1
            power <<= 1
        beta += 1
        power_three *= 3
    return inventory


def pair_cells(index: int, cap: int = 32) -> dict[str, object]:
    previous_previous = SPINE[index - 1]
    previous = SPINE[index]
    current = SPINE[index + 1]
    ap, kp = previous
    a, k = current
    dpp = abs(error(previous_previous))
    dp = abs(error(previous))
    d = abs(error(current))
    window = min(cap, d.bit_length() - 1, dp.bit_length() - 1)
    step_error = (1 << (a - ap)) - 3 ** (k - kp)
    epsilon = sign(error(current))

    representations = predecessor_inventory(dp, dpp, window)
    cells: list[dict[str, int]] = []
    for sigma_current in (1, -1):
        for beta_current in guarded_betas(d, window):
            transported = (
                -sigma_current
                * epsilon
                * pow(3, beta_current - kp, dp)
                * pow(step_error, -1, dp)
            ) % dp
            for representation in representations.get(transported, ()):
                cells.append(
                    {
                        "sigma_current": sigma_current,
                        "beta_current": beta_current,
                        **representation,
                    }
                )
    return {
        "pair": [previous, current],
        "D": d,
        "D_previous": dp,
        "D_previous_previous": dpp,
        "T": window,
        "current_beta_count": len(guarded_betas(d, window)),
        "predecessor_base_count": len(representations),
        "cells": cells,
        "cell_count": len(cells),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().with_name("output"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    rows = [pair_cells(index) for index in range(1, len(SPINE) - 1)]
    counts = tuple(int(row["cell_count"]) for row in rows)
    beta_zero_count = sum(
        cell["beta_current"] == 0
        for row in rows
        for cell in row["cells"]  # type: ignore[index]
    )

    pattern_ok = counts == EXPECTED_COUNTS and beta_zero_count == 0
    if pattern_ok:
        first = rows[0]["cells"]
        last = rows[-1]["cells"]
        pattern_ok = (
            {cell["beta_current"] for cell in first} == {1}
            and all(cell["beta_previous"] == 0 for cell in first)
            and all(cell["phase"] == 0 for cell in first)
            and all(
                cell["sigma_previous"] == -cell["sigma_current"] for cell in first
            )
            and {cell["beta_current"] for cell in last} == set(range(53, 70))
            and all(
                cell["beta_previous"] == cell["beta_current"] - 53
                for cell in last
            )
            and all(cell["phase"] == 0 for cell in last)
            and all(
                cell["sigma_previous"] == -cell["sigma_current"] for cell in last
            )
        )

    # Cap-relativity sweep: the page quotes the census only cap-relative, so
    # the leg checks the quoted sweep numbers rather than leaving them prose.
    cap_sweep: dict[str, dict[str, int]] = {}
    sweep_ok = True
    for cap, (etotal, einhabited, ebeta_zero) in sorted(EXPECTED_CAP_SWEEP.items()):
        swept = [pair_cells(index, cap) for index in range(1, len(SPINE) - 1)]
        total = sum(int(row["cell_count"]) for row in swept)
        inhabited = sum(1 for row in swept if row["cell_count"])
        beta_zero = sum(
            cell["beta_current"] == 0
            for row in swept
            for cell in row["cells"]  # type: ignore[index]
        )
        cap_sweep[str(cap)] = {
            "total": total,
            "inhabited_pairs": inhabited,
            "beta_zero_cells": beta_zero,
        }
        sweep_ok = sweep_ok and (total, inhabited, beta_zero) == (
            etotal,
            einhabited,
            ebeta_zero,
        )
        if cap in EXPECTED_MIDDLE_PAIR:
            middle = int(swept[3]["cell_count"])
            cap_sweep[str(cap)]["middle_pair_cells"] = middle
            sweep_ok = sweep_ok and middle == EXPECTED_MIDDLE_PAIR[cap]

    # Structural-degeneracy identities behind the two inhabited pairs.
    first_step_error = (1 << (8 - 5)) - 3 ** (5 - 3)
    last_step_error = (1 << (149 - 84)) - 3 ** (94 - 53)
    degeneracies_ok = (
        abs(error(SPINE[1 - 1])) == 1
        and first_step_error == -1
        and last_step_error == abs(error(SPINE[6]))
    )

    pattern_ok = pattern_ok and sweep_ok and degeneracies_ok

    result = {
        "arithmetic": "exact integers",
        "definition": (
            "Cells are all sign/current-beta/predecessor-sign/predecessor-beta/"
            "phase tuples satisfying both strict window guards and the displayed "
            "transported-base congruence."
        ),
        "expected_counts": EXPECTED_COUNTS,
        "observed_counts": counts,
        "beta_zero_cell_count": beta_zero_count,
        "cap_sweep": cap_sweep,
        "degeneracy_identities": {
            "first_pair_dpp": abs(error(SPINE[0])),
            "first_pair_step_error": first_step_error,
            "last_pair_step_error_equals_dpp": last_step_error
            == abs(error(SPINE[6])),
        },
        "rows": rows,
        "verdict": "PASS" if pattern_ok else "FAIL",
    }
    (args.output_dir / "beta_reentry.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    for row in rows:
        print(
            f"{'PASS' if row['cell_count'] in (0, 2, 34) else 'CHECK'} "
            f"{tuple(row['pair'][0])}->{tuple(row['pair'][1])}: "
            f"T={row['T']} cells={row['cell_count']}"
        )
    sweep_totals = tuple(
        cap_sweep[str(cap)]["total"] for cap in sorted(EXPECTED_CAP_SWEEP)
    )
    print(
        f"{'PASS' if sweep_ok else 'FAIL'} cap sweep 8..40: "
        f"totals={sweep_totals}; beta=0 cells zero at every cap; "
        f"middle pair (27,17)->(46,29) cells 8@cap8 4@cap12"
    )
    print(
        f"{'PASS' if degeneracies_ok else 'FAIL'} degeneracy identities: "
        f"first pair Dpp=1 with e'=-1; last pair e'=+Dpp"
    )
    print(
        f"{result['verdict']}: beta=0 cells={beta_zero_count}; "
        f"all-beta pair counts={counts}; total={sum(counts)}"
    )
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
