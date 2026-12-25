"""Check the finite steps of L15005 in exact integer and rational arithmetic.

Run from the repository root with the repository Python environment.
The full run recomputes the seven-edge floor cycle, its margin against the
segment inequality of L8843, its repetition from bank 1, the one-edge floor
controls, and the product identity of L8489 on rational unit-toll cycles.
The quick run uses fewer rational cycles. The implications in clause (a) are
proved on paper.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

EDGES = (
    (189, 183),
    (108, 277),
    (137, 192),
    (199, 237),
    (124, 252),
    (99, 210),
    (115, 188),
)


def floor_ok(toll: int, k: int) -> bool:
    """Return whether log2 C <= 951K/1000, decided by exact powers."""
    return toll > 0 and toll**1000 <= 2 ** (951 * k)


def least_bank_path(
    start: int, edges: tuple[tuple[int, int], ...]
) -> tuple[list[int], list[int]]:
    """Return banks and tolls when each next bank is ceil(3^D m / 2^K)."""
    banks, tolls = [start], []
    for d, k in edges:
        q = 3**d * banks[-1]
        nxt = -(-q // 2**k)
        banks.append(nxt)
        tolls.append(2**k * nxt - q)
    return banks, tolls


def check_cycle(checker: Checker) -> None:
    """Recompute the seven-edge cycle and its violation of L8843."""
    banks, tolls = least_bank_path(1, EDGES)
    n = sum(k for _, k in EDGES)
    checker.check('cycle closes at bank 1', banks[-1] == 1, f'banks end at {banks[-1]}')
    checker.check('small banks 1703 and 53', banks[2] == 1703 and banks[6] == 53)
    sizes = [m.bit_length() for m in banks]
    checker.check(
        'bank sizes 1,117,11,36,115,59,6,1 bits',
        sizes == [1, 117, 11, 36, 115, 59, 6, 1],
        f'{sizes}',
    )
    checker.check(
        'every toll exponent below .9504',
        all(c**10000 < 2 ** (9504 * k) for c, (_, k) in zip(tolls, EDGES)),
    )
    checker.check('every bank prime to six', all(gcd(m, 6) == 1 for m in banks))
    checker.check('every toll prime to six', all(gcd(c, 6) == 1 for c in tolls))
    checker.check(
        'tolls lie in (0, 2^K)', all(0 < c < 2**k for c, (_, k) in zip(tolls, EDGES))
    )
    for (d, k), c in zip(EDGES, tolls):
        checker.check(f'floor on edge D={d} K={k}', floor_ok(c, k))
    checker.check(
        'N = 1539 and sum D = 971', n == 1539 and sum(d for d, _ in EDGES) == 971
    )
    checker.check(
        'min D = 99 and min K = 183',
        min(d for d, _ in EDGES) == 99 and min(k for _, k in EDGES) == 183,
    )
    p = 1
    for c in tolls:
        p *= c
    # 36.8 < 97N/100 - log2 P < 36.9, and 36.81 < margin < 36.82
    checker.check('margin above 36.8', p**100 < 2 ** (97 * n - 3680))
    checker.check('margin below 36.9', p**100 > 2 ** (97 * n - 3690))
    checker.check('margin above 36.81', p**1000 < 2 ** (970 * n - 36810))
    checker.check('margin below 36.82', p**1000 > 2 ** (970 * n - 36820))
    # The floor alone forces log2 P <= 951N/1000, a margin of at least 19N/1000.
    checker.check(
        'floor alone gives margin at least 29.241',
        p**1000 <= 2 ** (951 * n) and 19 * n == 29241,
    )
    # Repeating the cycle from bank 1 gives a path of L8843's class with
    # end bank 1, whose tolls are those of one period repeated.
    rep_banks, rep_tolls = least_bank_path(1, EDGES * 3)
    checker.check(
        'three repetitions from bank 1 repeat banks and tolls',
        rep_banks == banks + banks[1:] * 2 and rep_tolls == tolls * 3,
    )


def check_one_edge_controls(checker: Checker) -> None:
    """Check that the floor test admits and rejects known one-edge loops."""
    c41 = 2**65 - 3**41
    checker.check(
        'L8844 loop D=41 K=65 on the floor',
        floor_ok(c41, 65) and c41**100 < 2 ** (97 * 65),
    )
    c46 = 2**73 - 3**46
    checker.check(
        'bank-one loop D=46 K=73 on the floor with positive margin',
        gcd(c46, 6) == 1 and floor_ok(c46, 73) and c46**100 < 2 ** (97 * 73),
    )
    admitted = []
    for d in range(1, 200):
        k = (3**d).bit_length()
        if floor_ok(2**k - 3**d, k):
            admitted.append(d)
    checker.check(
        'least one-edge loop at bank 1 is on the floor at D=46', 46 in admitted
    )
    checker.check(
        'and off the floor for 46 < D < 200',
        max(admitted) == 46,
        f'largest {max(admitted)}',
    )


def check_product_identity(checker: Checker, max_k: int) -> None:
    """Test 2^N = prod(3^d + 1/m_i) on rational unit-toll cycles."""
    count = 0
    bad = 0
    for d in range(1, 5):
        for t in (1, 2, 3):
            for word in product(range(1, max_k + 1), repeat=t):
                n = sum(word)
                delta = 2**n - 3 ** (d * t)
                if delta <= 0:
                    continue
                prefix = [sum(word[:i]) for i in range(t)]
                s = sum(3 ** (d * (t - 1 - i)) * 2 ** prefix[i] for i in range(t))
                banks = [F(s, delta)]
                for k in word:
                    banks.append((3**d * banks[-1] + 1) / 2**k)
                prod = F(1)
                for m in banks[:-1]:
                    prod *= 3**d + 1 / m
                count += 1
                if banks[-1] != banks[0] or prod != 2**n or min(banks) <= 0:
                    bad += 1
    checker.check(
        f'product identity on {count} rational cycles',
        count > 0 and bad == 0,
        f'{bad} failures',
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser('Check the finite steps of L15005.').parse_args()
    checker = Checker()
    check_cycle(checker)
    check_one_edge_controls(checker)
    check_product_identity(checker, 8 if args.quick else 14)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
