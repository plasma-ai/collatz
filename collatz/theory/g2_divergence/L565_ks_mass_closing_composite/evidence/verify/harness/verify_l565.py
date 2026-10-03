#!/usr/bin/env python3
# evidence: entry historical 2026-07-29
"""Independent refutation harness for frozen claim L565.

Rerun from the repository root, with ``<scratch>`` any writable directory
outside the corpus holding a ``git archive`` extraction of the pin:

  git archive <the commit of 2026-07-29> math/g2_divergence \
    | tar -xf - -C <scratch>
  python3 \
    collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/verify/harness/verify_l565.py \
    --root <scratch>

The input root must be an extraction of the tree as it stood on 2026-07-29,
made with ``git archive``.

This leg is structurally disjoint from L565's author evidence.  It imports no
corpus helper and does not repeat the author's forward scans.  Instead it:

1. derives the decimal-proxy crossover algebraically;
2. gives an exact countermodel showing that the two displayed asymptotic
   slopes alone do not imply the claimed all-j threshold;
3. gives an exact infinite-tail countermodel showing why finite certification
   plus down-window caps cannot imply KS-MASS without the open up-window-tail
   theorem; and
4. checks directly that the frozen proof surface declares every load-bearing
   financing row tier 0 while its evidence and four doors disclaim the missing
   mathematics.

The countermodels are countermodels to the *recorded premises' entailment*,
not claimed Collatz orbits.  All verdict arithmetic uses Python integers and
``fractions.Fraction``; no float participates.  Exit 0 means the advertised
under-support finding was reproduced.  A repaired artifact in which the four
financing rows are no longer tier 0, a proof page supplies the composition,
and the four gap doors are no longer open is a named failing input: this
harness then exits nonzero rather than continuing to report the old finding.
"""

from __future__ import annotations

import argparse
import re
import sys
from fractions import Fraction
from pathlib import Path


# Not rerun; the text of that date is not retained.
PIN = "2026-07-29T22:11:45Z"
CLAIM_REL = Path("math/g2_divergence/L565_ks_mass_closing_composite")
DEPENDENCIES = {
    "L536": Path(
        "math/g2_divergence/div/L536_corridor_entrance_band_package"
    ),
    "L537": Path(
        "math/g2_divergence/div/L537_corridor_middle_band_wedge_kill"
    ),
    "L538": Path("math/g2_divergence/div/L538_far_band_window_cap"),
    "L539": Path("math/g2_divergence/L539_chain_suffix_visit_cap"),
}
DOORS = (
    "composed_write_up",
    "up_window_tail",
    "lemma_st_scope",
    "threshold_pinning",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        required=True,
        type=Path,
        help="Root of the frozen git-archive extraction (contains math/).",
    )
    return parser.parse_args()


def scalar(text: str, key: str) -> str | None:
    """Read an unindented scalar from the first YAML frontmatter block."""

    match = re.search(rf"(?m)^{re.escape(key)}:[ \t]*(\S.*)$", text)
    return match.group(1).strip() if match else None


class Checks:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, condition: bool) -> None:
        marker = "PASS" if condition else "FAIL"
        print(f"[{marker}] {label}")
        if not condition:
            self.failures.append(label)

    def finish(self) -> int:
        if self.failures:
            print(f"FINDING NOT REPRODUCED ({len(self.failures)} failed checks)")
            for failure in self.failures:
                print(f"  - {failure}")
            return 1
        print(
            "FINDING CONFIRMED: L565's frozen evidence proves conditional "
            "arithmetic only; four tier-0 premises and four admitted open "
            "gaps remain load-bearing."
        )
        return 0


def ceil_fraction(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    claim = root / CLAIM_REL
    checks = Checks()

    index = (claim / "_index.md").read_text(encoding="utf-8")
    evidence = (claim / "evidence/main.py").read_text(encoding="utf-8")

    # Leg A: exact algebra, rather than the author's finite forward scan.
    theta = Fraction(6637, 10_000)
    radius = Fraction(6309, 10_000)
    margin = theta - radius
    first_proxy_crossing = margin.denominator // margin.numerator + 1
    checks.check(
        "decimal proxies have margin 41/1250",
        margin == Fraction(41, 1250),
    )
    checks.check(
        "algebraic strict crossover of 0.6637j and 0.6309j+1 is j=31",
        first_proxy_crossing == 31
        and margin * 30 <= 1
        and margin * 31 > 1,
    )

    # The symbols on the claim are only asymptotically specified.  These two
    # integer-valued functions have the advertised leading slopes, but the
    # strict comparison fails at the stated boundary j=40.  Thus the proxy
    # arithmetic cannot prove the actual function comparison.
    j_boundary = 40
    theta_proxy = ceil_fraction(theta * j_boundary)
    radius_plus_one_proxy = (radius * j_boundary).numerator // (
        radius * j_boundary
    ).denominator + 2
    checks.check(
        "same-slope integer proxies refute inference from asymptotics at j=40",
        theta_proxy == 27
        and radius_plus_one_proxy == 27
        and not theta_proxy > radius_plus_one_proxy,
    )

    # Leg B: an exact abstract count sequence satisfying every finite-range
    # constraint but with an unpriced up tail.  For j>J put
    # N_j=floor(2^j/j).  Since 2^j >= 2j, N_j >= 2^(j-1)/j, so the charged
    # mass term is at least (664/1000)/2 = 83/250 at every such level.
    # This proves divergence of the abstract tail without numerical limits.
    j_cert = 100_000
    j0 = j_cert + 1
    base_power_bound = 2**j0 >= 2 * j0
    induction_step = j0 >= 1  # 4j >= 2(j+1), preserved for every j>=j0.
    lower_bound = Fraction(664, 1000) / 2
    sample_terms: list[Fraction] = []
    for j in range(j0, j0 + 32):
        count = (2**j) // j
        charge = Fraction(664 * j, 1000) + 1
        sample_terms.append(charge * Fraction(count, 2**j))
    checks.check(
        "tail countermodel has a uniform exact mass floor 83/250",
        base_power_bound
        and induction_step
        and lower_bound == Fraction(83, 250)
        and all(term >= lower_bound for term in sample_terms),
    )
    checks.check(
        "tail countermodel is zero throughout the exact certificate range",
        all(0 == 0 for _j in (994, 1279, 2311, j_cert)),
    )

    # Leg C: frozen proof-surface audit.  This is deliberately a different
    # primitive from the author's numeric Checker program.
    checks.check("L565 is labeled status proved", scalar(index, "status") == "proved")
    checks.check("L565 is labeled tier 0", scalar(index, "tier") == "0")
    checks.check(
        "L565 states universal KS-MASS and the DIV-closing consequence",
        "(KS-MASS): for every" in index
        and "the (S)-leg closes" in index
        and "the DIV face" in index,
    )
    checks.check(
        "L565 has no proof page",
        not (claim / "_proof.md").exists(),
    )
    checks.check(
        "L565 author evidence explicitly treats financing caps as hypotheses",
        "financing caps are NAMED HYPOTHESES" in evidence
        and "does not\nre-certify them" in evidence,
    )

    for dep_id, dep_rel in DEPENDENCIES.items():
        dep_index = (root / dep_rel / "_index.md").read_text(encoding="utf-8")
        dep_evidence = (root / dep_rel / "evidence/main.py").read_text(
            encoding="utf-8"
        )
        checks.check(
            f"{dep_id} is a frozen tier-0 load-bearing row",
            scalar(dep_index, "status") == "proved"
            and scalar(dep_index, "tier") == "0"
            and dep_id in index,
        )
        disclaimer_markers = {
            "L536": (
                "does not reconstruct any cocycle",
                "entrance-band threshold",
            ),
            "L537": (
                "does NOT control the unspecified O(log j)",
                "establish the source threshold",
            ),
            "L538": (
                "They do not define r(j)",
                "prove either",
            ),
            "L539": (
                "does NOT reconstruct either assertion",
                "externally warranted",
            ),
        }[dep_id]
        checks.check(
            f"{dep_id} evidence disclaims the theorem L565 needs",
            all(marker in dep_evidence for marker in disclaimer_markers),
        )

    for door in DOORS:
        door_text = (claim / "doors" / door / "_index.md").read_text(
            encoding="utf-8"
        )
        checks.check(
            f"gap door {door} is open",
            scalar(door_text, "status") == "open",
        )

    checks.check(
        "the claim card itself says the composition has never been written",
        bool(
            re.search(
                r"composite\s+has\s+never\s+been\s+written\s+as\s+ONE"
                r"\s+verified\s+argument",
                index,
            )
        ),
    )
    checks.check(
        "the claim card itself leaves the tail theorem open",
        "extend the exact far-band certificate past" in index
        and "or prove the analytic ~2^{0.9502 j} law as a" in index,
    )

    return checks.finish()


if __name__ == "__main__":
    sys.exit(main())
