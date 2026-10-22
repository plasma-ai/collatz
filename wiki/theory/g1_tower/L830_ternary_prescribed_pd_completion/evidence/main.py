"""Exact finite evidence for L830's ternary-prescribed pd completion.

Run from the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L830_ternary_prescribed_pd_completion/evidence/main.py

Domain: every length-3..7 word starting in 1 with at least three ones,
A=0..3, and every residue modulo 3^A. Exact integers; stdlib and tools.
Default and --quick agree; a few seconds expected; no files written.
The universal conclusion is the written proof, not the finite grid.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply one actual shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return the exact binary run depth of a positive seed."""
    return ((x + 1) & -(x + 1)).bit_length() - 1


def pd_positions(scores: list[int]) -> list[int]:
    """Find suffix maxima of a score list with a separately certified tail."""
    maximum = scores[-1]
    answer = []
    for i in reversed(range(len(scores))):
        maximum = max(maximum, scores[i])
        if scores[i] == maximum:
            answer.append(i)
    return list(reversed(answer))


def main() -> int:
    """Check the stated finite word and residue grid."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    checks.check('global cutoff factor', 27**20 < 2**96)
    checks.check('strict minimum tail bound', 8 * 27**3 < 64**3)
    residue_ok = branch_ok = bound_ok = inventory_ok = True
    words = cases = 0
    for length in range(3, 8):
        for tail in product('01', repeat=length - 1):
            word = '1' + ''.join(tail)
            ones = word.count('1')
            if ones < 3:
                continue
            words += 1
            carry = 0
            for i, bit in enumerate(map(int, word)):
                carry = 3**bit * carry + bit * 2**i
            profile = [0] * (length + 1)
            for i in reversed(range(length)):
                profile[i] = profile[i + 1] + 1 if word[i] == '1' else 0
            expected = pd_positions([3 * d - 2 * i for i, d in enumerate(profile)])
            for order in range(4):
                padding = 3 * (ones + order)
                total = length + padding
                binary = 1 << total
                ternary = 3**order
                residue = -carry * pow(3**ones, -1, binary) % binary
                for target in range(ternary):
                    cases += 1
                    seed = residue + binary * (
                        (target - residue) * pow(binary, -1, ternary) % ternary
                    )
                    residue_ok &= (
                        seed % binary == residue
                        and seed % ternary == target
                        and 0 < seed < binary * ternary
                    )
                    x = seed
                    for bit in word + '0' * padding:
                        branch_ok &= x % 2 == int(bit)
                        x = step(x)
                    q = x
                    bound_ok &= (
                        q * binary == 3**ones * seed + carry
                        and 1 <= q <= 3 ** (ones + order)
                        and seed.bit_length() <= 4 * length + 5 * order
                        and (q + 1) ** 3 < 1 << (2 * padding)
                    )

                    # seed+1 <= 2^(total+2*order). At N below, the
                    # global bound is <2^(-total-2*order-4*length),
                    # hence <2^(-2*length), for the entire later tail.
                    cutoff = 20 * (total + 2 * order + length)
                    x = seed
                    scores = []
                    for i in range(cutoff + 1):
                        scores.append(3 * depth(x) - 2 * i)
                        x = step(x)
                    observed = [i for i in pd_positions(scores) if i <= length]
                    inventory_ok &= observed == expected

    # At length L there are 2^(L-1)-L words with at least three ones.
    expected_words = sum(2 ** (length - 1) - length for length in range(3, 8))
    checks.check('complete word domain', words == expected_words == 99)
    checks.check('complete residue domain', cases == 40 * expected_words)
    checks.check('both coprime congruences and positive representatives', residue_ok)
    checks.check('every prescribed branch is actual', branch_ok)
    checks.check('endpoint, length and infinite-tail bounds', bound_ok)
    checks.check('pd inventory matches a second certified cutoff', inventory_ok)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
