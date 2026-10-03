#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Refute L575's claim that its plus-law holds verbatim on the 3x-1 twin.

Exit zero means the frozen consequence sentence was found and the exact
positive-twin witness x=5 refuted it. Control mode corrects the transport
dictionary in memory and requires the attacked phrase to disappear.
"""

from __future__ import annotations

import argparse
import io
import re
import subprocess
import tarfile
from pathlib import Path

import verify


TARGET = f"{verify.CLAIM_PATH}/_index.md"
FALSE_PATTERN = re.compile(
    r"The laws \(i\) are sign-blind and hold verbatim on the 3x-1 twin",
    re.IGNORECASE,
)


def frozen_card(repo_root: Path) -> str:
    archived = subprocess.run(
        ["git", "archive", "--format=tar", verify.PIN, verify.CLAIM_PATH],
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if archived.returncode != 0:
        raise RuntimeError(
            archived.stderr.decode("utf-8", errors="replace").strip()
        )
    with tarfile.open(fileobj=io.BytesIO(archived.stdout), mode="r:") as archive:
        member = archive.getmember(TARGET)
        extracted = archive.extractfile(member)
        if extracted is None:
            raise RuntimeError(f"could not read {TARGET}")
        return extracted.read().decode("utf-8")


def v2(value: int) -> int:
    if value == 0:
        raise ValueError("v2(0) is undefined")
    value = abs(value)
    return (value & -value).bit_length() - 1


def twin_step(value: int) -> tuple[int, int]:
    numerator = 3 * value - 1
    exponent = v2(numerator)
    return numerator // 2**exponent, exponent


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", required=True, type=Path)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()

    source = frozen_card(args.repo_root.resolve())
    normalized = " ".join(source.split())
    sentence_found = bool(FALSE_PATTERN.search(normalized))

    start = 5
    successor, first_letter = twin_step(start)
    next_successor, second_letter = twin_step(successor)
    first_deviation = 1 if first_letter >= 2 else 2
    plus_congruence_law = (first_letter == 1) == (start % 4 == 3)
    plus_run_law = first_deviation == v2(start + 1)
    transported_congruence_law = (first_letter == 1) == (start % 4 == 1)
    transported_run_law = first_deviation == v2(start - 1)

    print(f"PIN {verify.PIN}")
    print(f"TARGET {TARGET}")
    print(f"FALSE CONSEQUENCE SENTENCE FOUND {sentence_found}")
    print(
        "WITNESS positive 3x-1 twin: "
        f"{start} --a={first_letter}--> {successor} "
        f"--a={second_letter}--> {next_successor}"
    )
    print(
        f"start mod 4={start % 4}; first deviation={first_deviation}; "
        f"v2(start+1)={v2(start+1)}; v2(start-1)={v2(start-1)}"
    )
    print(f"PLUS CONGRUENCE LAW HOLDS {plus_congruence_law}")
    print(f"PLUS RUN LAW HOLDS {plus_run_law}")
    print(f"TRANSPORTED CONGRUENCE LAW HOLDS {transported_congruence_law}")
    print(f"TRANSPORTED RUN LAW HOLDS {transported_run_law}")

    attack_hit = (
        sentence_found
        and (first_letter, successor, second_letter, next_successor) == (1, 7, 2, 5)
        and not plus_congruence_law
        and not plus_run_law
        and transported_congruence_law
        and transported_run_law
    )
    print(f"TWIN VERBATIM ATTACK HIT {attack_hit}")
    if not attack_hit:
        print("ATTACK FAILED")
        return 1

    print(
        "REFUTED SURFACE: on the positive 3x-1 twin the correct dictionary "
        "uses x-1 and residue 1 mod 4, not L575(i)'s x+1 and residue 3 mod 4"
    )

    if args.controls:
        corrected = FALSE_PATTERN.sub(
            "The laws (i) transport under negation to the 3x-1 twin, "
            "with x+1 replaced by x-1 and residue 3 mod 4 by 1 mod 4",
            normalized,
        )
        if FALSE_PATTERN.search(corrected):
            print("CONTROL FAILED: corrected fixture retains attacked phrase")
            return 1
        print(
            "CONTROL FLIPPED twin_consequence_attack: the corrected transport "
            "sentence no longer asserts the refuted verbatim law"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
