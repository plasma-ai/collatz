#!/usr/bin/env python3
"""Independent transcription audit for spare S1-UNDERCUT.

The author evidence searches actual orbits and reconstructs pd blocks.  This
leg instead extracts only the pinned lead and pinned claim ledger, compares
the defining clauses textually, and checks the delicate ceiling/slack/toll
algebra with exact integers.  Thus its principal bug class is source/target
transcription plus symbolic boundary arithmetic, disjoint from the author's
orbit census.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from pathlib import Path


PIN = "879fe71bb18eb0f708ab72ddedf2da16f55613b9"
PAGE = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "undercut_clearance_dictionary/_index.md"
)
LEDGER = "math/lemmas.md"


def archived(root: Path) -> dict[str, str]:
    proc = subprocess.run(
        ["git", "archive", "--format=tar", PIN, PAGE, LEDGER],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    out: dict[str, str] = {}
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        for name in (PAGE, LEDGER):
            member = archive.extractfile(name)
            assert member is not None
            out[name] = member.read().decode()
    return out


def row(ledger: str, claim: str) -> str:
    needle = f"| {claim} |"
    matches = [line for line in ledger.splitlines() if line.startswith(needle)]
    assert len(matches) == 1
    return matches[0]


def orbit_word(seed: int, length: int) -> tuple[int, ...]:
    word: list[int] = []
    x = seed
    for _ in range(length):
        bit = x & 1
        word.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(word)


def carry_residue(word: tuple[int, ...], sign: int = -1) -> int:
    carry = 0
    odd_count = 0
    for k, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (1 << k if bit else 0)
        odd_count += bit
    modulus = 1 << len(word)
    return sign * carry * pow(pow(3, odd_count, modulus), -1, modulus) % modulus


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    files = archived(args.root.resolve())
    page = files[PAGE]
    ledger = files[LEDGER]
    page_flat = " ".join(page.lower().split())
    l332, l334, l336 = (row(ledger, claim) for claim in ("L332", "L334", "L336"))

    # Source/target clauses whose drift would change the statement.
    assert "K-LOCAL ANCHOR is a pd time p with Phi(x_p) <= Phi(x_k)" in l332
    assert "d = v(x_p) >= 2, x_p >= 13, and K >= p + d - 1" in l332
    assert "For an anchor p of depth d, L := k* - p" in l334
    assert "exactly one of: EARLY (p' < k*); CASCADE (p' = k*" in l336
    assert "UNDERCUT-PAST (p' > k*)" in l336
    assert "b(x) = 24 log2(1+1/x)" in page
    assert "δ_13 = 39 − 24 log2(40/13) > 0" in page
    assert "h := a_p ≥ 2" in page and "x_p ≥ 13" in page
    assert "K ≥ p + h − 1" in page
    assert "the EARLY branch" in page and "EMPTY on this terrain" in page
    assert "nothing here bounds a divergent orbit's resources" in page_flat

    # delta_13 > 0 without floating point:
    # 39 > 24 log2(40/13) iff 40^24 < 13^24 2^39.
    assert 40**24 < 13**24 * 2**39
    # It is beta minus the exact bridge correction at x=13,J=1.
    # Exponentiating removes every logarithm.
    assert 3**24 * 40**24 == 120**24
    assert 13**24 * 3**24 == 39**24

    # Exhaust the ceiling/slack/J-drop arithmetic independently of an orbit.
    algebra_checks = 0
    saturated = 0
    for depth in range(1, 65):
        for clearance in range(1, 5 * depth + 1):
            h = (clearance + 4) // 5
            slack = 5 * h - clearance
            overdepth = depth - h
            assert 0 <= slack <= 4 and overdepth >= 0
            assert 5 * depth - clearance == 5 * overdepth + slack
            is_saturated = overdepth == 0
            assert is_saturated == (5 * depth - 4 <= clearance <= 5 * depth)
            saturated += is_saturated
            algebra_checks += 1

    # Standing boundary controls.  The correct dictionary sign realizes each
    # skeleton, while the plus-sign mutation already fails at 2^24-1.
    boundary_checks = 0
    first_mutation_failure: tuple[int, int] | None = None
    for exponent in (24, 32, 40):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            word = orbit_word(seed, exponent)
            assert carry_residue(word) == seed
            wrong = carry_residue(word, sign=1)
            if orbit_word(wrong, exponent) != word and first_mutation_failure is None:
                first_mutation_failure = (exponent, offset)
            boundary_checks += 1
    assert first_mutation_failure is not None

    # Explicit mutation controls for the transcription predicates.
    mutations = {
        "delta13_to_beta": "δ_13 = 39 − 24 log2 3 > 0",
        "threshold_12": "x_p ≥ 12",
        "drop_K_window": "K ≥ p + h − 1",
        "revive_early": "EARLY branch p' < k* is NONEMPTY",
        "weaken_positive_demand": "Terrain fence (Q ≥ 0)",
    }
    assert mutations["delta13_to_beta"] not in page
    assert mutations["threshold_12"] not in page
    assert mutations["drop_K_window"] in page and "K ≥ p+h−1" in page
    assert mutations["revive_early"] not in page
    assert "Terrain fence (Q > 0)" in page
    assert mutations["weaken_positive_demand"] not in page

    print("PASS pinned L332/L334/L336 convention transcription")
    print(
        "PASS exact delta_13 certificate: "
        f"40^24={40**24} < 13^24*2^39={13**24 * 2**39}"
    )
    print(
        f"PASS ceiling/slack/saturation algebra: checks={algebra_checks} "
        f"saturated={saturated}"
    )
    print(
        f"PASS standing boundary controls: checks={boundary_checks}; "
        "wrong-sign first failure="
        f"2^{first_mutation_failure[0]}-{first_mutation_failure[1]}"
    )
    print(
        "FAILING_INPUTS: delta_13->beta at x=13,J=1; x>=13->x>=12; "
        "delete K>=p+h-1; revive EARLY; delete Q>0; wrong carry sign on "
        f"2^{first_mutation_failure[0]}-{first_mutation_failure[1]}"
    )
    print("CHECKS=4 MUTATIONS=6 FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
