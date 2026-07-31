#!/usr/bin/env python3
"""Content-mutation audit for all 17 report sites in ALET's author driver.

Input: ``--author-main`` must name the ``main.py`` extracted from the pinned
commit, and ``--scratch-root`` must be verifier-owned scratch.  For each named
report site this leg changes the computed datum or mathematical boundary that
the site guards, runs the mutated driver on a bounded domain containing a
witness, and requires a nonzero return whose FIRST ``FAIL`` row names that site.

The leg itself fails on any author file whose expected check site is missing or
duplicated, any mutation that exits zero, or any mutation whose first failure is
not its target.  Concrete falsifying inputs are carried in ``SPECS`` (for
example the all-ones prefix for the strict low bound, ``C=5`` for the changed
prime, the boundary ``d=(1,1),g=(2)``, and converse
``d=(1,1,1),g=(1,2),N=2``).  Exact integers only; no author module is imported.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Mutation:
    target: str
    description: str
    witness: str
    old: str
    new: str


SPECS = (
    Mutation(
        "T1.all_low_endpoint",
        "tighten a_N < A_N to a_N < A_N-1",
        "N=0 already hits the changed bound; all-ones hits equality A_N-1",
        "if not (0 <= a_n < A):",
        "if not (0 <= a_n < A - 1):",
    ),
    Mutation(
        "T1.canonical_form",
        "shift the canonical residue by one",
        "word 1 at its first post-one endpoint",
        "if seen_one and a_n != (C * pow(Q, -1, A)) % A:",
        "if seen_one and a_n != ((C * pow(Q, -1, A)) + 1) % A:",
    ),
    Mutation(
        "T1.closed_residue",
        "reverse the sign in the closed residue",
        "a nonzero word prefix, e.g. word 1",
        "if rs[n] != (-C * pow(A, -1, Q)) % Q:",
        "if rs[n] != (C * pow(A, -1, Q)) % Q:",
    ),
    Mutation(
        "T1.three_never_divides_C",
        "replace the guarded prime 3 by 5",
        "word 11 has carry C_2=5",
        "if C and C % 3 == 0:",
        "if C and C % 5 == 0:",
    ),
    Mutation(
        "T1.tight_at_all_ones",
        "replace 3^N-1 by 3^N",
        "the length-one all-ones prefix",
        "t_iter(rs1[n], n) == 3 ** n - 1",
        "t_iter(rs1[n], n) == 3 ** n",
    ),
    Mutation(
        "T1.mutation_sign_flip_fires",
        "replace the planted +C residue by the correct -C residue",
        "every nonempty prefix then restores defining divisibility",
        "if n and (A * ((C * pow(A, -1, Q)) % Q) + C) % Q:",
        "if n and (A * ((-C * pow(A, -1, Q)) % Q) + C) % Q:",
    ),
    Mutation(
        "D.bit_rule",
        "delete omega_N from the checked digit rule",
        "seed-residue bit 1 at N=0 for word starting in 1",
        "if bit != (a_n + word[n]) % 2:",
        "if bit != a_n % 2:",
    ),
    Mutation(
        "D.bits_reassemble_R",
        "shift every reconstructed residue bit one place left",
        "any word with nonzero residue, e.g. word 1",
        "if rs[L] != sum(((rs[n + 1] - rs[n]) >> n) << n for n in range(L)):",
        "if rs[L] != sum(((rs[n + 1] - rs[n]) >> n) << (n + 1) for n in range(L)):",
    ),
    Mutation(
        "D.zero_letter_reduction",
        "flip the expected zero-letter parity",
        "any checked zero letter",
        "if word[n] == 0 and bit != a_n % 2:",
        "if word[n] == 0 and bit != (a_n + 1) % 2:",
    ),
    Mutation(
        "D.mutation_drop_w_fires",
        "replace the planted dropped-letter mutant by the correct rule",
        "every checked digit then agrees and the firing count becomes zero",
        "if bit != a_n % 2:\n                        mut_dropw_fired += 1",
        "if bit != (a_n + word[n]) % 2:\n                        mut_dropw_fired += 1",
    ),
    Mutation(
        "L2.dictionary",
        "compare the dictionary seed with tape time t_N-1",
        "d=(1,1), g=(1), N=1",
        "if (1 << ds[0]) * rbar - 1 != rs[tN] or \\",
        "if (1 << ds[0]) * rbar - 1 != rs[tN - 1] or \\",
    ),
    Mutation(
        "L2.mutation_index_shift_fires",
        "replace the shifted-time mutant by the correct time",
        "every anchor tuple then makes the firing count zero",
        "if (1 << ds[0]) * rbar - 1 != rs[tN - 1]:",
        "if (1 << ds[0]) * rbar - 1 != rs[tN]:",
    ),
    Mutation(
        "T3.aa_at_most_P",
        "strengthen a_N <= P_N to a_N < P_N",
        "boundary d=(1,1), g=(2), N=1 has equality",
        "if aa > P:",
        "if aa >= P:",
    ),
    Mutation(
        "T4.boundary_divisibility",
        "double the claimed multiplicative order",
        "boundary d=(1,1), g=(2), N=1 has order 2, not 4",
        "order = 2 * 3 ** (d_prev - 1)",
        "order = 4 * 3 ** (d_prev - 1)",
    ),
    Mutation(
        "T4.no_boundary_in_scope",
        "strengthen even gap to divisibility by four",
        "boundary d=(1,1), g=(2), N=1",
        "all(gs[N - 1] % 2 == 0 for _, gs, N in boundary),",
        "all(gs[N - 1] % 4 == 0 for _, gs, N in boundary),",
    ),
    Mutation(
        "T4.mutation_odd_version_fires",
        "count odd rather than even boundary gaps as violations",
        "all genuine boundary gaps in the bounded domain are even",
        "mut_odd = sum(1 for _, gs, N in boundary if gs[N - 1] % 2 == 0)",
        "mut_odd = sum(1 for _, gs, N in boundary if gs[N - 1] % 2 == 1)",
    ),
    Mutation(
        "T4.converse_is_false",
        "replace non-boundary by the impossible a_N>P_N predicate",
        "d=(1,1,1), g=(1,2), N=2 is divisible and non-boundary",
        "if aa != P:\n                            div_not_boundary += 1",
        "if aa > P:\n                            div_not_boundary += 1",
    ),
)


def run_one(source: str, spec: Mutation, scratch_root: Path) -> str:
    occurrences = source.count(spec.old)
    if occurrences != 1:
        raise RuntimeError(
            f"{spec.target}: expected one mutation site, found {occurrences}"
        )
    mutated = source.replace(spec.old, spec.new, 1)
    with tempfile.TemporaryDirectory(prefix="alet_mut_", dir=scratch_root) as temp:
        temp_path = Path(temp)
        script = temp_path / "main.py"
        output = temp_path / "result.json"
        script.write_text(mutated)
        command = [
            sys.executable,
            str(script),
            "--word-len",
            "5",
            "--max-stages",
            "2",
            "--max-d",
            "2",
            "--max-g",
            "4",
            "--output",
            str(output),
        ]
        completed = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=60,
            check=False,
        )
    fail_rows = [line for line in completed.stdout.splitlines() if line.startswith("FAIL ")]
    first_fail = fail_rows[0].split(" ::", 1)[0][5:] if fail_rows else None
    if completed.returncode == 0:
        raise RuntimeError(f"{spec.target}: mutant exited zero")
    if first_fail != spec.target:
        raise RuntimeError(
            f"{spec.target}: first failure was {first_fail!r}; output={completed.stdout!r}"
        )
    return f"return={completed.returncode} first_fail={first_fail} witness={spec.witness}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--author-main", type=Path, required=True)
    parser.add_argument("--scratch-root", type=Path, required=True)
    args = parser.parse_args()
    if not args.author_main.is_file():
        parser.error("--author-main must be a file")
    args.scratch_root.mkdir(parents=True, exist_ok=True)
    source = args.author_main.read_text()
    try:
        for spec in SPECS:
            detail = run_one(source, spec, args.scratch_root)
            print(
                f"MUTATION_PASS {spec.target} :: {spec.description}; {detail}"
            )
    except (RuntimeError, subprocess.TimeoutExpired) as error:
        print(f"MUTATION_TEETH_FAIL {error}")
        return 1
    print(f"MUTATION_TEETH_PASS count={len(SPECS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

