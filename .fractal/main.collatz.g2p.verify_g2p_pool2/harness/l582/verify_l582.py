#!/usr/bin/env python3
"""Independent exact-arithmetic attack harness for frozen claim L582.

This is deliberately not a port of L582's author evidence.  It

* builds the affine carry by left-to-right affine composition;
* builds every parity cylinder by enumerating residues modulo 2^N;
* solves the power-of-two congruence with baby-step/giant-step; and
* checks the infinite D3 tail symbolically, without following its long
  all-even segment step by step.

The finite search is exhaustive for all nonzero words of lengths
1..MAX_LENGTH.  The proof's universal algebra, rather than that finite
search, is what bears the unbounded quantifier.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


TARGET = Path(
    "math/g2_divergence/div/"
    "L582_finite_word_convergent_completion/_index.md"
)
PROOF = Path(
    "math/g2_divergence/div/"
    "L582_finite_word_convergent_completion/_proof.md"
)
L260 = Path("math/wall/wallb/d1/L260_schedule_rigidity/_index.md")


def t_step(x: int) -> int:
    """One shortcut-Collatz step."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    """2-adic valuation of a positive integer."""
    if n <= 0:
        raise ValueError("v2 is used only on positive integers")
    return (n & -n).bit_length() - 1


def direct_carry(word: tuple[int, ...]) -> tuple[int, int]:
    """The summation formula printed in L582."""
    odd_count = sum(word)
    seen = 0
    carry = 0
    for j, bit in enumerate(word):
        if bit:
            carry += 3 ** (odd_count - seen - 1) * 2**j
            seen += 1
    return carry, odd_count


def composite_carry(word: tuple[int, ...]) -> tuple[int, int]:
    """Build (3^O x+c)/2^j by composing the branches from the left."""
    carry = 0
    odd_count = 0
    for j, bit in enumerate(word):
        if bit:
            carry = 3 * carry + 2**j
            odd_count += 1
    return carry, odd_count


@dataclass(frozen=True)
class BSGS:
    """Baby-step/giant-step table for powers of 2 modulo an odd modulus."""

    modulus: int
    order: int
    stride: int
    babies: dict[int, int]
    inverse_giant: int

    @classmethod
    def build(cls, odd_count: int) -> "BSGS":
        modulus = 3**odd_count
        order = 2 * 3 ** (odd_count - 1)
        stride = math.isqrt(order)
        if stride * stride < order:
            stride += 1
        babies: dict[int, int] = {}
        power = 1
        for j in range(stride):
            babies.setdefault(power, j)
            power = power * 2 % modulus
        inverse_giant = pow(pow(2, stride, modulus), -1, modulus)
        return cls(modulus, order, stride, babies, inverse_giant)

    def log(self, target: int) -> int:
        """Return e in [0, order) with 2^e=target, or raise."""
        gamma = target % self.modulus
        for i in range(self.stride + 1):
            j = self.babies.get(gamma)
            if j is not None:
                exponent = i * self.stride + j
                if exponent < self.order and pow(2, exponent, self.modulus) == target % self.modulus:
                    return exponent
            gamma = gamma * self.inverse_giant % self.modulus
        raise ValueError(f"no base-2 discrete logarithm for {target} mod {self.modulus}")


def parity_word(residue: int, length: int) -> tuple[int, ...]:
    """Read a length-N parity word directly from a residue representative."""
    x = residue
    bits: list[int] = []
    for _ in range(length):
        bits.append(x & 1)
        x = t_step(x)
    return tuple(bits)


def cylinder_table(length: int) -> dict[tuple[int, ...], int]:
    """Enumerate residues, rather than words, to reproduce L260(T1)."""
    table: dict[tuple[int, ...], int] = {}
    for residue in range(2**length):
        word = parity_word(residue, length)
        if word in table:
            raise AssertionError(
                f"parity-cylinder collision at N={length}: "
                f"{table[word]} and {residue} give {word}"
            )
        table[word] = residue
    if len(table) != 2**length:
        raise AssertionError(f"parity-cylinder enumeration incomplete at N={length}")
    return table


def words_reverse(length: int) -> Iterable[tuple[int, ...]]:
    """All nonzero words, in reverse mask order (bit j is time j)."""
    for mask in range(2**length - 1, 0, -1):
        yield tuple((mask >> j) & 1 for j in range(length))


def first_completion_exponent(e: int, order: int, length: int, carry: int) -> int:
    """Least E=e mod order satisfying L582's two size inequalities."""
    exponent = e
    if exponent < length + 2:
        exponent += ((length + 2 - exponent + order - 1) // order) * order
    while 2**exponent <= carry:
        exponent += order
    return exponent


def d3_prefix_and_tail(
    orbit_prefix: list[int], length: int, exponent: int
) -> tuple[list[int], list[int], int]:
    """Check clause (iv) using the closed form of the eventually periodic tail.

    ``orbit_prefix`` contains x_0,...,x_N.  The finite displayed score at
    s<N is the maximum over s<=t<N.  At t=N the value is 2^(E-N);
    the first later odd value is 1 at t=E, and subsequent odd values occur
    at E+2q.  Consequently the largest score after the cutoff is

        max(-2(N-s), 3-2(E-s)),

    because all later cycle scores decrease.  Under E-N>=2 the first term
    wins and is strictly negative.
    """
    prefix_d3: list[int] = []
    pd_positions: list[int] = []
    worst_tail = -10**9
    for s in range(length):
        finite = max(
            3 * v2(orbit_prefix[t] + 1) - 2 * (t - s)
            for t in range(s, length)
        )
        tail_max = max(-2 * (length - s), 3 - 2 * (exponent - s))
        if tail_max >= 0:
            raise AssertionError(
                f"nonnegative tail score at s={s}: N={length}, E={exponent}"
            )
        if max(finite, tail_max) != finite:
            raise AssertionError("tail altered a displayed finite D3 maximum")
        prefix_d3.append(finite)
        if finite == 3 * v2(orbit_prefix[s] + 1):
            pd_positions.append(s)
        worst_tail = max(worst_tail, tail_max)
    return prefix_d3, pd_positions, worst_tail


class Checks:
    def __init__(self) -> None:
        self.total = 0
        self.failures = 0

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        self.total += 1
        if condition:
            print(f"[PASS] {label}")
        else:
            self.failures += 1
            suffix = f": {detail}" if detail else ""
            print(f"[FAIL] {label}{suffix}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        required=True,
        type=Path,
        help="root of the git-archive extraction containing math/",
    )
    parser.add_argument(
        "--max-length",
        type=int,
        default=10,
        help="exhaustive word-length cap (1..12)",
    )
    parser.add_argument(
        "--jsonl",
        type=Path,
        help="write one deterministic exact witness row per checked word",
    )
    parser.add_argument(
        "--negative-control",
        action="store_true",
        help="corrupt one composed carry; the harness must fail",
    )
    args = parser.parse_args()
    if not 1 <= args.max_length <= 12:
        parser.error("--max-length must lie in 1..12")
    return args


def main() -> int:
    args = parse_args()
    checks = Checks()

    target_text = (args.root / TARGET).read_text()
    proof_text = (args.root / PROOF).read_text()
    l260_text = (args.root / L260).read_text()
    l260_words = " ".join(l260_text.split())

    checks.check(
        "frozen L582 metadata says proved/tier 0 and depends only on L260",
        "\nstatus: proved\n" in target_text
        and "\ntier: 0\n" in target_text
        and "depends_on:\n  - L260\n" in target_text,
    )
    checks.check(
        "frozen L260(T1) metadata says proved/tier 2",
        "\nstatus: proved\n" in l260_text
        and "\ntier: 2\n" in l260_text
        and "length-l words correspond bijectively to residues mod 2^l"
        in l260_words,
    )
    checks.check(
        "L582 proof exposes branch-sufficiency and D3-tail steps",
        "actually follows the branch word u" in proof_text
        and "Displayed certificates survive" in proof_text,
    )

    order_ok = True
    order_detail = ""
    tables: dict[int, BSGS] = {}
    for odd_count in range(1, args.max_length + 1):
        context = BSGS.build(odd_count)
        tables[odd_count] = context
        phi = context.order
        tests = [
            pow(2, phi, context.modulus) == 1,
            pow(2, phi // 2, context.modulus) != 1,
        ]
        if odd_count >= 2:
            tests.append(pow(2, phi // 3, context.modulus) != 1)
        if not all(tests):
            order_ok = False
            order_detail = f"proper-divisor order test failed at O={odd_count}"
            break
    checks.check(
        f"primitive-root proper-divisor tests for O=1..{args.max_length}",
        order_ok,
        order_detail,
    )

    cylinders: dict[int, dict[tuple[int, ...], int]] = {}
    cylinders_ok = True
    cylinder_detail = ""
    try:
        for length in range(1, args.max_length + 1):
            cylinders[length] = cylinder_table(length)
    except AssertionError as exc:
        cylinders_ok = False
        cylinder_detail = str(exc)
    checks.check(
        f"residue-first parity-cylinder bijection for N=1..{args.max_length}",
        cylinders_ok,
        cylinder_detail,
    )

    carry_ok = True
    carry_detail = ""
    completion_ok = True
    completion_detail = ""
    branch_ok = True
    branch_detail = ""
    tail_ok = True
    tail_detail = ""
    rows: list[dict[str, object]] = []
    word_count = 0
    injected = False

    for length in range(1, args.max_length + 1):
        for word in words_reverse(length):
            word_count += 1
            carry, odd_count = direct_carry(word)
            composed, composed_odd_count = composite_carry(word)
            tested_composed = composed
            if args.negative_control and not injected:
                tested_composed += 1
                injected = True
            if (tested_composed, composed_odd_count) != (carry, odd_count):
                carry_ok = False
                if not carry_detail:
                    carry_detail = (
                        f"N={length}, word={''.join(map(str, word))}, "
                        f"sum={carry}, composed={tested_composed}"
                    )

            if carry % 3 == 0:
                completion_ok = False
                if not completion_detail:
                    completion_detail = f"carry divisible by 3 for {word}"
                continue

            context = tables[odd_count]
            e = context.log(carry)
            exponent = first_completion_exponent(
                e, context.order, length, carry
            )
            numerator = 2**exponent - carry
            divisor = 3**odd_count
            if (
                exponent < length + 2
                or numerator <= 0
                or numerator % divisor
                or pow(2, exponent, divisor) != carry % divisor
            ):
                completion_ok = False
                if not completion_detail:
                    completion_detail = (
                        f"bad integral completion at N={length}, word={word}"
                    )
                continue
            seed = numerator // divisor
            endpoint_exponent = exponent - length

            orbit = [seed]
            for _ in range(length):
                orbit.append(t_step(orbit[-1]))
            observed = tuple(x & 1 for x in orbit[:-1])
            expected_residue = cylinders[length][word]
            expected_endpoint = 2**endpoint_exponent
            if (
                observed != word
                or seed % 2**length != expected_residue
                or orbit[-1] != expected_endpoint
            ):
                branch_ok = False
                if not branch_detail:
                    branch_detail = (
                        f"N={length}, word={word}, observed={observed}, "
                        f"seed residue={seed % 2**length}, "
                        f"cylinder residue={expected_residue}, "
                        f"endpoint={orbit[-1]}, expected={expected_endpoint}"
                    )

            try:
                prefix_d3, pd_positions, worst_tail = d3_prefix_and_tail(
                    orbit, length, exponent
                )
            except AssertionError as exc:
                tail_ok = False
                if not tail_detail:
                    tail_detail = f"N={length}, word={word}: {exc}"
                prefix_d3, pd_positions, worst_tail = [], [], 0

            rows.append(
                {
                    "N": length,
                    "word": "".join(map(str, word)),
                    "O": odd_count,
                    "carry": carry,
                    "dlog_residue": e,
                    "order": context.order,
                    "E": exponent,
                    "seed_bit_length": seed.bit_length(),
                    "seed_mod_2N": seed % 2**length,
                    "endpoint_exponent": endpoint_exponent,
                    "prefix_D3": prefix_d3,
                    "pd_positions": pd_positions,
                    "largest_post_cutoff_score": worst_tail,
                }
            )

    expected_count = sum(2**length - 1 for length in range(1, args.max_length + 1))
    checks.check(
        f"affine-composition carry agrees with printed sum on {word_count} words",
        carry_ok and word_count == expected_count,
        carry_detail or f"expected {expected_count}, saw {word_count}",
    )
    checks.check(
        "BSGS congruence gives a positive exact integer completion for every word",
        completion_ok and len(rows) == expected_count,
        completion_detail or f"expected {expected_count} rows, saw {len(rows)}",
    )
    checks.check(
        "true T prefix matches word, L260 residue, and power-of-two endpoint",
        branch_ok,
        branch_detail,
    )
    checks.check(
        "closed-form infinite tail leaves every finite D3/pd certificate unchanged",
        tail_ok,
        tail_detail,
    )

    if args.jsonl is not None and checks.failures == 0:
        args.jsonl.parent.mkdir(parents=True, exist_ok=True)
        with args.jsonl.open("w", encoding="utf-8", newline="\n") as stream:
            for row in rows:
                stream.write(json.dumps(row, sort_keys=True, separators=(",", ":")))
                stream.write("\n")
        digest = hashlib.sha256(args.jsonl.read_bytes()).hexdigest()
        print(
            f"[ARTIFACT] {args.jsonl}: {len(rows)} JSONL rows, "
            f"sha256={digest}"
        )
    elif args.jsonl is not None:
        print("[ARTIFACT] JSONL suppressed because at least one check failed")

    if checks.failures:
        print(f"L582 ATTACK HARNESS FAILED: {checks.failures}/{checks.total} grouped checks")
        return 1
    print(
        f"L582 ATTACK HARNESS PASSED: {checks.total}/{checks.total} grouped checks; "
        f"{word_count} nonzero words through length {args.max_length}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
