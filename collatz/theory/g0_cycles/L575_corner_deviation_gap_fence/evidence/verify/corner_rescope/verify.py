#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Fresh exact-arithmetic adversarial harness for frozen L575.

The first, second, fourth, and fifth legs are verifier-authored and import no
claim code.  The third leg alone executes the frozen author's evidence, solely
to audit its reproducibility note.

Run from the repository root:

    python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/verify.py \
      --repo-root .
    python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/verify.py \
      --repo-root . --controls
"""

from __future__ import annotations

import argparse
import io
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path, PurePosixPath
from typing import Callable


# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T13:18:49Z"
CLAIM_PATH = "math/g0_cycles/L575_corner_deviation_gap_fence"

FLOOR_T = 11_235_001_691_093_021_257_301
XSTAR = 17_233_559_145_553_948_757_361


class CheckFailure(AssertionError):
    """A load-bearing check rejected its input."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def endpoint_leg(expected_threshold: int = 139) -> str:
    """Re-derive the exact G2 threshold from opposite bracket endpoints."""

    # For J=2, (G2) is just
    #   2(2/3)^s < 1/(100T), equivalently 200*T*2^s < 3^s.
    # Since FLOOR_T < T < FLOOR_T+1, failure at the lower endpoint proves
    # failure for the real T, while success at the upper endpoint proves
    # success for the real T.
    margin_138_lower = 3**138 - 200 * FLOOR_T * 2**138
    margin_139_upper = 3**139 - 200 * (FLOOR_T + 1) * 2**139
    require(
        margin_138_lower <= 0,
        "s_2=138 unexpectedly satisfies G2 even at the lower bracket endpoint",
    )
    require(
        margin_139_upper > 0,
        "s_2=139 unexpectedly fails G2 at the upper bracket endpoint",
    )
    actual_threshold = 139
    require(
        actual_threshold == expected_threshold,
        f"claimed threshold {expected_threshold}, exact threshold {actual_threshold}",
    )
    return (
        "J=2 leaves one G2 term; "
        f"margin(138,T_floor)={margin_138_lower}; "
        f"margin(139,T_floor+1)={margin_139_upper}; threshold=139"
    )


def strict_guard_leg(use_stale_shift: bool = False) -> str:
    """Audit the exact strict-bound violation predicate at the planted tuple."""

    n, s, m, x = 3, 3, 1, 9
    lhs = x * 2 ** (s + m)
    exact_rhs = 3**s * (n + 2**m)
    stale_rhs = exact_rhs + 2 ** (s + m)
    selected_rhs = stale_rhs if use_stale_shift else exact_rhs

    detected_violation = lhs >= selected_rhs
    require(
        detected_violation,
        "selected predicate missed the planted violation "
        f"(lhs={lhs}, selected_rhs={selected_rhs})",
    )
    require((lhs, exact_rhs, stale_rhs) == (144, 135, 151), "regression changed")
    require(lhs >= exact_rhs and lhs < stale_rhs, "strict/stale separation vanished")
    return (
        "(n,s,m,x)=(3,3,1,9): lhs=144, exact rhs=135, stale rhs=151; "
        "the exact lhs>=rhs predicate detects the violation"
    )


def safe_extract_claim(tar_bytes: bytes, destination: Path) -> None:
    """Extract only ordinary files below CLAIM_PATH from a trusted Git archive."""

    claim_root = PurePosixPath(CLAIM_PATH)
    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as archive:
        for member in archive.getmembers():
            path = PurePosixPath(member.name)
            require(
                not path.is_absolute() and ".." not in path.parts,
                f"unsafe archive member {member.name}",
            )
            require(
                path == claim_root
                or claim_root in path.parents
                or path in claim_root.parents,
                f"archive member outside claim tree: {member.name}",
            )
            target = destination.joinpath(*path.parts)
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
            elif member.isfile():
                source = archive.extractfile(member)
                require(source is not None, f"unreadable archive member {member.name}")
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read())
            else:
                raise CheckFailure(f"non-regular archive member {member.name}")


def run_author_evidence(repo_root: Path) -> tuple[int, str]:
    """Run only the frozen primary evidence entry point."""

    archived = subprocess.run(
        ["git", "archive", "--format=tar", PIN, CLAIM_PATH],
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(
        archived.returncode == 0,
        "git archive failed: "
        + archived.stderr.decode("utf-8", errors="replace").strip(),
    )
    with tempfile.TemporaryDirectory(prefix="l575_independent_author_") as temp:
        extraction = Path(temp)
        safe_extract_claim(archived.stdout, extraction)
        evidence = extraction / CLAIM_PATH / "evidence"
        completed = subprocess.run(
            [sys.executable, "main.py"],
            cwd=evidence,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            check=False,
        )
        return completed.returncode, completed.stdout.rstrip()


def validate_author_output(
    returncode: int, output: str, expected_pass_rows: int = 28
) -> str:
    """Make the advertised PASS-row count exit-determining."""

    pass_rows = [line for line in output.splitlines() if line.startswith("PASS  ")]
    require(returncode == 0, f"author evidence exited {returncode}\n{output}")
    require(
        "L575 EVIDENCE: ALL LEGS PASS" in output,
        "author all-legs marker is absent",
    )
    require(
        len(pass_rows) == expected_pass_rows,
        f"author evidence printed {len(pass_rows)} PASS rows, "
        f"not {expected_pass_rows}",
    )
    return f"author evidence exit 0 with exactly {len(pass_rows)} PASS rows"


def odd_count(low: int, high: int) -> int:
    """Number of odd integers in the inclusive nonnegative interval."""

    if high < low:
        return 0
    return (high + 1) // 2 - low // 2


def exact_v2_class_count(y_low: int, y_high: int, exponent: int) -> int:
    """Count y in [y_low,y_high] with v_2(y)=exponent."""

    scale = 2**exponent
    multiplier_low = (y_low + scale - 1) // scale
    multiplier_high = y_high // scale
    return odd_count(multiplier_low, multiplier_high)


def window_floor_leg(use_window_floor: bool = True, expected_cap: int = 72) -> str:
    """Compute the largest possible v_2(n+1) by dyadic-class intersection."""

    # t_0 < n <= X* and n integral gives t_0+2 <= y=n+1 <= X*+1.
    y_low = FLOOR_T + 2 if use_window_floor else 2
    y_high = XSTAR + 1
    require(2**73 < FLOOR_T < XSTAR < 2**74, "sub-octave ordering changed")

    occupied = [
        exponent
        for exponent in range(128, 0, -1)
        if exact_v2_class_count(y_low, y_high, exponent)
    ]
    require(occupied, "no dyadic class meets the candidate interval")
    actual_cap = occupied[0]
    require(
        actual_cap == expected_cap,
        f"expected s_1 cap {expected_cap}, interval gives {actual_cap}",
    )

    scale_72 = 2**72
    low_u = (y_low + scale_72 - 1) // scale_72
    high_u = y_high // scale_72
    odd_u_72 = [u for u in range(low_u, high_u + 1) if u % 2 == 1]
    require(odd_u_72 == [3], f"v_2=72 multipliers changed: {odd_u_72}")
    pinned_n = 3 * scale_72 - 1
    require(FLOOR_T < pinned_n <= XSTAR, "pinned equality integer left window")
    require(
        exact_v2_class_count(FLOOR_T + 2, XSTAR + 1, 73) == 0,
        "v_2=73 class unexpectedly meets the true window",
    )

    no_floor_witness = 2**73 - 1
    require(
        no_floor_witness <= XSTAR and no_floor_witness < FLOOR_T,
        "no-floor witness no longer separates the hypotheses",
    )
    return (
        f"true y-window [{FLOOR_T + 2},{XSTAR + 1}] has max v_2=72; "
        f"v_2=72 pins n={pinned_n}; without t_0<n, "
        f"n=2^73-1={no_floor_witness} is admissible under the ceiling"
    )


def last_true_by_bisection(
    predicate: Callable[[int], bool], low_true: int, high_false: int
) -> int:
    """Largest integer satisfying a monotone predicate, by exact bisection."""

    require(predicate(low_true), f"lower bisection endpoint {low_true} is false")
    require(not predicate(high_false), f"upper endpoint {high_false} is true")
    low, high = low_true, high_false
    while high - low > 1:
        middle = (low + high) // 2
        if predicate(middle):
            low = middle
        else:
            high = middle
    return low


def s2_cap_bisection(t: int, x_ceiling: int) -> int:
    rhs = 3**t * (x_ceiling + 1) + 2**t
    return last_true_by_bisection(
        lambda s2: 2 ** (s2 + 1) <= rhs,
        low_true=0,
        high_false=512,
    )


def h_cap_bisection(r: int, x_ceiling: int) -> int:
    # At m=2 and s_2=r, s_3=r+h.  The necessary comparison is strict.
    rhs = 3**r * (x_ceiling + 4) + 2 ** (r + 2)
    return last_true_by_bisection(
        lambda h: 2 ** (r + h + 2) < rhs,
        low_true=0,
        high_false=512,
    )


EXPECTED_SIGNATURE = (114, 26, 186, 72, 49, 138, 114, 2397, 328_389)


def core_signature(x_ceiling: int) -> tuple[int, ...]:
    """Recompute every headline cap by descending enumeration + bisection."""

    cap_26, at_26 = max(
        (s2_cap_bisection(t, x_ceiling), t) for t in range(26, 1, -1)
    )
    cap_72, at_72 = max(
        (s2_cap_bisection(t, x_ceiling), t) for t in range(72, 0, -1)
    )
    threshold_150 = next(
        t for t in range(1, 73) if s2_cap_bisection(t, x_ceiling) >= 150
    )
    h_cap, at_r = max(
        (h_cap_bisection(r, x_ceiling), r) for r in range(114, 15, -1)
    )
    pairs = {
        (t, r)
        for t in range(26, 1, -1)
        for r in range(114, max(16, t + 2) - 1, -1)
    }
    triples = {(t, r, h) for (t, r) in pairs for h in range(2, 139)}
    return (
        cap_26,
        at_26,
        cap_72,
        at_72,
        threshold_150,
        h_cap,
        at_r,
        len(pairs),
        len(triples),
    )


def core_caps_leg(
    x_ceiling: int = XSTAR,
    expected_signature: tuple[int, ...] = EXPECTED_SIGNATURE,
) -> str:
    """Independent reverse-enumeration/bisection reproduction of the core."""

    signature = core_signature(x_ceiling)
    require(
        signature == expected_signature,
        f"core signature {signature} != expected {expected_signature}",
    )
    require(
        s2_cap_bisection(48, x_ceiling) < 150
        <= s2_cap_bisection(49, x_ceiling),
        "s_2=150 boundary no longer occurs between t=48 and t=49",
    )
    require(
        h_cap_bisection(113, x_ceiling) == 137
        and h_cap_bisection(114, x_ceiling) == 138,
        "comb boundary no longer changes at r=114",
    )
    return (
        "reverse parameter enumeration + exact exponent bisection gives "
        "(s2<=114@t26, s2<=186@t72, first 150 at t49, "
        "h<=138@r114, 2397 pairs, 328389 triples)"
    )


def expect_control_flip(name: str, action: Callable[[], object]) -> bool:
    try:
        action()
    except CheckFailure as error:
        print(f"CONTROL FLIPPED {name}: {error}")
        return True
    except Exception as error:
        print(
            f"CONTROL ERROR {name}: unexpected {type(error).__name__}: {error}"
        )
        return False
    print(f"CONTROL DECORATIVE {name}: mutated leg still passed")
    return False


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        required=True,
        type=Path,
        help="repository containing the pinned Git object",
    )
    parser.add_argument(
        "--controls",
        action="store_true",
        help="also demonstrate one verdict-flipping mutation per leg",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = args.repo_root.resolve()
    require((repo_root / ".git").exists(), f"not a worktree root: {repo_root}")

    print(f"L575 INDEPENDENT HARNESS pin={PIN}")
    print("ARITHMETIC independent legs: exact Python integers; no float verdicts")
    print(f"REPOSITORY {repo_root}")

    real_results: list[bool] = []

    def run(name: str, action: Callable[[], str]) -> None:
        try:
            detail = action()
        except Exception as error:
            real_results.append(False)
            print(f"FAIL {name}: {type(error).__name__}: {error}")
        else:
            real_results.append(True)
            print(f"PASS {name}: {detail}")

    run("leg1_exact_g2_endpoints", endpoint_leg)
    run("leg2_strict_guard_regression", strict_guard_leg)

    author_returncode, author_output = run_author_evidence(repo_root)
    print("AUTHOR EVIDENCE OUTPUT BEGIN")
    print(author_output)
    print("AUTHOR EVIDENCE OUTPUT END")
    run(
        "leg3_frozen_author_reproducibility",
        lambda: validate_author_output(author_returncode, author_output),
    )

    run("leg4_window_floor_cap", window_floor_leg)
    run("leg5_reverse_bisection_core", core_caps_leg)

    if not all(real_results):
        print("L575 INDEPENDENT HARNESS: REAL-LEG FAILURE")
        return 1

    if args.controls:
        tampered_lines = author_output.splitlines()
        first_pass = next(
            index
            for index, line in enumerate(tampered_lines)
            if line.startswith("PASS  ")
        )
        tampered_lines[first_pass] = tampered_lines[first_pass].replace(
            "PASS  ", "TAMPER  ", 1
        )
        tampered_output = "\n".join(tampered_lines)

        controls = [
            expect_control_flip(
                "leg1_threshold_140",
                lambda: endpoint_leg(expected_threshold=140),
            ),
            expect_control_flip(
                "leg2_reinstate_stale_shift",
                lambda: strict_guard_leg(use_stale_shift=True),
            ),
            expect_control_flip(
                "leg3_tamper_one_PASS_row",
                lambda: validate_author_output(author_returncode, tampered_output),
            ),
            expect_control_flip(
                "leg4_remove_window_floor",
                lambda: window_floor_leg(
                    use_window_floor=False, expected_cap=72
                ),
            ),
            expect_control_flip(
                "leg5_halve_XSTAR",
                lambda: core_caps_leg(
                    x_ceiling=XSTAR // 2,
                    expected_signature=EXPECTED_SIGNATURE,
                ),
            ),
        ]
        if not all(controls):
            print("L575 INDEPENDENT HARNESS: DECORATIVE/ERRORED CONTROL")
            return 1
        print("L575 INDEPENDENT HARNESS: ALL FIVE PLANTED CONTROLS FLIPPED")

    print("L575 INDEPENDENT HARNESS: ALL FIVE REAL LEGS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
