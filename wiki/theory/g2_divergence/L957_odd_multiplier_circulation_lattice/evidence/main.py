"""Finite exact controls for L957; the uniform lattice theorem is proved in prose.

Run from the repository root with uv run --no-sync python <this path>.
The full and quick modes check a=3,5,9,15 and K=1,...,5, plus literal
multiplication at inputs 1,...,511. Standard library and tools only;
no files are written. Expected runtime is a few seconds.
"""

from __future__ import annotations

from collections import Counter
from math import isqrt

from util.carry_graph import (
    annihilator_rows,
    bits,
    carry_state,
    edges,
    modular_rank,
    reachable,
)

from tools import Checker, evidence_parser


def main() -> int:
    """Run the declared finite graph and multiplication controls."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    prime = 1_000_003
    check.check(
        'rank field is prime', all(prime % d for d in range(2, isqrt(prime) + 1))
    )
    for multiplier in (3, 5, 9, 15):
        for memory in range(1, 6):
            modulus = 1 << memory
            size = multiplier * modulus
            graph = edges(multiplier, memory)
            label = f'a={multiplier}, K={memory}'
            check.check(
                f'{label}: strong connectivity',
                reachable(size, graph) == set(range(size))
                and reachable(size, graph, True) == set(range(size)),
            )
            incoming = Counter(edge[3] for edge in graph)
            check.check(
                f'{label}: uniform circulation',
                incoming == dict.fromkeys(range(size), 2),
            )
            pin = Counter(r // multiplier for r in range(2 * size))
            pout = Counter(r % (2 * modulus) for r in range(2 * size))
            check.check(
                f'{label}: equal uniform projections',
                pin == pout == dict.fromkeys(range(2 * modulus), multiplier),
            )
            exact = True
            for r, (source, bit, output, target) in enumerate(graph):
                qi, qo, carry = carry_state(source, multiplier, memory)
                after = carry_state(target, multiplier, memory)
                exact &= after == (
                    (2 * qi + bit) % modulus,
                    (2 * qo + output) % modulus,
                    (multiplier * bit + carry) // 2,
                )
                exact &= output == (multiplier * bit + carry) % 2
                input_edge, output_edge = r // multiplier, r % (2 * modulus)
                exact &= input_edge % modulus == source // multiplier
                exact &= input_edge // 2 == target // multiplier
                exact &= output_edge % modulus == source % modulus
                exact &= output_edge // 2 == target % modulus
            check.check(f'{label}: incidence and literal carry projection', exact)
            rank = modular_rank(annihilator_rows(multiplier, memory), prime)
            check.check(
                f'{label}: finite annihilator rank', rank == (multiplier + 2) * modulus
            )
        correct = True
        omitted_flush_fails = False
        for n in range(1, 512):
            carry = 0
            output = []
            for bit in bits(n):
                output.append((multiplier * bit + carry) % 2)
                carry = (multiplier * bit + carry) // 2
            partial = sum(bit << i for i, bit in enumerate(output))
            omitted_flush_fails |= partial != multiplier * n
            if carry:
                output.extend(bits(carry))
            correct &= sum(bit << i for i, bit in enumerate(output)) == multiplier * n
        check.check(f'a={multiplier}: literal positive products', correct)
        check.check(
            f'a={multiplier}: missing carry flush is detected', omitted_flush_fails
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
