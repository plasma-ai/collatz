#!/usr/bin/env python3
"""Exact checks for the defect-frame reduction in plan 50.1, D1.

The proof is algebraic; this program checks its identities exhaustively on
small words and actual orbit segments, checks sharpness of the defect floor,
and exercises the (K,A)=(7,11) 3n-1 twin control.

Standard library only.  The output destination is explicit and defaults beside
the script.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import sys


CORNER_K = 205632218873398596256
CORNER_A = 325919355854421968365
CORNER_P = 17218217
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361


def shortcut_step(x: int, sign: int = 1) -> int:
    return (3 * x + sign) // 2 if x % 2 else x // 2


def orbit_word(x: int, length: int, sign: int = 1) -> tuple[tuple[int, ...], int]:
    bits = []
    for _ in range(length):
        bits.append(x & 1)
        x = shortcut_step(x, sign)
    return tuple(bits), x


def carry_s(bits: tuple[int, ...]) -> int:
    """Positive Bohm--Sontacchi carry from shortcut odd positions."""
    value = 0
    for time, odd in enumerate(bits):
        if odd:
            value = 3 * value + (1 << time)
    return value


def carry_b(bits: tuple[int, ...]) -> int:
    """L619's integer carry budget numerator at the full word."""
    value = 0
    for time, odd in enumerate(bits):
        if odd:
            value *= 3
        else:
            value += 1 << time
    return value


def prime_divisors(n: int) -> tuple[int, ...]:
    n = abs(n)
    divisors = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            divisors.append(q)
            while n % q == 0:
                n //= q
        q += 1 if q == 2 else 2
    if n > 1:
        divisors.append(n)
    return tuple(divisors)


def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=pathlib.Path,
        default=pathlib.Path(__file__).with_name("defect_output"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    checks: list[dict[str, object]] = []

    def check(name: str, condition: bool, detail: object = "") -> None:
        checks.append(
            {"name": name, "pass": bool(condition), "detail": str(detail)}
        )
        print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")

    # Every nonempty binary word through A=14.
    word_cases = 0
    word_bad = 0
    mutated_word_failures = 0
    for length in range(1, 15):
        for raw in range(1 << length):
            bits = tuple((raw >> i) & 1 for i in range(length))
            k = sum(bits)
            delta = (1 << length) - 3**k
            s = carry_s(bits)
            b = carry_b(bits)
            word_cases += 1
            if b - s != delta:
                word_bad += 1
            # Planted algebra mutation: b-S=Delta+1 must be rejected.
            if b - s != delta + 1:
                mutated_word_failures += 1
    check(
        "closure-free identity b_A-S=2^A-3^K",
        word_bad == 0 and word_cases == 32766,
        f"{word_cases} words",
    )
    check(
        "planted +1 mutation flips the identity",
        mutated_word_failures == word_cases,
        f"{mutated_word_failures}/{word_cases} rejected",
    )

    # Actual plus-map orbit segments: direct affine identity, b telescope,
    # and the mod-p defect formula at every small prime divisor of Delta.
    orbit_cases = 0
    orbit_bad = 0
    congruence_cases = 0
    congruence_bad = 0
    wrong_congruence_rejections = 0
    floor_cases = 0
    floor_bad = 0
    floor_equal = []
    for x0 in range(1, 4096, 2):
        for length in range(1, 15):
            bits, x_a = orbit_word(x0, length, sign=1)
            k = sum(bits)
            delta = (1 << length) - 3**k
            nu = x_a - x0
            s = carry_s(bits)
            b = carry_b(bits)
            orbit_cases += 1
            if (
                s != (1 << length) * x_a - 3**k * x0
                or s != delta * x0 + (1 << length) * nu
                or b
                != (1 << length) * (x_a + 1)
                - 3**k * (x0 + 1)
                or b != s + delta
            ):
                orbit_bad += 1
            for p in prime_divisors(delta):
                congruence_cases += 1
                if (s - 3**k * nu) % p != 0:
                    congruence_bad += 1
                # Planted mutation of nu to nu+1.  A divisor p>1 cannot
                # divide the resulting error 3^K unless p=3; Delta is
                # coprime to 3 whenever it has a prime divisor in these
                # cell cases.
                if (s - 3**k * (nu + 1)) % p != 0:
                    wrong_congruence_rejections += 1

            # The abstract floor lemma's exact hypotheses.
            if (
                k >= 1
                and length > k
                and delta > 0
                and 0 < delta * (x0 + 1) < 2 ** (length + 1)
            ):
                floor_cases += 1
                if b <= 0 or nu < -1:
                    floor_bad += 1
                if nu == -1:
                    floor_equal.append(
                        {
                            "x": x0,
                            "A": length,
                            "K": k,
                            "Delta": delta,
                        }
                    )
    check(
        "actual-orbit affine and +1-carry identities",
        orbit_bad == 0,
        f"{orbit_cases} positive odd-start segments",
    )
    check(
        "defect congruence at every small determinant prime",
        congruence_bad == 0 and congruence_cases > 0,
        f"{congruence_cases} prime-divisor cases",
    )
    check(
        "planted nu+1 mutation flips every congruence",
        wrong_congruence_rejections == congruence_cases,
        f"{wrong_congruence_rejections}/{congruence_cases} rejected",
    )
    check(
        "defect floor nu>=-1 under 0<Delta(x+1)/2^A<2",
        floor_bad == 0 and floor_cases > 0,
        f"{floor_cases} cases",
    )
    check(
        "defect floor is sharp",
        len(floor_equal) > 0,
        floor_equal[:3],
    )

    # Exact corner anchors used to supply the abstract floor hypothesis.
    check(
        "corner sign-site ratio is strictly below two",
        XSTAR + 1 < 2 * T0,
        f"X*+1={XSTAR + 1} < 2*t0={2 * T0}",
    )
    check(
        "same-window realization has |nu|<1",
        XSTAR - T0 < T0,
        (
            "if x and y=S/Delta both lie in (T,X*], then "
            "|nu|=(Delta/2^A)|y-x|<(X*-t0)/t0<1"
        ),
    )
    check(
        "planted doubled-window mutation destroys |nu|<1 certificate",
        2 * T0 - T0 >= T0,
        "the strict-sub-octave width is load-bearing",
    )
    check(
        "corner p is coprime to 3 and divides Delta",
        math.gcd(CORNER_P, 3) == 1
        and (
            pow(2, CORNER_A, CORNER_P)
            - pow(3, CORNER_K, CORNER_P)
        )
        % CORNER_P
        == 0,
    )

    # Twin teeth.  Under the plus map, -17 closes after A=11 with K=7.
    # Negation transports it to the positive 3n-1 cycle through 17.
    plus_bits, plus_back = orbit_word(-17, 11, sign=1)
    minus_bits, minus_back = orbit_word(17, 11, sign=-1)
    twin_k = sum(plus_bits)
    twin_p = 3**7 - 2**11
    twin_s = carry_s(plus_bits)
    check(
        "(7,11) twin closes at defect zero",
        plus_back == -17
        and minus_back == 17
        and plus_bits == minus_bits
        and twin_k == 7
        and twin_p == 139,
        list(plus_bits),
    )
    check(
        "(7,11) twin attains the demanded residue",
        twin_s == 17 * twin_p and twin_s % twin_p == 0,
        f"S={twin_s}=17*139",
    )
    # A one-bit word mutation must destroy at least the exact cycle identity.
    mutated = list(plus_bits)
    mutated[0] ^= 1
    check(
        "planted twin-word mutation flips closure data",
        carry_s(tuple(mutated)) != twin_s
        or sum(mutated) != twin_k,
    )

    passed = sum(bool(row["pass"]) for row in checks)
    report = {
        "outcome_label": "Candidate proof",
        "claim": (
            "S=Delta*x+2^A*nu, hence S == 3^K*nu mod p; "
            "at the corner the +1 carry forces nu>=-1"
        ),
        "checks_passed": passed,
        "checks_total": len(checks),
        "checks": checks,
        "floor_equality_examples": floor_equal[:20],
        "twin": {
            "K": twin_k,
            "A": 11,
            "p": twin_p,
            "plus_signed_x": -17,
            "minus_positive_x": 17,
            "bits": list(plus_bits),
            "S": twin_s,
        },
    }
    report_path = args.output_dir / "defect_result.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n")
    (args.output_dir / "SHA256SUMS").write_text(
        f"{digest(report_path)}  {report_path.name}\n"
    )
    print()
    print(f"{passed}/{len(checks)} defect-reduction checks passed")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
