#!/usr/bin/env python3
"""Independent surface audit of the pinned carrier/strata transcription.

The subject bytes and quoted source bytes are read directly from a path-scoped
``git archive`` of the frozen commit.  No working-tree mathematical page is
read.  This is a surface-fidelity leg: it checks scope, conditionality,
withdrawal, the corrected window, and the B1-only partition discipline; it
does not try to prove the underlying exclusion law.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from pathlib import Path


PIN = "879fe71bb18eb0f708ab72ddedf2da16f55613b9"
TARGET = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "collision_firing_boundary/_index.md"
)
SOURCE = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "positional_height_complexity_fence/_index.md"
)


def archived_pages(root: Path) -> tuple[str, str]:
    proc = subprocess.run(
        ["git", "archive", "--format=tar", PIN, TARGET, SOURCE],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        target = archive.extractfile(TARGET)
        source = archive.extractfile(SOURCE)
        assert target is not None and source is not None
        return target.read().decode(), source.read().decode()


def carrier_scope_ok(target: str, source: str) -> bool:
    source_scope = (
        "W★" in source
        and "The schedule family `𝒲`" in source
        and "Corollary 3 applies to **every** `D ∈ Π` at once" in source
    )
    target_scope = (
        "Corollary 3 is the Π-subfamily specialization, not the family's"
        in target
        and "covers `W★` and the schedule family `𝒲` (`D ∈ Π`)"
        in target
        and "those hypotheses fail on\n> `M⁺`'s geometric members" in target
    )
    return source_scope and target_scope


def withdrawal_ok(target: str) -> bool:
    cap_fragment = (
        "every-`K` CAP consequence "
        "(`Φ(p_w(K)) ≥ 2^{γ2^{hK}} > 2^K + 2` at every `K`)"
    )
    return (
        target.count(cap_fragment) == 1
        and cap_fragment + "\n" + "is withdrawn:" in target
        and "no categorical fence is claimed" in target
    )


def window_ok(target: str) -> bool:
    return (
        "every\nfiring index in the window "
        "`(log₂(M·h_1 − 1), K_0(γ,h))`, `h_1 = H*_w(2)`"
        in target
        and "nonempty only if `M·h_1 < 2^{K_0} + 1`" in target
        and "the summary form `M < 2^{K_0}+1` is the\n"
        "`h_1 ≥ 1` relaxation of this" in target
    )


def partition_ok(target: str) -> bool:
    return (
        "**(B1) The exact partition (unconditional, a dichotomy of the"
        in target
        and "`𝒞 = 𝒞_fire ⊔ 𝒞_res`" in target
        and "This is the ONLY exact partition the fence supplies" in target
        and "overlapping SUFFICIENT subsets of `𝒞_fire`" in target
        and "they do not partition `𝒞`" in target
    )


def conditionality_ok(target: str) -> bool:
    return (
        "every exclusion statement is\n"
        "CONDITIONAL on the filed exclusion law's own tier-0 rung"
        in target
        and "Labels: tier 0\n"
        "throughout; every cell's warrant carries its conditionality inline."
        in target
        and "The\n"
        "exclusion-law carrier" in target
        and "no cell asserts their\ncontent at a tier" in target
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    target, source = archived_pages(root)

    checks = [
        ("carrier scope is exactly W-star plus D-in-Pi", carrier_scope_ok(target, source)),
        ("withdrawn every-K CAP occurs only as a withdrawal", withdrawal_ok(target)),
        ("corrected firing window and h1 relaxation are exact", window_ok(target)),
        ("B1 alone is a partition; named cells explicitly overlap", partition_ok(target)),
        ("tier-0 candidate conditionality is explicit", conditionality_ok(target)),
    ]

    # Mutation audit: each named bad surface must be rejected by the same
    # predicate that checks the archived bytes.
    bad_scope = target.replace(
        "covers `W★` and the schedule family `𝒲` (`D ∈ Π`)",
        "covers `W★`, `𝒲`, and every `M⁺` schedule",
    )
    bad_cap = target.replace("is withdrawn:", "holds:")
    bad_window = target.replace(
        "`(log₂(M·h_1 − 1), K_0(γ,h))`",
        "`(0, K_0(γ,h))`",
    )
    bad_partition = target.replace(
        "overlapping SUFFICIENT subsets of `𝒞_fire`",
        "a disjoint partition of `𝒞_fire`",
    )
    bad_conditionality = target.replace(
        "CONDITIONAL on the filed exclusion law's own tier-0 rung",
        "unconditional",
    )
    mutations = [
        ("scope broadened to M-plus", not carrier_scope_ok(bad_scope, source)),
        ("withdrawal changed to a live CAP assertion", not withdrawal_ok(bad_cap)),
        ("sharp lower endpoint deleted", not window_ok(bad_window)),
        ("overlapping cells changed into a partition", not partition_ok(bad_partition)),
        ("candidate conditionality deleted", not conditionality_ok(bad_conditionality)),
    ]

    failures: list[str] = []
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
        if not ok:
            failures.append(name)
    for name, fired in mutations:
        print(("PASS " if fired else "FAIL ") + "MUTATION " + name)
        if not fired:
            failures.append("mutation: " + name)

    print(
        "FAILING_INPUTS: broaden carrier to all M+; change 'withdrawn' to "
        "'holds'; delete log2(M*h1-1); call named cells a partition; delete "
        "tier-0 conditionality"
    )
    print(f"CHECKS={len(checks)} MUTATIONS={len(mutations)} FAILURES={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
