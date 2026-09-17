#!/usr/bin/env python3
"""Independent adversarial harness for frozen claim L575.

The four mathematical legs below use only Python integers and independently
implemented odd-Syracuse simulation.  They do not import or call either author
utility.  The fifth, explicitly separate leg extracts and reruns the author's
evidence from the pinned Git commit as a reproducibility check.

Run from the repository root:

    python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/main.py
    python3 collatz/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/main.py --controls

The second command first runs every real leg and then demonstrates one planted
input mutation per leg that makes that leg reject.  An expected rejection is
printed as ``CONTROL FLIPPED`` and is success for control mode.
"""

from __future__ import annotations

import argparse
import io
import random
import subprocess
import sys
import tarfile
import tempfile
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Callable


PIN = "cc80536bce517002b68f5ef7319a0ccdbaa940da"
CLAIM_PATH = "math/g0_cycles/L575_corner_deviation_gap_fence"

CORNER_K = 205_632_218_873_398_596_256
CORNER_A = 325_919_355_854_421_968_365
X_STAR = 17_233_559_145_553_948_757_361


class CheckFailure(AssertionError):
    """A mathematical or reproducibility check failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def v2(value: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""

    if value == 0:
        raise ValueError("v2(0) is undefined")
    value = abs(value)
    return (value & -value).bit_length() - 1


def odd_step(value: int) -> tuple[int, int]:
    """One exact odd-Syracuse step, returning (successor, letter)."""

    require(value > 0 and value % 2 == 1, f"not a positive odd value: {value}")
    numerator = 3 * value + 1
    letter = v2(numerator)
    return numerator >> letter, letter


@dataclass(frozen=True)
class OrbitProfile:
    start: int
    # states[i] is x_{i+1}; letters[i] maps states[i] to states[i+1].
    states: tuple[int, ...]
    letters: tuple[int, ...]
    # One-based word positions at which a_i >= 2.
    deviations: tuple[int, ...]


def orbit_profile(
    start: int, *, deviation_target: int = 11, step_cap: int = 2048
) -> OrbitProfile:
    """Generate a bounded profile and fail loudly on cap exhaustion."""

    states = [start]
    letters: list[int] = []
    deviations: list[int] = []
    value = start
    for position in range(1, step_cap + 1):
        successor, letter = odd_step(value)
        letters.append(letter)
        states.append(successor)
        if letter >= 2:
            deviations.append(position)
            if len(deviations) >= deviation_target:
                return OrbitProfile(
                    start,
                    tuple(states),
                    tuple(letters),
                    tuple(deviations),
                )
        value = successor
    raise CheckFailure(
        f"orbit profile exhausted step_cap={step_cap} for start={start}"
    )


def sample_starts() -> tuple[int, ...]:
    """A deterministic mix of exhaustive, long-run, and random odd starts."""

    values = set(range(1, 4096, 2))
    values.update((1 << exponent) - 1 for exponent in range(2, 97))
    rng = random.Random(0x575C0FFEE)
    values.update(rng.getrandbits(80) | 1 for _ in range(2048))
    return tuple(sorted(values))


def check_profile(profile: OrbitProfile) -> int:
    """Check all orbit-law clauses on one independently simulated profile."""

    states = profile.states
    letters = profile.letters

    # Local form of the v_2(x+1) induction, at every generated transition.
    for index, letter in enumerate(letters):
        current = states[index]
        successor = states[index + 1]
        k = v2(current + 1)
        require(
            (letter == 1) == (current % 4 == 3),
            f"letter congruence failed at x={current}, a={letter}",
        )
        if k >= 2:
            require(letter == 1, f"run did not continue at x={current}, k={k}")
            require(
                v2(successor + 1) == k - 1,
                f"run valuation did not decrease at x={current}, k={k}",
            )
        else:
            require(letter >= 2, f"deviation missing at x={current}, k=1")

    deviations = profile.deviations
    require(
        deviations[0] == v2(profile.start + 1),
        f"s1 law failed for n={profile.start}",
    )
    for left, right in zip(deviations, deviations[1:]):
        x_after_left = states[left]
        gap = right - left
        require(
            gap == v2(x_after_left + 1),
            f"gap law failed for n={profile.start}, s={left}",
        )
        require(
            (1 << gap) <= x_after_left + 1,
            f"gap cap failed for n={profile.start}, s={left}",
        )

    # Exact first carry, with d = a_t - 1 at the first deviation.
    t = deviations[0]
    d = letters[t - 1] - 1
    x_after_first = states[t]
    numerator = pow(3, t) * (profile.start + 1) - (1 << t)
    require(d >= 1, f"first deviation has no excess for n={profile.start}")
    require(
        x_after_first * (1 << (t + d)) == numerator,
        f"first-carry identity failed for n={profile.start}, t={t}",
    )

    # Closed-form element bound and the derived gap cap at eight cuts.
    for m, s in enumerate(deviations[:8], start=1):
        x_after_cut = states[s]
        require(
            x_after_cut * (1 << (s + m))
            < pow(3, s) * (profile.start + (1 << m)),
            f"element bound failed for n={profile.start}, m={m}, s={s}",
        )
    return len(letters)


def leg_orbit_laws(with_control: bool) -> str:
    starts = sample_starts()
    transition_count = sum(check_profile(orbit_profile(start)) for start in starts)

    if with_control:
        # Removing +2^m gives a false putative bound.  The fixed point reached
        # from n=3 supplies an exact, small rejection witness.
        profile = orbit_profile(3)
        m = 8
        s = profile.deviations[m - 1]
        x_after_cut = profile.states[s]
        bad_lhs = x_after_cut * (1 << (s + m))
        bad_rhs = pow(3, s) * profile.start
        require(
            not (bad_lhs < bad_rhs),
            "orbit negative control unexpectedly satisfied the false bound",
        )
        print(
            "CONTROL FLIPPED leg_orbit_laws: removing +2^m is rejected at "
            f"(n,m,s,x)=({profile.start},{m},{s},{x_after_cut}); "
            f"{bad_lhs} !< {bad_rhs}"
        )

    return (
        f"{len(starts)} deterministic starts; "
        f"{transition_count} exact transitions; first eight deviation cuts"
    )


def translated_valuation(K: int, A: int, n: int) -> tuple[int | None, int]:
    delta = (1 << A) - pow(3, K)
    translated = n * delta - pow(3, K)
    return (None if translated == 0 else v2(translated), v2(n + 1))


def leg_cell_translation(with_control: bool) -> str:
    tested = 0
    inside = 0
    outside = 0
    for K in range(1, 13):
        three_power = pow(3, K)
        for A in range(1, 21):
            delta = (1 << A) - three_power
            for n in range(1, 4096, 2):
                tested += 1
                translated = n * delta - three_power
                lhs = None if translated == 0 else v2(translated)
                rhs = v2(n + 1)
                if rhs < A:
                    inside += 1
                    require(
                        lhs == rhs,
                        f"cell identity failed inside fence: {(K, A, n, lhs, rhs)}",
                    )
                else:
                    outside += 1
                    require(
                        lhs != rhs,
                        f"cell identity unexpectedly held outside fence: "
                        f"{(K, A, n, lhs, rhs)}",
                    )

    witness_lhs, witness_rhs = translated_valuation(1, 3, 7)
    require((witness_lhs, witness_rhs) == (5, 3), "predecessor witness changed")
    require(not (witness_rhs < 3), "predecessor witness was not fenced out")

    if with_control:
        # The relaxed <= fence admits the known killing witness.
        relaxed_admits = witness_rhs <= 3
        relaxed_identity = witness_lhs == witness_rhs
        require(relaxed_admits and not relaxed_identity, "cell control did not flip")
        print(
            "CONTROL FLIPPED leg_cell_translation: replacing t<A by t<=A "
            "admits (K,A,n)=(1,3,7), where v2 values are 5 and 3"
        )

    return (
        f"{tested} exhaustive triples (K=1..12,A=1..20,n<4096 odd); "
        f"{inside} inside and {outside} outside the exact fence; "
        "predecessor witness=(5,3)"
    )


def largest_s2(t: int, x_ceiling: int) -> int:
    """Largest s2 allowed by 2^(s2+1) <= 3^t(x+1)+2^t."""

    threshold = pow(3, t) * (x_ceiling + 1) + (1 << t)
    return threshold.bit_length() - 2


def largest_h(r: int, x_ceiling: int) -> int:
    """Largest h allowed by the strict m=2 necessary comparison."""

    threshold = pow(3, r) * (x_ceiling + 4) + (1 << (r + 2))
    exponent = threshold.bit_length() - 1
    if threshold == 1 << exponent:
        exponent -= 1
    return exponent - r - 2


@dataclass(frozen=True)
class CapSignature:
    first_band: tuple[int, int]
    full_band: tuple[int, int]
    threshold_150: int
    comb_band: tuple[int, int]


def cap_signature(x_ceiling: int) -> CapSignature:
    first_band = max((largest_s2(t, x_ceiling), t) for t in range(1, 27))
    full_band = max((largest_s2(t, x_ceiling), t) for t in range(1, 75))
    threshold_150 = min(
        t for t in range(1, 75) if largest_s2(t, x_ceiling) >= 150
    )
    comb_band = max((largest_h(r, x_ceiling), r) for r in range(1, 115))
    return CapSignature(first_band, full_band, threshold_150, comb_band)


def leg_corner_caps(with_control: bool) -> str:
    max_v2_n_plus_one = (X_STAR + 1).bit_length() - 1
    require(max_v2_n_plus_one == 73, "s1 ceiling changed")
    require((1 << 73) - 1 <= X_STAR, "s1=73 witness left the window")
    require(X_STAR + 1 < (1 << 74), "2^74 window fence failed")
    require(74 < CORNER_A, "corner cell valuation fence failed")

    signature = cap_signature(X_STAR)
    expected = CapSignature((114, 26), (190, 74), 49, (138, 114))
    require(signature == expected, f"corner cap signature mismatch: {signature}")
    require(largest_s2(48, X_STAR) == 148, "t=48 boundary changed")
    require(largest_s2(49, X_STAR) == 150, "t=49 boundary changed")
    require(largest_h(113, X_STAR) == 137, "r=113 boundary changed")
    require(largest_h(114, X_STAR) == 138, "r=114 boundary changed")

    pair_count = sum(
        114 - max(16, t + 2) + 1
        for t in range(2, 27)
        if max(16, t + 2) <= 114
    )
    triple_count = pair_count * len(range(2, 139))
    require(pair_count == 2397, f"pair count mismatch: {pair_count}")
    require(triple_count == 328_389, f"triple count mismatch: {triple_count}")

    # The plan proposed X*+1 as a control.  Exact recomputation proves it is
    # non-flipping throughout the asserted t/r domains, so using it would be
    # decorative.  Preserve that diagnostic and use a genuinely sensitizing
    # mutation below.
    require(
        all(
            largest_s2(t, X_STAR + 1) == largest_s2(t, X_STAR)
            for t in range(1, 75)
        ),
        "X*+1 unexpectedly changed an s2 floor",
    )
    require(
        all(
            largest_h(r, X_STAR + 1) == largest_h(r, X_STAR)
            for r in range(1, 115)
        ),
        "X*+1 unexpectedly changed an h floor",
    )

    if with_control:
        corrupted = X_STAR // 2
        corrupted_signature = cap_signature(corrupted)
        require(
            corrupted_signature != expected,
            "corner-cap negative control did not change any verdict",
        )
        print(
            "CONTROL FLIPPED leg_corner_caps: replacing X* by floor(X*/2) "
            f"changes {expected} to {corrupted_signature}"
        )
        print(
            "CONTROL REJECTED AS DECORATIVE leg_corner_caps: replacing X* "
            "by X*+1 changes no per-t or per-r integer cap in the audited ranges"
        )

    return (
        "s1<=73; cap maxima (114@t26,190@t74); "
        "s2>=150 first possible at t=49; h<=138@r114; "
        f"{pair_count} pairs and {triple_count} triples"
    )


def leg_tail_threshold(with_control: bool) -> str:
    def tail_holds(r: int) -> bool:
        return 1800 * (1 << (74 + r)) < pow(3, r)

    require(not tail_holds(144), "tail unexpectedly holds at r=144")
    require(tail_holds(145), "tail unexpectedly fails at r=145")
    # Once true, the ratio of right to left grows by 3/2 each increment.
    require(
        all(tail_holds(r) for r in range(145, 513)),
        "tail lost monotonicity in the audited range",
    )

    if with_control:
        require(not tail_holds(144), "tail negative control did not flip")
        print(
            "CONTROL FLIPPED leg_tail_threshold: claiming threshold 144 is "
            "rejected because 1800*2^(74+144) >= 3^144"
        )
    return "exact integers: r=144 false, r=145 true; monotone through r=512"


def safe_archive_members(archive: tarfile.TarFile) -> list[tarfile.TarInfo]:
    members = archive.getmembers()
    root = PurePosixPath(CLAIM_PATH)
    for member in members:
        path = PurePosixPath(member.name)
        require(
            not path.is_absolute() and ".." not in path.parts,
            f"unsafe archive member: {member.name}",
        )
        require(
            path == root or root in path.parents or path in root.parents,
            f"archive member outside claim tree: {member.name}",
        )
    return members


def author_rerun(repo_root: Path, pin: str) -> tuple[bool, str]:
    archived = subprocess.run(
        ["git", "archive", "--format=tar", pin, CLAIM_PATH],
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if archived.returncode != 0:
        return False, archived.stderr.decode("utf-8", errors="replace").strip()

    with tempfile.TemporaryDirectory(prefix="l575_author_") as temporary:
        extraction = Path(temporary)
        with tarfile.open(fileobj=io.BytesIO(archived.stdout), mode="r:") as archive:
            members = safe_archive_members(archive)
            archive.extractall(extraction, members=members, filter="data")
        evidence = extraction / CLAIM_PATH / "evidence"
        completed = subprocess.run(
            [sys.executable, "main.py"],
            cwd=evidence,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            check=False,
        )
        return completed.returncode == 0, completed.stdout.rstrip()


def leg_author_rerun(repo_root: Path, with_control: bool) -> str:
    passed, output = author_rerun(repo_root, PIN)
    require(passed, f"frozen author evidence failed:\n{output}")
    require(
        "L575 EVIDENCE: ALL LEGS PASS" in output,
        "author evidence omitted its all-legs marker",
    )
    pass_rows = sum(1 for line in output.splitlines() if line.startswith("PASS "))
    require(pass_rows == 27, f"author evidence printed {pass_rows}, not 27, PASS rows")

    print("AUTHOR EVIDENCE OUTPUT BEGIN")
    print(output)
    print("AUTHOR EVIDENCE OUTPUT END")

    if with_control:
        invalid_pin = "0" * 40
        bad_passed, bad_output = author_rerun(repo_root, invalid_pin)
        require(not bad_passed, "author-rerun negative control accepted invalid pin")
        print(
            "CONTROL FLIPPED leg_author_rerun: an all-zero frozen pin is "
            f"rejected by git archive ({bad_output.splitlines()[0]})"
        )
    return f"pinned author evidence reran with exactly {pass_rows} PASS rows"


def run_leg(name: str, action: Callable[[], str]) -> bool:
    try:
        detail = action()
    except Exception as error:  # print a durable per-leg verdict, then fail.
        print(f"FAIL {name}: {type(error).__name__}: {error}")
        return False
    print(f"PASS {name}: {detail}")
    return True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--controls",
        action="store_true",
        help="also run every planted verdict-flipping negative control",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path("."),
        help="repository containing the pinned commit (default: current directory)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = args.repo_root.resolve()
    print(f"L575 HARNESS: pin={PIN}")
    print("ARITHMETIC: Python exact integers only; no floating-point comparisons")
    print(f"REPOSITORY: {repo_root}")

    results = [
        run_leg(
            "leg_orbit_laws",
            lambda: leg_orbit_laws(args.controls),
        ),
        run_leg(
            "leg_cell_translation",
            lambda: leg_cell_translation(args.controls),
        ),
        run_leg(
            "leg_corner_caps",
            lambda: leg_corner_caps(args.controls),
        ),
        run_leg(
            "leg_tail_threshold",
            lambda: leg_tail_threshold(args.controls),
        ),
        run_leg(
            "leg_author_rerun",
            lambda: leg_author_rerun(repo_root, args.controls),
        ),
    ]
    if not all(results):
        print("L575 HARNESS: FAILURE")
        return 1
    print("L575 HARNESS: ALL REAL LEGS PASS")
    if args.controls:
        print("L575 HARNESS: ALL PLANTED CONTROLS FLIPPED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
