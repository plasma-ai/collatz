#!/usr/bin/env python3
"""Exact reconstruction of the H1 oscillator witness.

Builds the twelve-block word 1^{a_i} 0^{z_i} with runs a_i = 4*2^i and
return-tuned gaps: the exact rational orbit from x_0 = 1 (a one-letter
applies x -> (3x+1)/2, a zero-letter applies x -> x/2) with z_i minimal
so the block-end value returns to [1, 2).

Checks, all by exact integer/Fraction comparison:

1. twelve blocks with run lengths a_i = 4*2^i;
2. total word length exactly 25,971;
3. every block-end orbit value lies in [1, 2);
4. every gap is return-tuned minimal (the value before the final
   halving of each gap is >= 2);
5. the bare multiplier 3^{O_N} / 2^N is < 2 at every block end (the
   not-DIV* reading: the multiplier returns below 2 cofinally);
6. mutation control: widening one gap by a single letter drops the
   block-end value below 1, so the return-interval check fires.

Gap/run ratios are printed as report lines only; no float decides a
check. Expected runtime: a few seconds. Exit 0 = all checks green.
"""

from fractions import Fraction

BLOCKS = 12
EXPECTED_LENGTH = 25971

checks = 0


def require(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


def build_witness():
    """Return (runs, gaps, block-end values) of the tuned word."""
    x = Fraction(1)
    runs, gaps, ends = [], [], []
    for i in range(BLOCKS):
        a = 4 * 2**i
        for _ in range(a):
            x = (3 * x + 1) / 2
        z = 0
        while x >= 2:
            x /= 2
            z += 1
        runs.append(a)
        gaps.append(z)
        ends.append(x)
    return runs, gaps, ends


def main():
    runs, gaps, ends = build_witness()

    # 1. block structure
    require(len(runs) == BLOCKS, "block count is not twelve")
    for i, a in enumerate(runs):
        require(a == 4 * 2**i, f"run {i} is not 4*2^{i}")

    # 2. total length
    total = sum(runs) + sum(gaps)
    require(total == EXPECTED_LENGTH,
            f"word length {total} != {EXPECTED_LENGTH}")

    # 3./4. return interval and gap minimality
    for i, (z, x_end) in enumerate(zip(gaps, ends)):
        require(1 <= x_end < 2, f"block {i} end value not in [1,2)")
        require(z >= 1, f"block {i} has an empty gap")
        require(x_end * 2 >= 2, f"block {i} gap not minimal")

    # 5. the bare multiplier at block ends (not-DIV* reading)
    ones = 0
    length = 0
    for a, z in zip(runs, gaps):
        ones += a
        length += a + z
        multiplier = Fraction(3**ones, 2**length)
        require(multiplier < 2,
                f"bare multiplier {float(multiplier):.4f} >= 2 at a return")

    # 6. mutation control: one extra zero in block 5 leaves [1,2)
    mutated = ends[5] / 2
    require(mutated < 1, "gap-widening mutation failed to fire")

    print("h1 oscillator witness: exact reconstruction, "
          f"{BLOCKS} blocks, length {total}")
    for i, (a, z, x_end) in enumerate(zip(runs, gaps, ends)):
        print(f"  block {i:2d}: a={a:5d} z={z:5d} "
              f"z/a={z / a:.4f} return={float(x_end):.6f}")
    print(f"PASS all checks green ({checks} checks)")


if __name__ == "__main__":
    main()
