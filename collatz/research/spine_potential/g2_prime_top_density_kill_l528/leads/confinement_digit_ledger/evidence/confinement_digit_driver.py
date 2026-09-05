# 138.2
"""Exact evidence driver for the confinement digit ledger attack.

Stdlib only.  All arithmetic used by the predicates is integer or modular
integer arithmetic.  The optional positional argument is the report path; it
defaults beside this script.  A PASS line is written only after every named
predicate and every mutation control has been evaluated.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Callable, Iterable, Sequence


STAMP = "138.2"


class CheckFailure(AssertionError):
    pass


class Checks:
    def __init__(self) -> None:
        self.count = 0

    def require(self, name: str, condition: bool, detail: str = "") -> None:
        self.count += 1
        if not condition:
            suffix = f": {detail}" if detail else ""
            raise CheckFailure(f"{name}{suffix}")


@dataclass(frozen=True)
class Block:
    j: int
    epsilon: int
    d: int
    N: int  # parity-time position at the start of the block
    D: int  # number of preceding one-steps
    p: int  # even-step deposit position N+d

    @property
    def length(self) -> int:
        return self.d + 1

    @property
    def D_next(self) -> int:
        return self.D + self.d


@dataclass(frozen=True)
class PrefixState:
    R: int
    y: int
    O: int
    C: int


def code_zero(j: int) -> int:
    del j
    return 0


def code_periodic_010(j: int) -> int:
    return (0, 1, 0)[j % 3]


def code_powers_of_two(j: int) -> int:
    return int(j >= 1 and (j & (j - 1)) == 0)


def code_thue_morse(j: int) -> int:
    return j.bit_count() & 1


def build_blocks(code: Callable[[int], int], count: int) -> list[Block]:
    blocks: list[Block] = []
    N = D = 0
    for j in range(count):
        epsilon = code(j)
        if epsilon not in (0, 1):
            raise ValueError("code must be binary")
        d = 2 + epsilon
        blocks.append(Block(j=j, epsilon=epsilon, d=d, N=N, D=D, p=N + d))
        N += d + 1
        D += d
    return blocks


def blocks_to_word(blocks: Sequence[Block]) -> list[int]:
    word: list[int] = []
    for block in blocks:
        word.extend([1] * block.d)
        word.append(0)
    return word


def shortcut_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is not used")
    return (n & -n).bit_length() - 1


def direct_cylinder_residue(word: Sequence[int]) -> int:
    """Return -C_N 3^{-O_N} mod 2^N from the defining cylinder carry."""
    C = O = 0
    for t, omega in enumerate(word):
        C = (3**omega) * C + omega * (1 << t)
        O += omega
    N = len(word)
    modulus = 1 << N
    return (-C * pow(3, -O, modulus)) % modulus


def digit_recursion_states(
    word: Sequence[int], *, omit_word_bit: bool = False
) -> list[PrefixState] | None:
    """Cylinder digit recursion; None means the mutated lift became illegal."""
    R = y = O = C = 0
    states = [PrefixState(R=R, y=y, O=O, C=C)]
    for t, omega in enumerate(word):
        # Exact rule: b_t = y_t + omega_t (mod 2).  The mutation deletes
        # omega_t and is expected to destroy integrality immediately.
        b = y & 1 if omit_word_bit else (y + omega) & 1
        O_next = O + omega
        numerator = (3**omega) * y + omega + (3**O_next) * b
        if numerator & 1:
            return None
        R += b << t
        y = numerator // 2
        C = (3**omega) * C + omega * (1 << t)
        O = O_next
        states.append(PrefixState(R=R, y=y, O=O, C=C))
    return states


def simulate_word(seed: int, word: Sequence[int]) -> tuple[bool, int]:
    x = seed
    for omega in word:
        if (x & 1) != omega:
            return False, x
        x = shortcut_step(x)
    return True, x


def deposit_seed_residue(
    blocks: Sequence[Block], N: int, *, position_shift: int = 0
) -> int:
    """Compute -1-sum 2^p 3^{-D_next} mod 2^N.

    ``position_shift`` exists solely for the off-by-one mutation control.
    """
    modulus = 1 << N
    total = 0
    for block in blocks:
        exponent = block.p + position_shift
        if exponent < 0:
            raise ValueError("negative deposit exponent")
        if exponent < N:
            total += (1 << exponent) * pow(3, -block.D_next, modulus)
    return (-1 - total) % modulus


def inverse_unit_bit(D: int, r: int) -> int:
    modulus = 1 << (r + 1)
    return (pow(3, -D, modulus) >> r) & 1


def column_carry_digits(
    blocks: Sequence[Block], horizon: int
) -> tuple[int, list[int], list[int], list[int]]:
    """Canonical bits of -A from raw deposit columns of A.

    A = 1 + sum_j 2^{p_j} 3^{-D_{j+1}}.  If a_t is its (possibly
    non-binary) raw coefficient in column t, then A+nu=0 is normalized by

        b_t = a_t+kappa_t (mod 2),
        kappa_{t+1} = (a_t+kappa_t+b_t)/2.
    """
    carry = 0
    residue = 0
    bits: list[int] = []
    carries = [0]
    raw_columns: list[int] = []
    for t in range(horizon):
        raw = int(t == 0)
        for block in blocks:
            if block.p > t:
                break
            raw += inverse_unit_bit(block.D_next, t - block.p)
        b = (raw + carry) & 1
        numerator = raw + carry + b
        if numerator & 1:
            raise CheckFailure("carry_normalization_integrality")
        carry = numerator // 2
        residue += b << t
        bits.append(b)
        raw_columns.append(raw)
        carries.append(carry)
    return residue, bits, carries, raw_columns


def block_cylinder_predicate(
    blocks: Sequence[Block], states: Sequence[PrefixState]
) -> bool:
    for block in blocks:
        start = states[block.N]
        end = states[block.N + block.length]
        if start.O != block.D:
            return False
        modulus = 1 << block.length
        H = (
            pow(3, -block.D, modulus)
            * ((1 << block.d) - start.y - 1)
        ) % modulus
        if end.R != start.R + (H << block.N):
            return False
        if H != (end.R - start.R) >> block.N:
            return False
    return True


def actual_block_recursion_predicate(
    seed: int, blocks: Sequence[Block], *, delete_even_plus_one: bool = False
) -> tuple[bool, int]:
    x = seed
    deterministic_hops = 0
    for index, block in enumerate(blocks):
        z = x + 1
        if v2(z) != block.d:
            return False, deterministic_hops
        denominator = 1 << (block.d + 1)
        if delete_even_plus_one:
            numerator = (3**block.d) * z
        else:
            numerator = (3**block.d) * z + (1 << block.d)
        if numerator % denominator:
            return False, deterministic_hops
        predicted_z_next = numerator // denominator
        for expected in [1] * block.d + [0]:
            if (x & 1) != expected:
                return False, deterministic_hops
            x = shortcut_step(x)
        if x + 1 != predicted_z_next:
            return False, deterministic_hops
        if not delete_even_plus_one and predicted_z_next <= z:
            return False, deterministic_hops
        if index + 1 < len(blocks):
            a = z >> block.d
            if not (a & 1):
                return False, deterministic_hops
            forced_next_d = v2((3**block.d) * a + 1) - 1
            if forced_next_d != blocks[index + 1].d:
                return False, deterministic_hops
            deterministic_hops += 1
    return True, deterministic_hops


def composite_fixed_point(period_word: Sequence[int]) -> Fraction:
    C = O = 0
    for t, omega in enumerate(period_word):
        C = (3**omega) * C + omega * (1 << t)
        O += omega
    return Fraction(C, (1 << len(period_word)) - 3**O)


def powers_nonperiod_certificate(K: int, J: int) -> tuple[int, int]:
    """Return equal-mod-K indices beyond J on which the powers code differs."""
    p = 1
    while p <= max(K, J):
        p <<= 1
    # 0<K<p, hence p+K lies strictly between consecutive powers p and 2p.
    return p, p + K


def run() -> list[str]:
    checks = Checks()
    exhaustive_codes = 0
    exhaustive_prefixes = 0

    # 1. Exhaustive cylinder/digit/deposit comparison on every binary code of
    # eight blocks.  Every finite word is an honest, nonempty parity cylinder.
    for mask in range(1 << 8):
        code = lambda j, mask=mask: (mask >> j) & 1
        blocks = build_blocks(code, 8)
        word = blocks_to_word(blocks)
        states = digit_recursion_states(word)
        checks.require("digit_recursion_legal", states is not None, f"mask={mask}")
        assert states is not None
        for N in range(1, len(word) + 1):
            direct = direct_cylinder_residue(word[:N])
            state = states[N]
            checks.require(
                "digit_recursion_matches_direct_nu",
                state.R == direct,
                f"mask={mask}, N={N}",
            )
            numerator = (3**state.O) * state.R + state.C
            checks.require(
                "cylinder_endpoint_integral",
                numerator == (1 << N) * state.y,
                f"mask={mask}, N={N}",
            )
            exhaustive_prefixes += 1
        N = len(word)
        checks.require(
            "deposit_ledger_matches_direct_nu",
            deposit_seed_residue(blocks, N) == states[-1].R,
            f"mask={mask}",
        )
        checks.require(
            "block_cylinder_packet_exact",
            block_cylinder_predicate(blocks, states),
            f"mask={mask}",
        )
        realized, _ = simulate_word(states[-1].R, word)
        checks.require("least_prefix_realizer_tracks_word", realized, f"mask={mask}")
        residue, bits, carries, raw = column_carry_digits(blocks, N)
        checks.require(
            "raw_column_carry_matches_direct_nu",
            residue == states[-1].R,
            f"mask={mask}",
        )
        checks.require(
            "column_carry_invariant",
            all(
                carries[t + 1] * 2 == carries[t] + raw[t] + bits[t]
                for t in range(N)
            ),
            f"mask={mask}",
        )
        checks.require(
            "deposit_positions_syndetic",
            all(
                blocks[j + 1].p - blocks[j].p
                == blocks[j + 1].d + 1
                in (3, 4)
                for j in range(len(blocks) - 1)
            ),
            f"mask={mask}",
        )
        exhaustive_codes += 1

    # 2. A 160-anchor actual least-prefix realizer.  This is an integer orbit,
    # not a word-only recurrence, and also checks schedule determinism.
    realizer_blocks = build_blocks(code_powers_of_two, 160)
    realizer_word = blocks_to_word(realizer_blocks)
    realizer_seed = direct_cylinder_residue(realizer_word)
    realized, endpoint = simulate_word(realizer_seed, realizer_word)
    checks.require("actual_realizer_parity_160", realized)
    block_ok, deterministic_hops = actual_block_recursion_predicate(
        realizer_seed, realizer_blocks
    )
    checks.require("actual_z_block_recursion_160", block_ok)
    checks.require("actual_schedule_determinism", deterministic_hops == 159)

    # 3. Explicit genre representatives.  The periodic code has a
    # supercritical parity period and hence a negative fixed point.  The
    # powers-of-two code carries a symbolic nonperiodicity certificate for
    # every tested (K,J), mirroring the general proof in THEOREM.md.
    periodic_blocks = build_blocks(code_periodic_010, 3)
    period_word = blocks_to_word(periodic_blocks)
    fixed = composite_fixed_point(period_word)
    period_ones = sum(period_word)
    checks.require(
        "periodic_cell_supercritical",
        3**period_ones > 2 ** len(period_word),
    )
    checks.require("periodic_fixed_point_negative", fixed < 0)
    periodic_long = build_blocks(code_periodic_010, 90)
    checks.require(
        "periodic_schedule_slope_zero",
        all(periodic_long[j].d == periodic_long[j + 3].d for j in range(87)),
    )
    nonperiod_certificates = 0
    for K in range(1, 41):
        for J in (0, 1, 7, 31, 127):
            left, right = powers_nonperiod_certificate(K, J)
            checks.require("powers_certificate_beyond_J", left >= J and right >= J)
            checks.require("powers_certificate_same_residue", (right - left) == K)
            checks.require(
                "powers_certificate_bits_differ",
                code_powers_of_two(left) == 1 and code_powers_of_two(right) == 0,
            )
            nonperiod_certificates += 1

    # 4. Exercise the exact annihilation criterion on two distinct prefix
    # families.  A criterion failure is a computed output bit b_t=1.
    zero_blocks = build_blocks(code_zero, 100)
    zero_horizon = zero_blocks[-1].N + zero_blocks[-1].length
    zero_residue, zero_bits, _, _ = column_carry_digits(zero_blocks, zero_horizon)
    checks.require(
        "zero_code_known_seed_minus_five",
        zero_residue == (1 << zero_horizon) - 5,
    )
    zero_failures = [t for t in range(32, zero_horizon) if zero_bits[t] == 1]
    checks.require("annihilation_criterion_zero_family_exercised", len(zero_failures) > 100)

    powers_blocks = build_blocks(code_powers_of_two, 128)
    powers_horizon = powers_blocks[-1].N + powers_blocks[-1].length
    powers_residue, powers_bits, _, _ = column_carry_digits(
        powers_blocks, powers_horizon
    )
    checks.require(
        "powers_column_matches_deposit",
        powers_residue == deposit_seed_residue(powers_blocks, powers_horizon),
    )
    powers_failures = [t for t in range(32, powers_horizon) if powers_bits[t] == 1]
    checks.require("annihilation_criterion_powers_family_exercised", len(powers_failures) > 0)
    deposit_site_bits = [powers_bits[block.p] for block in powers_blocks]
    checks.require(
        "syndetic_deposit_does_not_force_same_column_bit",
        0 in deposit_site_bits and 1 in deposit_site_bits,
    )

    # 5. Exact integer certificates for the Horn-A class.  If lambda is
    # log_2(3/2), margin=3r-D*lambda>m is equivalent to
    # 2^(3r-m+D)>3^D.  The second predicate independently uses lambda<3/5,
    # certified by (3/2)^5<2^3.
    checks.require("lambda_upper_bound_3_over_5", 3**5 < 2**8)
    margin_rows: list[tuple[int, int, int, int]] = []
    for m in range(4, 13):
        j = (1 << m) + 1
        r = (1 << m) - 1
        # Before j lie powers 1,...,2^m: m+1 one-code blocks.
        D = 2 * j + (m + 1)
        checks.require(
            "powers_zero_window_exact",
            all(code_powers_of_two(k) == 0 for k in range(j, j + r)),
            f"m={m}",
        )
        checks.require(
            "horn_A_exact_log_margin",
            2 ** (3 * r - m + D) > 3**D,
            f"m={m}",
        )
        checks.require(
            "horn_A_rational_margin_certificate",
            15 * r - 3 * D > 5 * m,
            f"m={m}",
        )
        margin_rows.append((m, j, r, D))

    # 6. Mutation controls.  Each mutation rebuilds the corresponding object
    # and reruns the named predicate; acceptance would be a hard failure.
    mutation_blocks = build_blocks(code_thue_morse, 24)
    mutation_word = blocks_to_word(mutation_blocks)
    mutation_N = len(mutation_word)
    mutation_direct = direct_cylinder_residue(mutation_word)

    shifted = deposit_seed_residue(mutation_blocks, mutation_N, position_shift=-1)
    checks.require(
        "mutation_rejected__deposit_position_minus_one__deposit_matches_direct_seed",
        shifted != mutation_direct,
    )

    mutated_states = digit_recursion_states(mutation_word, omit_word_bit=True)
    mutation_digit_matches = (
        mutated_states is not None and mutated_states[-1].R == mutation_direct
    )
    checks.require(
        "mutation_rejected__omit_word_bit__digit_recursion_matches_direct",
        not mutation_digit_matches,
    )

    mutation_seed = mutation_direct
    mutated_block_ok, _ = actual_block_recursion_predicate(
        mutation_seed, mutation_blocks, delete_even_plus_one=True
    )
    checks.require(
        "mutation_rejected__delete_even_plus_one__actual_z_recursion",
        not mutated_block_ok,
    )

    return [
        "CONFINEMENT DIGIT DRIVER PASS",
        f"exit-determining checks: {checks.count}",
        f"exhaustive finite cylinders: {exhaustive_codes} codes, {exhaustive_prefixes} nonempty prefixes",
        f"actual prefix realizer: 160 anchors, {len(realizer_word)} parity steps, {deterministic_hops} deterministic next-depth hops",
        f"actual realizer seed bits: {realizer_seed.bit_length()}, endpoint bits: {endpoint.bit_length()}",
        f"genre fixtures: periodic fixed point {fixed}; powers nonperiod certificates {nonperiod_certificates}",
        f"annihilation exercises: zero-code failures after bit 32 = {len(zero_failures)}; powers-code failures = {len(powers_failures)}",
        f"powers deposit-site output bits: zeros={deposit_site_bits.count(0)}, ones={deposit_site_bits.count(1)}",
        "Horn-A exact windows (m,j,r,D): " + repr(margin_rows),
        "mutations rejected: 3/3 (deposit position; lift parity; even-step +1)",
        "scope: finite exact identity/prefix checks only; no asymptotic or L528 conclusion is machine-established",
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("driver_report.txt"),
        help="report destination (default: beside this script)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        lines = run()
    except Exception as exc:
        args.output.write_text(
            f"{STAMP}\nCONFINEMENT DIGIT DRIVER FAIL\n{type(exc).__name__}: {exc}\n",
            encoding="utf-8",
        )
        raise
    args.output.write_text(STAMP + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
