#!/usr/bin/env python3
"""Disjoint exact-arithmetic audit of the frozen L582 record.

The mathematical reproduction enumerates words by their one-position
compositions, lifts the base-2 discrete logarithm one base-3 digit at a time,
and follows the terminal orbit until its actual 1,2 cycle is detected.  These
are deliberately different primitives from both committed evidence routes.
"""

from __future__ import annotations

import argparse
import itertools
import re
from pathlib import Path


CLAIM = Path(
    "math/g2_divergence/div/L582_finite_word_convergent_completion"
)


class AuditFailure(RuntimeError):
    pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        required=True,
        type=Path,
        help="git-archive extraction of pinned commit 9b36b5b9",
    )
    parser.add_argument("--max-length", type=int, default=9)
    parser.add_argument("--sample-length", type=int, default=12)
    parser.add_argument(
        "--mutate-carry",
        action="store_true",
        help="break the first carry; this must make the audit exit 1",
    )
    args = parser.parse_args()
    if not 1 <= args.max_length <= 11:
        parser.error("--max-length must lie in 1..11")
    if args.sample_length <= args.max_length or args.sample_length > 16:
        parser.error("--sample-length must lie in max-length+1..16")
    return args


def t_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2_positive(x: int) -> int:
    if x <= 0:
        raise AuditFailure("v2 received a nonpositive integer")
    return (x & -x).bit_length() - 1


def words_by_composition(length: int):
    """Enumerate by ones count and subsets, not masks or residues."""
    for odd_count in range(1, length + 1):
        for positions in itertools.combinations(range(length), odd_count):
            yield positions


def sampled_compositions(length: int):
    """Three deterministic representatives for every nonempty ones count."""
    seen: set[tuple[int, ...]] = set()
    for odd_count in range(1, length + 1):
        choices = list(itertools.combinations(range(length), odd_count))
        for index in (0, len(choices) // 2, len(choices) - 1):
            positions = choices[index]
            if positions not in seen:
                seen.add(positions)
                yield positions


def carry_from_positions(positions: tuple[int, ...]) -> int:
    odd_count = len(positions)
    return sum(
        3 ** (odd_count - rank - 1) * 2**position
        for rank, position in enumerate(positions)
    )


def base3_digit_log(carry: int, odd_count: int) -> int:
    """Solve 2^e=carry mod 3^O by parity plus 3-power digit lifting.

    Write e=e0+2q, choosing e0 from the target modulo 3.  Since 4 has
    order 3^(O-1), determine q's k-th ternary digit by testing the three
    candidates modulo 3^(k+2).  No search over the full group and no BSGS
    table occurs.
    """
    if carry % 3 == 1:
        parity = 0
    elif carry % 3 == 2:
        parity = 1
    else:
        raise AuditFailure("carry is not a unit modulo 3")
    modulus = 3**odd_count
    target = carry * pow(pow(2, parity, modulus), -1, modulus) % modulus
    q = 0
    for k in range(odd_count - 1):
        local_modulus = 3 ** (k + 2)
        candidates = [
            digit
            for digit in range(3)
            if pow(4, q + digit * 3**k, local_modulus)
            == target % local_modulus
        ]
        if len(candidates) != 1:
            raise AuditFailure(
                f"ternary lift at digit {k} has {len(candidates)} candidates"
            )
        q += candidates[0] * 3**k
    exponent = parity + 2 * q
    if pow(2, exponent, modulus) != carry % modulus:
        raise AuditFailure("digit-lifted discrete logarithm fails")
    return exponent


def first_large_exponent(
    residue: int, order: int, length: int, carry: int
) -> int:
    exponent = residue
    threshold = max(length + 2, carry.bit_length())
    if exponent < threshold:
        exponent += (threshold - exponent + order - 1) // order * order
    while 2**exponent <= carry:
        exponent += order
    return exponent


def check_tail_by_cycle(
    prefix: list[int], length: int, endpoint: int
) -> int:
    """Simulate the post-cutoff orbit and stop only on an actual cycle.

    At a repeated state with period p, every later occurrence has the same
    valuation term and a score smaller by 2p.  Thus the finite maximum seen
    before the repeat is a certified bound for the entire infinite tail.
    """
    seen: dict[int, int] = {}
    x = endpoint
    time = length
    maximum_base = -10**100
    steps = 0
    while x not in seen:
        seen[x] = time
        maximum_base = max(maximum_base, 3 * v2_positive(x + 1) - 2 * time)
        x = t_step(x)
        time += 1
        steps += 1
    period = time - seen[x]
    if x != 2 or period != 2:
        raise AuditFailure(f"unexpected terminal cycle state={x}, period={period}")
    # Determinism gives repetition; the -2t term drops by 2*period each lap.
    suffix_base = [-10**100] * (length + 1)
    running = -10**100
    for t in range(length - 1, -1, -1):
        running = max(running, 3 * v2_positive(prefix[t] + 1) - 2 * t)
        suffix_base[t] = running
    for s in range(length):
        finite_score = suffix_base[s] + 2 * s
        tail_score = maximum_base + 2 * s
        if finite_score < 0:
            raise AuditFailure("the time-s prefix score should be nonnegative")
        if tail_score >= 0 or max(finite_score, tail_score) != finite_score:
            raise AuditFailure(
                f"tail changed D3 at s={s}: finite={finite_score}, tail={tail_score}"
            )
    return steps


def check_word(
    length: int,
    positions: tuple[int, ...],
    mutate: bool,
) -> tuple[int, int]:
    word = tuple(1 if j in positions else 0 for j in range(length))
    odd_count = len(positions)
    carry = carry_from_positions(positions) + (1 if mutate else 0)
    if carry % 3 == 0:
        raise AuditFailure(f"nonunit carry for N={length}, positions={positions}")
    order = 2 * 3 ** (odd_count - 1)
    residue = base3_digit_log(carry, odd_count)
    exponent = first_large_exponent(residue, order, length, carry)
    numerator = 2**exponent - carry
    modulus = 3**odd_count
    if numerator <= 0 or numerator % modulus:
        raise AuditFailure("completion is not a positive integer")
    seed = numerator // modulus
    prefix = [seed]
    for expected in word:
        if (prefix[-1] & 1) != expected:
            raise AuditFailure(
                f"true-orbit parity mismatch for N={length}, positions={positions}"
            )
        prefix.append(t_step(prefix[-1]))
    endpoint = 2 ** (exponent - length)
    if prefix[-1] != endpoint:
        raise AuditFailure("true-orbit endpoint is not the asserted power of two")
    tail_steps = check_tail_by_cycle(prefix, length, endpoint)
    return exponent, tail_steps


def audit_record(root: Path) -> None:
    card = (root / CLAIM / "_index.md").read_text(encoding="utf-8")
    bundle = root / CLAIM / "evidence/verify"
    files = sorted(path.name for path in bundle.iterdir() if path.is_file())
    texts = "\n".join(
        path.read_text(encoding="utf-8", errors="replace")
        for path in bundle.iterdir()
        if path.is_file() and path.suffix in {".md", ".py"}
    )
    has_adopted_report = "## Lot 5 (L582) — verdict" in texts
    has_named_second_grader = bool(
        re.search(
            r"(?:commissioning (?:manager|grader)|countersigning parent)"
            r"\s*(?:named|=|:)\s*`[^`]+`",
            card,
            flags=re.IGNORECASE,
        )
    )
    normalized_card = " ".join(card.split()).lower()
    if "the grading record is incomplete" not in normalized_card:
        raise AuditFailure("card no longer carries its explicit incompleteness fence")
    if has_adopted_report or has_named_second_grader:
        raise AuditFailure("expected frozen record gap is not present")
    print(
        "[FINDING] current L582 record is incomplete: no adopted verdict-bearing "
        f"report in evidence/verify ({', '.join(files)}), and no named second grader"
    )


def main() -> int:
    args = parse_args()
    try:
        audit_record(args.root)
        exhaustive = 0
        samples = 0
        max_exponent = 0
        max_tail_steps = 0
        injected = False
        for length in range(1, args.max_length + 1):
            for positions in words_by_composition(length):
                mutate = args.mutate_carry and not injected
                exponent, tail_steps = check_word(length, positions, mutate)
                injected |= mutate
                exhaustive += 1
                max_exponent = max(max_exponent, exponent)
                max_tail_steps = max(max_tail_steps, tail_steps)
        for positions in sampled_compositions(args.sample_length):
            exponent, tail_steps = check_word(
                args.sample_length, positions, False
            )
            samples += 1
            max_exponent = max(max_exponent, exponent)
            max_tail_steps = max(max_tail_steps, tail_steps)
        expected = sum(2**length - 1 for length in range(1, args.max_length + 1))
        if exhaustive != expected:
            raise AuditFailure(f"inventory {exhaustive} != expected {expected}")
        print(
            "[PASS] composition-first/base-3-digit/direct-tail reproduction: "
            f"{exhaustive} exhaustive words through length {args.max_length}; "
            f"{samples} length-{args.sample_length} samples; "
            f"max E={max_exponent}, max simulated tail={max_tail_steps} steps"
        )
        print("LOT5_INDEPENDENT_AUDIT_PASS")
        return 0
    except (AuditFailure, OSError) as exc:
        print(f"[FAIL] {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
