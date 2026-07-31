#!/usr/bin/env python3
"""Independent, exact lot-7 remint/pair audit.

This program deliberately does not import any frozen evidence module.  It
reconstructs the small-rung word arithmetic with integer power comparisons,
exhausts a separate finite pigeonhole model, and audits the pinned text as
data.  Exit 0 means that the advertised surviving arithmetic checks passed
*and* the pinned presentation defects were reproduced.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import math
import re
from pathlib import Path


def die(message: str) -> "NoReturn":
    print(f"FAIL {message}")
    raise SystemExit(1)


def field(text: str, key: str) -> str:
    match = re.search(rf"(?m)^{re.escape(key)}: ([^\n]+)$", text)
    if not match:
        die(f"missing frontmatter field {key}")
    return match.group(1).strip()


def depends(text: str) -> list[str]:
    match = re.search(r"(?ms)^depends_on:\n((?:  - L[0-9]+\n)+)", text)
    if not match:
        die("missing depends_on block")
    return re.findall(r"L[0-9]+", match.group(1))


def e(n: int) -> int:
    """floor(n/log_2(3)), decided by exact integer comparison."""
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if 3**mid <= 2**n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def w(n: int) -> int:
    return e(n + 1) - e(n)


def c(h: int, q: int, n: int) -> int:
    return (2 * q * (n + 1) - 1) // (2 * h) - (
        2 * q * n - 1
    ) // (2 * h)


def validate_rung(h: int, q: int, hp: int, qp: int) -> None:
    if not (3**q > 2**h and 3**qp < 2**hp):
        die(f"rung-side failure {(h, q, hp, qp)}")
    if abs(h * qp - hp * q) != 1:
        die(f"determinant failure {(h, q, hp, qp)}")


def longest_clean_run(length: int, defects: tuple[int, ...]) -> int:
    cuts = (-1,) + defects + (length,)
    return max(cuts[i + 1] - cuts[i] - 1 for i in range(len(cuts) - 1))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--l583", type=Path, required=True)
    parser.add_argument("--l584", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--require-correct-runner-identity", action="store_true")
    parser.add_argument("--accept-sampled-as-complete", action="store_true")
    parser.add_argument("--require-repaired-window-leg", action="store_true")
    parser.add_argument("--accept-omitted-l346", action="store_true")
    args = parser.parse_args()

    p583 = args.l583.read_text()
    p584 = args.l584.read_text()
    main_py = (args.evidence / "main.py").read_text()
    defect_py = (args.evidence / "defect_tolerant.py").read_text()
    intercept_py = (args.evidence / "intercept_uniform.py").read_text()
    ceiling_py = (args.evidence / "ceiling_exact_points.py").read_text()
    ledger = args.ledger.read_text()

    id583, id584 = field(p583, "id"), field(p584, "id")
    status583, status584 = field(p583, "status"), field(p584, "status")
    tier583, tier584 = field(p583, "tier"), field(p584, "tier")
    if (id583, id584, status583, status584, tier583, tier584) != (
        "L583",
        "L584",
        "proved",
        "refuted",
        "0",
        "0",
    ):
        die("pair frontmatter boundary drift")
    h583 = hashlib.sha256(p583.encode()).hexdigest()
    h584 = hashlib.sha256(p584.encode()).hexdigest()
    if h583 == h584:
        die("pair pages have identical bytes")
    if not re.search(r"(?m)^\| L583 \|.*\| proved \| 0 \|", ledger):
        die("pinned ledger lacks live proved tier-0 L583 row")
    if not re.search(r"(?m)^\| L584 \|.*\| refuted \| 0 \|", ledger):
        die("pinned ledger lacks live refuted tier-0 L584 row")
    print(
        "PAIR_BOUNDARY "
        f"ids={id583},{id584} status={status583},{status584} "
        f"tier={tier583},{tier584} sha_prefix={h583[:12]},{h584[:12]}"
    )

    rungs = [
        (3, 2, 8, 5),
        (19, 12, 65, 41),
        (84, 53, 485, 306),
        (1054, 665, 24727, 15601),
    ]
    plateau_letters = 0
    cell_checks = 0
    for h, q, hp, qp in rungs:
        validate_rung(h, q, hp, qp)
        nmax = h + hp - 2
        if w(0) != 0 or c(h, q, 0) != 1:
            die(f"plateau origin failure {(h, q)}")
        for n in range(1, nmax + 1):
            if w(n) != c(h, q, n):
                die(f"plateau mismatch {(h, q)} n={n}")
            plateau_letters += 1
        if w(nmax + 1) == c(h, q, nmax + 1):
            die(f"plateau endpoint did not disagree {(h, q)}")
        d = 3**q - 2**h
        if not (qp * d < 2**h and 2000 * qp * d > 693 * 2**h):
            die(f"conductor sandwich finite certificate {(h, q)}")
        if hp >= 8:
            m = qp * (2 ** (hp - 2) - 2 * q)
            bsafe = (m - 1).bit_length() - 1
            if not (m > 1 and bsafe >= hp - 2):
                die(f"B_safe lower bound {(h, q)}")
            if not (d * 2**bsafe + q * 3**q < 2**nmax):
                die(f"conservative Theorem C cell {(h, q)}")
            cell_checks += 1
    print(
        "INDEPENDENT_INTEGER_CORE "
        f"rungs={len(rungs)} plateau_letters={plateau_letters} "
        f"cell_checks={cell_checks} method=power_comparison"
    )

    exhaustive = 0
    for lam in range(1, 7):
        for d in range(4):
            length = (d + 1) * lam
            for defects in itertools.combinations(range(length), d):
                exhaustive += 1
                if longest_clean_run(length, defects) < lam:
                    die(
                        "pigeonhole counterexample "
                        f"Lambda={lam} d={d} defects={defects}"
                    )
    print(
        "DISJOINT_PIGEONHOLE_EXHAUST "
        f"Lambda=1..6 d=0..3 placements={exhaustive}"
    )

    lam = 2105
    total_claimed_domain = 3 * sum(
        math.comb((d + 1) * lam, d) for d in (0, 1, 3, 10)
    )
    sampled = 3 * 4
    if "random.sample(range(L), d)" not in defect_py:
        die("frozen sampling line not found")
    print(
        "FROZEN_COVERAGE_COUNTEREXAMPLE "
        f"sampled_configurations={sampled} "
        f"advertised_domain_placements={total_claimed_domain}"
    )

    stale_identity = (
        "Evidence battery for L584" in main_py
        and 'print("all L584 legs passed")' in main_py
    )
    repaired_window_untested = (
        "occ_bound + N" in intercept_py
        and "stretch length needed" in intercept_py
    )
    ceiling_has_no_gate = (
        "match: shifted" in ceiling_py
        and "SystemExit" not in ceiling_py
        and "assert " not in ceiling_py
    )
    omitted_l346 = (
        "L346" in p583
        and "L346" not in depends(p583)
    )
    if not all(
        (stale_identity, repaired_window_untested, ceiling_has_no_gate, omitted_l346)
    ):
        die(
            "expected pinned defects absent "
            f"{stale_identity=} {repaired_window_untested=} "
            f"{ceiling_has_no_gate=} {omitted_l346=}"
        )
    print(
        "PINNED_PRESENTATION_DEFECTS "
        "stale_runner_identity=1 sampled_not_complete=1 "
        "repaired_Lambda_leg_absent=1 ceiling_match_not_gated=1 "
        "L346_omitted_from_depends=1"
    )

    if args.require_correct_runner_identity and stale_identity:
        die("RED runner still names L584")
    if args.accept_sampled_as_complete and sampled != total_claimed_domain:
        die(
            "RED one random placement per cell is not complete enumeration "
            f"{sampled}!={total_claimed_domain}"
        )
    if args.require_repaired_window_leg and repaired_window_untested:
        die("RED frozen composition still prices occ_bound+N, not Lambda")
    if args.accept_omitted_l346 and omitted_l346:
        die("RED Theorem U consumes L346 but frontmatter omits it")

    print(
        "RED_INPUTS identity=--require-correct-runner-identity "
        "coverage=--accept-sampled-as-complete "
        "window=--require-repaired-window-leg "
        "dependency=--accept-omitted-l346"
    )
    print("LOT7_INDEPENDENT_CORE_PASS_PINNED_PAIR_REFUTED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
