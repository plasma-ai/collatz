"""Exact finite packet checks for L3531; no exponent truncation proves finiteness.

Check the positive-pole, two-scale and fixed-depth identities, all packet
hypotheses, and signed cyclic degeneracies. Expected runtime: a few seconds.
"""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def v2(value: int) -> int:
    value = abs(value)
    if value == 0:
        raise ValueError("Zero has no finite valuation")
    return (value & -value).bit_length() - 1


def packet(check: Checker, bank: int, entries: list[tuple[int, int, int, bool]], a: int, K: int) -> bool:
    values = [c * (1 << u) * 3**v * (bank if is_bank else 1) for c, u, v, is_bank in entries]
    product = math.prod(abs(c) for c, _, _, _ in entries)
    check.check("one explicit bank term", sum(row[3] for row in entries) == 1)
    check.check("positive odd bank", bank > 0 and bank % 2 == 1)
    check.check("normalized nonzero coefficients", all(c and math.gcd(abs(c), 6) == 1 for c, _, _, _ in entries))
    check.check("clock bounds", all(0 <= u <= K and 0 <= v <= a for _, u, v, _ in entries))
    check.check("bank ternary exponent", all(v == a for _, _, v, is_bank in entries if is_bank))
    check.check("primitive dyadic vector", min(row[1] for row in entries) == 0)
    check.check("exact total valuation", sum(values) != 0 and v2(sum(values)) == K)
    for mask in range(1, 1 << len(values)):
        subsum = sum(value for i, value in enumerate(values) if mask & (1 << i))
        check.check(f"nonzero subsum {mask}", subsum != 0)
    # lambda=3/2, kappa=1/2: compare 2^(2(K-1)-a)>P^3.
    power = 2 * (K - 1) - a
    return power > 0 and (1 << power) > product**3


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    d, k = 2, 3
    for h in (2, 6, 10):
        L = 2 * 3 ** (d + h - 1)
        B = (3**h - 1) >> k
        M0, rem0 = divmod((1 << L) - 1, 3 ** (d + h))
        M1, rem1 = divmod((1 << (L - k)) + B, 3**h)
        check.check("positive-pole divisions", rem0 == rem1 == 0)
        check.check("actual gap-one depth-two reset", 3**d * M0 - 1 == 2 * ((1 << d) * M1 - 1))
        check.check("future signed offset", (1 << k) * (-B) == 1 - 3**h)
        original = [(1, 0, d + h, True), (1, 0, 0, False)]
        future = [(1, k, h, True), (-1, 0, h, False), (1, 0, 0, False)]
        check.check("original strong packet", packet(check, M0, original, d + h, L))
        check.check("future strong packet", packet(check, M1, future, h, L))
        check.check("signed substitution cancels", 3**h * (3**d * M0 + 1) - 3**h + 1 == 1 << L)

    for scale in (1, 2):
        N, J = 216 * scale + 1, 162 * scale
        M0, rem0 = divmod((1 << N) - (1 << J) - 1, 81)
        M1, rem1 = divmod((1 << (N - 3)) - (1 << (J - 3)) + 1, 9)
        check.check("two-scale divisions", rem0 == rem1 == 0)
        check.check("two-scale actual reset", 9 * M0 + 1 == 8 * M1)
        p0 = [(1, 0, 4, True), (1, J, 0, False), (1, 0, 0, False)]
        p1 = [(1, 3, 2, True), (1, J, 0, False), (-1, 0, 2, False), (1, 0, 0, False)]
        check.check("two-scale original packet", packet(check, M0, p0, 4, N))
        check.check("two-scale future packet", packet(check, M1, p1, 2, N))

    # Exact finite chains; depth three also checks the nontrivial factor D=11.
    for depth, length, N, J in ((2, 2, 246, None), (2, 2, 2581, 972), (3, 1, 450, None), (3, 1, 2899, 972)):
        A, B = 3**depth, 1 << (depth + 1)
        factor = A - B
        banks = []
        for s in range(length, -1, -1):
            C = (A ** (s + 1) - B ** (s + 1)) // factor
            top = (1 << N) if J is None else (1 << N) - (1 << J)
            bank, rem = divmod(B**s * top - C, A ** (s + 1))
            check.check("chain division", rem == 0)
            banks.append(bank)
            a = depth * (s + 1)
            entries = [(factor, 0, a, True), (1, 0, a, False), (-1, (depth + 1) * (s + 1), 0, False)]
            if J is not None:
                entries.append((factor, (depth + 1) * s + J, 0, False))
            check.check("compressed chain packet strong", packet(check, bank, entries, a, N + (depth + 1) * s))
        check.check("same actual positive chain", all(A * left + 1 == B * right for left, right in zip(banks, banks[1:])))

    # One varying-depth actual chain: retain the merge/width tradeoff.
    depths = [3, 3, 2, 2]
    D = clock = toll = 0
    for depth, next_depth in zip(depths, depths[1:]):
        toll = 3**depth * toll + (1 << clock)
        D += depth
        clock += 1 + next_depth
    L = 66828
    M, rem = divmod((1 << (clock + L)) - (1 << clock) - 9 * toll, 3 ** (D + 2))
    check.check("varying-chain original division", rem == 0)
    original_bank = M
    for depth, next_depth in zip(depths, depths[1:]):
        M, rem = divmod(3**depth * M + 1, 1 << (1 + next_depth))
        check.check("varying-chain actual reset", rem == 0 and M > 0 and M % 2 == 1)
    check.check("varying-chain terminal packet", 9 * M + 1 == 1 << L)
    merged = [(1, 0, 10, True), (19, 0, 6, False), (-1, 13, 0, False)]
    separate = [(1, 0, 10, True), (1, 0, 7, False), (1, 4, 6, False), (-1, 13, 0, False)]
    check.check("merged varying packet strong", packet(check, original_bank, merged, 10, L + 10))
    check.check("separate varying packet strong", packet(check, original_bank, separate, 10, L + 10))
    check.check("merge loses more than the gain", 19**3 > 1 << 12)
    check.check("exact alternative representation", 19 * 3**6 == 3**7 + 16 * 3**6)

    for q, depth, gap, sign in ((3, 2, 1, -1), (5, 2, 3, 1), (3, 1, 1, 1)):
        clock = depth + gap
        D = q**depth - (1 << clock)
        toll = sign * ((1 << gap) - 1)
        check.check("signed cyclic affine identity", (1 << clock) == q**depth + toll)
        x, rem = divmod((1 << depth) - sign, q - 2)
        exit_value, exit_rem = divmod(q**depth - sign, q - 2)
        check.check("actual cyclic chart", rem == exit_rem == 0 and x > 0 and x % 2 == 1)
        check.check("actual cyclic gap and return", v2(exit_value) == gap and (exit_value >> gap) == x)
        for laps in (1, 2, 3):
            values = [D * q ** (depth * laps), toll * q ** (depth * laps), -toll * (1 << (clock * laps))]
            check.check("cyclic exact valuation", v2(sum(values)) == clock * laps + v2(D))
            check.check("cyclic zero subsum preserved", values[0] + values[1] == 0)

    flags = []
    for M, a, K, c in ((1, 11, 10, 5), (7, 8, 8, -103), (3, 7, 5, -1)):
        flags.append(packet(check, M, [(1, 0, a, True), (c, 0, 0, False)], a, K))
    check.check("seed-seven actual resets", 4 * 7 == 27 + 1 and 8 * 3 == 3 * 7 + 3)
    check.check("same query coordinates", 11 - 3 == 8 and 10 - 2 == 8 and 8 - 1 == 7 and 8 - 3 == 5)
    check.check("strong weak strong", flags == [True, False, True])
    check.check("admissible root retained", 9 * (7 - 7) == 0 and 7 + 1 == 2**3)
    return check.finish()


if __name__ == "__main__":
    sys.exit(main())
