#!/usr/bin/env python3
"""Independent exact checks for the repetition-length-rigidity lot.

This does not scan terminating forward orbits.  It constructs each finite
parity cylinder directly, one dyadic residue bit at a time, from the affine
numerator congruence.  The cylinder construction is therefore disjoint from
the frozen evidence leg's odd-seed orbit scan.
"""

from __future__ import annotations

import argparse


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_bits(x: int, length: int) -> tuple[list[int], list[int]]:
    values = [x]
    bits: list[int] = []
    for _ in range(length):
        bits.append(x & 1)
        x = shortcut(x)
        values.append(x)
    return bits, values


def cylinder_residue(bits: list[int]) -> int:
    """Unique r mod 2^N realizing ``bits``, via affine congruences.

    Before bit i, T^i(x)=(3^o*x+c)/2^i.  Adding 2^i to x flips the
    numerator quotient's parity because 3^o is odd.
    """

    r = 0
    odd_count = 0
    c = 0
    for i, wanted in enumerate(bits):
        numerator = 3**odd_count * r + c
        assert numerator % (1 << i) == 0
        present = (numerator >> i) & 1
        if present != wanted:
            r += 1 << i
        numerator = 3**odd_count * r + c
        assert ((numerator >> i) & 1) == wanted
        if wanted:
            c = 3 * c + (1 << i)
            odd_count += 1
    return r


def v2_nonzero(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is not finite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def repeated_cylinder_checks() -> tuple[int, int, tuple[int, int, str, int]]:
    cases = 0
    exact_sharpness = 0
    first_red: tuple[int, int, str, int] | None = None
    for length in range(1, 5):
        for block_number in range(1 << length):
            block = [
                (block_number >> (length - 1 - i)) & 1
                for i in range(length)
            ]
            block_text = "".join(map(str, block))
            for copies in range(2, 5):
                bits = block * copies
                depth = length * copies
                modulus = 1 << depth
                residue = cylinder_residue(bits)

                # The two adjacent completions differ by 2^depth.  Their
                # first-block differences differ by an odd multiple of
                # 2^(L(j-1)), so exactly one has the minimal allowed v2.
                candidates = [residue, residue + modulus]
                if candidates[0] == 0:
                    candidates[0] += 2 * modulus
                found = None
                for x in candidates:
                    seen, values = orbit_bits(x, depth)
                    assert seen == bits
                    delta = values[length] - values[0]
                    assert delta % (1 << (length * (copies - 1))) == 0
                    if delta and v2_nonzero(delta) == length * (copies - 1):
                        found = (x, delta)
                assert found is not None
                cases += 1
                exact_sharpness += 1
                if first_red is None:
                    first_red = (length, copies, block_text, found[1])
    assert first_red is not None
    return cases, exact_sharpness, first_red


def sharpened_110_checks() -> int:
    checked = 0
    block = [1, 1, 0]
    for copies in range(1, 21):
        x = 8**copies - 5
        bits, values = orbit_bits(x, 3 * copies)
        assert bits == block * copies
        assert x + 5 == 8**copies
        assert values[-1] + 5 == 9**copies
        checked += 1
    return checked


def macro_checks() -> tuple[str, str, list[int], list[int], int, int]:
    def b(m: int) -> str:
        return "10" + "110" * m

    p = b(3) + b(4)
    q = b(4) + b(3)
    assert len(p) == len(q) == 25
    assert p.count("1") == q.count("1") == 16
    differing_positions = [i for i, (u, v) in enumerate(zip(p, q)) if u != v]
    assert differing_positions == [12, 13]

    # Depth letters are the odd-run lengths ending at successive zeroes.
    def depths(word: str) -> list[int]:
        out: list[int] = []
        run = 0
        for bit in word:
            if bit == "1":
                run += 1
            else:
                out.append(run)
                run = 0
        assert run == 0
        return out

    pd = depths(p)
    qd = depths(q)
    assert len(pd) == len(qd) == 9
    assert pd.count(1) == qd.count(1) == 2
    assert set(pd + qd) == {1, 2}

    anchor_drops = {
        5 * d + 2 - 3 * nxt for d in (1, 2) for nxt in (1, 2)
    }
    depth_one_margins = {7 - 3 * nxt for nxt in (1, 2)}
    assert min(anchor_drops) == 1
    assert depth_one_margins == {1, 4}
    assert 3**16 > 2**25
    assert 2**84 < 3**53
    assert 2**125 > 5**53
    return (
        p,
        q,
        differing_positions,
        sorted(depth_one_margins),
        min(anchor_drops),
        len(pd),
    )


def gap_sum_control() -> tuple[int, int]:
    left = 5 + 6 + 7
    right = 18
    assert left == right
    return left, right


def exact_crossover(seed_bits: int) -> tuple[int, int]:
    """Least k where shifted demand beats the exact worst-case supply."""

    for k in range(2, seed_bits.bit_length() + 4):
        n = 1 << k
        # 8^(n-1) > (2^S+7)*(9/8)^n, with denominators cleared.
        if 8 ** (2 * n - 1) > ((1 << seed_bits) + 7) * 9**n:
            if k > 2:
                prior = 1 << (k - 1)
                assert (
                    8 ** (2 * prior - 1)
                    <= ((1 << seed_bits) + 7) * 9**prior
                )
            return k, n
    raise AssertionError("bounded crossover search exhausted")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--require-stronger",
        action="store_true",
        help="red input: demand the false exponent 2^(Lj)",
    )
    args = parser.parse_args()

    cases, exact, red = repeated_cylinder_checks()
    length, copies, block, delta = red
    print(
        "CYLINDER_LAW"
        f" cases={cases} exact_minimal_valuations={exact}"
        " lengths=1..4 copies=2..4"
    )
    print(
        "STRONGER_RED_WITNESS"
        f" L={length} j={copies} w={block} delta={delta}"
        f" v2={v2_nonzero(delta)} required_false={length * copies}"
    )

    sharp = sharpened_110_checks()
    print(
        "SHARP_110"
        f" cases={sharp} first_x={8 - 5} last_x={8**20 - 5}"
        f" last_terminal_shift={9**20}"
    )

    p, q, differences, clearances, min_drop, depth_length = macro_checks()
    print(
        "MACRO_MEMBER"
        f" P={p} Q={q} parity_length={len(p)} ones=16"
        f" depth_length={depth_length} depth_one_count=2"
        f" differing_positions={','.join(map(str, differences))}"
        f" clearances={','.join(map(str, clearances))}"
        f" min_anchor_drop={min_drop}"
    )
    print(
        "CERTIFICATES"
        f" 3^16={3**16} 2^25={2**25}"
        f" 2^84={2**84} 3^53={3**53}"
        f" 2^125={2**125} 5^53={5**53}"
    )

    left, right = gap_sum_control()
    print(f"GAP_SUM_COUNTERCONTROL left={left} right={right} equal=1")
    crossovers = [exact_crossover(seed_bits) for seed_bits in (64, 1024, 10**6)]
    print(
        "EXACT_CROSSOVERS"
        f" S64_k={crossovers[0][0]} S64_n={crossovers[0][1]}"
        f" S1024_k={crossovers[1][0]} S1024_n={crossovers[1][1]}"
        f" S1000000_k={crossovers[2][0]} S1000000_n={crossovers[2][1]}"
    )

    if args.require_stronger:
        print(
            "REJECTED_RED_INPUT"
            " requested=2^(L*j)_divides_delta"
            f" witness_L={length} witness_j={copies} witness_w={block}"
        )
        return 1

    print("LOT4_INDEPENDENT_CORE_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
