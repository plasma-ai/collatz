"""Replay exact positive profile-cycle witnesses for L958.

The retained asset gives positive integer edge multiplicities, not solver
output to trust. This driver reconstructs every Euler trail, actual 110
segment, full carry flush and profile match. It also checks selected loop
insertions. The all-K,s theorem is analytic. Standard library and tools;
no files written, full and quick scopes equal, expected runtime a few seconds.
"""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

SIBLING = (
    Path(__file__).resolve().parents[2]
    / 'L957_odd_multiplier_circulation_lattice/evidence/util'
)
sys.path.insert(0, str(SIBLING))
from carry_graph import bits, carry_state, edges, euler_trail, profile  # noqa: E402


def shortcut(n: int) -> int:
    """Apply the actual shortcut map to a positive integer."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def decode(data: dict) -> tuple[list[dict], list[int]]:
    """Reconstruct all finite positive legs and their exact profile offsets."""
    memory, prefix_length, residue_bits = (
        data['memory'],
        data['prefix_length'],
        data['residue_bits'],
    )
    if (
        type(memory) is not int
        or memory < 1
        or prefix_length < max(memory + 7, residue_bits + 3)
    ):
        raise ValueError('invalid boundary parameters')
    modulus = 1 << memory
    graph = edges(9, memory)
    root = 9 * modulus - 1
    pump_column = 2 + 2 * (modulus - 1) + 1
    inputs = bits((1 << prefix_length) - 5)
    outputs = bits((1 << (prefix_length - 3)) - 5)
    legs = []
    for leg in data['legs']:
        counts, endpoint = leg['counts'], leg['endpoint']
        if any(type(x) is not int or x < 1 for x in counts):
            raise ValueError('positive common-circulation witness required')
        order = euler_trail(counts, graph, root, endpoint)
        qi, _, carry = carry_state(endpoint, 9, memory)
        if qi % 2 != 1 or not 4 <= carry <= 8:
            raise ValueError('positive most significant bit guard failed')
        input_word = inputs + tuple(graph[e][1] for e in order)
        output_word = outputs + tuple(graph[e][2] for e in order) + bits(carry)
        n = int(''.join(map(str, input_word[::-1])), 2)
        y = int(''.join(map(str, output_word[::-1])), 2)
        if input_word[-1] != 1 or output_word[-1] != 1:
            raise ValueError('noncanonical finite word')
        orbit = [n]
        for _ in range(3):
            if orbit[-1] <= 1 or orbit[-1] % 8 == 7:
                raise ValueError('actual segment guard failed')
            orbit.append(shortcut(orbit[-1]))
        if [x % 2 for x in orbit[:3]] != [1, 1, 0] or orbit[-1] != y:
            raise ValueError('actual 110 projection failed')
        if n % (1 << prefix_length) != (1 << prefix_length) - 5:
            raise ValueError('low positive boundary failed')
        if y != (9 * n + 5) // 8:
            raise ValueError('macro arithmetic failed')
        pi, po = profile(n, memory), profile(y, memory)
        legs.append({'n': n, 'y': y, 'input': pi, 'output': po, 'carry': carry})
    if not legs:
        raise ValueError('empty cycle')
    offsets = []
    for i, leg in enumerate(legs):
        following = legs[(i + 1) % len(legs)]
        delta = [a - b for a, b in zip(leg['output'], following['input'], strict=True)]
        if any(value for j, value in enumerate(delta) if j != pump_column):
            raise ValueError('non-pump profile coordinates fail to match')
        offsets.append(delta[pump_column])
    gain = sum(offsets)
    lengths = sum(leg['y'].bit_length() - leg['n'].bit_length() for leg in legs)
    flush_gains = sum(leg['carry'].bit_length() - 3 for leg in legs)
    if gain <= 0 or gain != lengths or gain != flush_gains or gain != data['gain']:
        raise ValueError('positive profile gain failed')
    return legs, offsets


def rejected(data: dict) -> bool:
    """Recognize a witness that violates a replay obligation."""
    try:
        decode(data)
    except (ValueError, KeyError, IndexError, TypeError):
        return True
    return False


def main() -> int:
    """Replay the retained cycle, selected pumps and deliberate mutations."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    data = json.loads(
        (
            Path(__file__).resolve().parent / 'assets/macro_profile_cycle.json'
        ).read_text()
    )
    legs, offsets = decode(data)
    memory = data['memory']
    modulus = 1 << memory
    pump = 2 + 2 * (modulus - 1) + 1
    check.check(
        'stated four-leg parameters, positive Euler flows and exact profiles',
        (data['memory'], data['prefix_length'], data['residue_bits'], data['gain'])
        == (3, 10, 7, 1)
        and [leg['n'].bit_length() for leg in legs] == [62154, 61620, 61926, 61930]
        and offsets == [534, -306, -4, -223],
    )
    all_insertions = True
    for leg in legs:
        for r in (0, 1, 2, 7, 19):
            n = ((leg['n'] + 5) << r) - 5
            y = ((leg['y'] + 5) << r) - 5
            orbit = [n]
            for _ in range(3):
                all_insertions &= orbit[-1] > 1 and orbit[-1] % 8 != 7
                orbit.append(shortcut(orbit[-1]))
            all_insertions &= orbit[-1] == y
            pi, po = profile(n, memory), profile(y, memory)
            all_insertions &= all(
                a - b == (r if j == pump else 0)
                for j, (a, b) in enumerate(zip(pi, leg['input'], strict=True))
            )
            all_insertions &= all(
                a - b == (r if j == pump else 0)
                for j, (a, b) in enumerate(zip(po, leg['output'], strict=True))
            )
            mask = (1 << data['residue_bits']) - 1
            all_insertions &= n & mask == (-5) & mask and y & mask == (-5) & mask
    check.check(
        'all-one insertions preserve profiles, low residues and actual guards',
        all_insertions,
    )
    partial = [0]
    for offset in offsets:
        partial.append(partial[-1] + offset)
    start = max(0, -min(partial))
    parameter = start
    stitched = True
    for i in range(2 * len(legs)):
        leg, following = legs[i % len(legs)], legs[(i + 1) % len(legs)]
        next_parameter = parameter + offsets[i % len(legs)]
        if next_parameter < 0:
            stitched = False
            break
        y = ((leg['y'] + 5) << parameter) - 5
        n = ((following['n'] + 5) << next_parameter) - 5
        stitched &= profile(y, memory) == profile(n, memory)
        parameter = next_parameter
    check.check(
        'two complete abstract profile circuits gain the stated length',
        stitched and parameter == start + 2 * data['gain'],
    )
    changed = copy.deepcopy(data)
    changed['legs'][0]['counts'][0] += 1
    check.check('altered flow multiplicity is rejected', rejected(changed))
    changed = copy.deepcopy(data)
    changed['legs'][0]['endpoint'] = 0
    check.check('nonpositive final-bit boundary is rejected', rejected(changed))
    changed = copy.deepcopy(data)
    changed['gain'] += 1
    check.check('incorrect cycle gain is rejected', rejected(changed))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
