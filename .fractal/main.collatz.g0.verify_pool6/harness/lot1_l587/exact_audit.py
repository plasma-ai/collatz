#!/usr/bin/env python3
"""Fresh, exact audit harness for frozen L587 at the commissioned pin.

The harness never imports candidate code.  It has three independent legs:

1. cross-read the frozen card/proof/keeper index for the wrap-obligation status;
2. reproduce the finite statement surfaces with an upper mechanical word and
   denominator-cleared ordinary integer divisibility;
3. inspect the documented regenerators for tree preservation and arithmetic
   model fidelity.

``VERDICT=PASS`` means that the verifier's recorded observations were
reproduced.  It does not mean that L587 passed verification; the first and third
legs deliberately reproduce refutation surfaces.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
import tempfile
from pathlib import Path


PIN = "f5846e4a723a0204af3de740b1ea7deb75f726ec"
LOT = "math/g0_cycles/L587_single_seam_shell_all_magnitudes"
LEVELS = {
    3: (8, 5, 3, 2, 12),
    4: (19, 12, 8, 5, 41),
    5: (65, 41, 19, 12, 53),
    6: (84, 53, 65, 41, 306),
    7: (485, 306, 84, 53, 665),
    8: (1054, 665, 485, 306, 15601),
    9: (24727, 15601, 1054, 665, 31867),
}


def git_root() -> Path:
    text = subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], text=True
    )
    return Path(text.strip())


def extract_frozen(root: Path, destination: Path) -> Path:
    archive = subprocess.check_output(
        ["git", "archive", "--format=tar", PIN, LOT], cwd=root
    )
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as bundle:
        bundle.extractall(destination, filter="data")
    return destination / LOT


def line_number(text: str, needle: str) -> int:
    for number, line in enumerate(text.splitlines(), 1):
        if needle in line:
            return number
    return 0


def ceil_div(numerator: int, denominator: int) -> int:
    return -((-numerator) // denominator)


def upper_mechanical_word(p: int, q: int) -> tuple[int, ...]:
    """A cyclic representative constructed without standard-word recursion."""

    return tuple(
        ceil_div((index + 1) * p, q) - ceil_div(index * p, q)
        for index in range(q)
    )


def move(
    word: tuple[int, ...], seam: int, delta: int
) -> tuple[int, ...]:
    moved = list(word)
    moved[(seam - 1) % len(word)] += delta
    moved[seam] -= delta
    return tuple(moved)


def rotate(word: tuple[int, ...], cut: int) -> tuple[int, ...]:
    return word[cut:] + word[:cut]


def rho_cleared(word: tuple[int, ...]) -> tuple[int, int]:
    prefixes = [0]
    for letter in word:
        prefixes.append(prefixes[-1] + letter)
    term_heights = prefixes[:-1]
    shift = max(0, -min(term_heights))
    numerator = sum(
        3 ** (len(word) - 1 - index) * 2 ** (height + shift)
        for index, height in enumerate(term_heights)
    )
    return numerator, shift


def divides_rho(word: tuple[int, ...], modulus: int) -> bool:
    numerator, _ = rho_cleared(word)
    return numerator % modulus == 0


def exact_mu_allowed(j: int, magnitude: int) -> bool:
    _, q, _, q_previous, q_next = LEVELS[j]
    exponent = q - q_previous - 7
    return (
        exponent >= 0
        and 2 ** (2 * magnitude) * q_next**2 <= 3**exponent
    )


def exact_mu_max(j: int) -> int:
    magnitude = 0
    while exact_mu_allowed(j, magnitude + 1):
        magnitude += 1
    return magnitude


def status_leg(frozen: Path, mutant: str) -> tuple[bool, list[str]]:
    card = (frozen / "_index.md").read_text()
    proof = (frozen / "_proof.md").read_text()
    keeper = (frozen / "evidence/verify/_index.md").read_text()

    card_closed = (
        "- [x] The wrap `nu = -1` branch's size estimate" in card
        and "discharged at candidate" in card
    )
    proof_has_block = all(token in proof for token in ("(W0)", "(W1)", "(WM)"))
    keeper_open = (
        "stands as the named open proof\nobligation on the roadmap" in keeper
    )
    if mutant == "status":
        keeper_open = False

    contradiction = card_closed and proof_has_block and keeper_open
    details = [
        "card_closed_line="
        + str(line_number(card, "- [x] The wrap `nu = -1`")),
        "proof_W0_line=" + str(line_number(proof, "(W0)")),
        "keeper_open_line="
        + str(line_number(keeper, "stands as the named open proof")),
        f"status_contradiction={contradiction}",
    ]
    return contradiction, details


def disjoint_math_leg(mutant: str) -> tuple[bool, list[str]]:
    details: list[str] = []
    expected = {3: (1, 4), 4: (0, 0), 6: (0, 0)}
    census_ok = True

    for j in (3, 4, 6):
        p, q, _, _, _ = LEVELS[j]
        modulus = abs(2**p - 3**q)
        if mutant == "math" and j == 4:
            modulus = 1
        word = upper_mechanical_word(p, q)
        canonical_hits = redundant_hits = invalid = rotation_mismatches = 0
        for seam in range(q):
            for delta in (2, -2):
                moved = move(word, seam, delta)
                base_hit = divides_rho(moved, modulus)
                canonical_hits += int(base_hit)
                invalid += int(min(moved) <= 0)
                for cut in range(q):
                    if cut == seam:
                        continue
                    rotated_hit = divides_rho(rotate(moved, cut), modulus)
                    redundant_hits += int(rotated_hit)
                    rotation_mismatches += int(rotated_hit != base_hit)
        row_ok = (
            (canonical_hits, redundant_hits) == expected[j]
            and invalid == 2 * q
            and rotation_mismatches == 0
        )
        census_ok &= row_ok
        details.append(
            f"j={j} modulus={modulus} canonical_hits={canonical_hits} "
            f"redundant_hits={redundant_hits} invalid={invalid}/{2*q} "
            f"rotation_mismatches={rotation_mismatches}"
        )

    maxima = {j: exact_mu_max(j) for j in (5, 7, 8)}
    bounds_ok = maxima == {5: 11, 7: 185, 8: 265}
    details.append(f"exact_mu_max={maxima}")

    repaired_witnesses_ok = all(
        (
            2**1054 < 3**665,
            3**19 > 2**30,
            1054 * 9487 + 30 * 27 > 10**7,
            665 * 9487 + 19 * 27 < 631 * 9999,
            exact_mu_allowed(9, 10_000),
            3 ** (631 * 9999) > (2**10_000 - 1) ** 1000,
        )
    )
    details.append(
        "witness3="
        f"lower_convergent={2**1054 < 3**665} "
        f"bookkeeping={1054*9487 + 30*27} "
        f"allowed={exact_mu_allowed(9, 10_000)} "
        "decimal_surrogate_false="
        f"{3 ** (631 * 9999) > (2**10_000 - 1) ** 1000}"
    )

    # Exact finite attack on the repaired odd-magnitude wrap branch.  The two
    # normalized terms must lie below B_0/9 = 3^q/(9*q_next).
    wrap_rows = wrap_failures = 0
    for j in (5, 7, 8):
        p, q, p_previous, q_previous, q_next = LEVELS[j]
        previous_conductor = abs(2**p_previous - 3**q_previous)
        for magnitude in range(1, exact_mu_max(j) + 1, 2):
            for delta in (magnitude, -magnitude):
                v = p if delta > 0 else p - magnitude
                x_zero = 3 * 2 ** (p + p_previous - 2 - v)
                x_one = (2**magnitude - 1) * previous_conductor
                wrap_rows += 1
                wrap_failures += int(
                    not (
                        9 * q_next * x_zero < 3**q
                        and 9 * q_next * x_one < 3**q
                    )
                )
    wrap_ok = wrap_rows == 464 and wrap_failures == 0
    details.append(
        f"odd_wrap_rows={wrap_rows} exact_B0_over_9_failures={wrap_failures}"
    )

    return census_ok and bounds_ok and repaired_witnesses_ok and wrap_ok, details


def rerun_integrity_leg(frozen: Path, mutant: str) -> tuple[bool, list[str]]:
    mag2 = (frozen / "evidence/mag2_census/main.py").read_text()
    cover = (frozen / "evidence/cover/main.py").read_text()
    output_index = frozen / "evidence/mag2_census/output/_index.md"

    deletes_output = "shutil.rmtree(out)" in mag2
    regenerates_index = '"_index.md"' in mag2 or "'_index.md'" in mag2
    decimal_route = (
        "from decimal import Decimal" in cover
        and ".ln()" in cover
        and "exact integer arithmetic throughout" in cover
    )
    if mutant == "rerun":
        regenerates_index = True
        decimal_route = False

    index_loss = output_index.is_file() and deletes_output and not regenerates_index
    overclaim = decimal_route
    details = [
        f"committed_output_index={output_index.is_file()}",
        f"default_deletes_output={deletes_output}",
        f"default_regenerates_index={regenerates_index}",
        f"tree_loss_detected={index_loss}",
        f"decimal_under_exact_integer_label={overclaim}",
    ]
    return index_loss and overclaim, details


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mutant",
        choices=("none", "status", "math", "rerun"),
        default="none",
        help="plant a control that must turn exactly one audit leg red",
    )
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="l587-frozen-") as directory:
        frozen = extract_frozen(git_root(), Path(directory))
        legs = (
            ("status cross-read",) + status_leg(frozen, args.mutant),
            ("disjoint exact mathematics",) + disjoint_math_leg(args.mutant),
            ("rerun integrity",) + rerun_integrity_leg(frozen, args.mutant),
        )

    for name, passed, details in legs:
        print(f"{'PASS' if passed else 'FAIL'} LEG {name}")
        for detail in details:
            print(f"  {detail}")
    verdict = all(passed for _, passed, _ in legs)
    print(f"MUTANT={args.mutant}")
    if args.mutant == "none" and verdict:
        print("AUDIT_OUTCOME=REFUTED_AS_STATED")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
