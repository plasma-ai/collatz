"""Replay the joint profile/run obstruction's positive-word witness.

The asset contains signed integer edge counts at K=1, S=8, s=5.
This checker realizes 36 actual positive 110 segments with fixed longest
runs, checks complete-circuit pumps at parameters 0, 1 and 3, and rejects
damaged flow, endpoint and profile data. The uniform K,s proof is analytic.
Standard library and tools only, no solver, no output writes. Full and
quick scopes are identical; expected runtime about ten seconds.
"""

from __future__ import annotations

import copy
import json
import sys
from collections import Counter
from pathlib import Path

from tools import Checker, evidence_parser

SIBLING = (
    Path(__file__).resolve().parents[2]
    / 'L957_odd_multiplier_circulation_lattice/evidence/util'
)
sys.path.insert(0, str(SIBLING))
from carry_graph import bits, carry_state, edges, euler_trail, profile  # noqa: E402
from util.bounded_circuits import (  # noqa: E402
    longest_runs,
    prepare_flow,
    realize,
    saturation,
    walk,
)


def validate(data: dict) -> tuple:
    """Validate the exact signed profile equalities before path realization."""
    memory, prefix, width = (
        data[k] for k in ('memory', 'prefix_length', 'residue_bits')
    )
    if any(type(v) is not int or v < 1 for v in (memory, prefix, width)):
        raise ValueError('positive integer parameters required')
    if prefix < max(memory + 7, width + 3):
        raise ValueError('low prefix does not cover the required memories')
    modulus = 1 << memory
    graph = edges(9, memory)
    root = 9 * modulus - 1
    counts, endpoints, offsets = (data[k] for k in ('counts', 'endpoints', 'offsets'))
    if not counts or not len(counts) == len(endpoints) == len(offsets):
        raise ValueError('empty or inconsistent cycle size')
    if any(type(x) is not int for x in endpoints + offsets):
        raise ValueError('integral endpoints and offsets required')
    pis, pos = [], []
    for row, endpoint in zip(counts, endpoints, strict=True):
        if len(row) != len(graph) or any(type(x) is not int for x in row):
            raise ValueError('signed integral edge counts required')
        if not 0 <= endpoint < 9 * modulus:
            raise ValueError('endpoint outside graph')
        qi, qo, carry = carry_state(endpoint, 9, memory)
        if qi % 2 != 1 or carry not in range(4, 9):
            raise ValueError('positive last-bit boundary failed')
        pi = list(profile((1 << prefix) - 5, memory))
        po = list(profile((1 << (prefix - 3)) - 5, memory))
        pi[-modulus:] = [int(q == qi) for q in range(modulus)]
        for bit in bits(carry):
            po[2 + 2 * qo + bit] += 1
            qo = (2 * qo + bit) % modulus
        po[-modulus:] = [int(q == qo) for q in range(modulus)]
        for count, (vertex, bit, emitted, _) in zip(row, graph, strict=True):
            a, b, _ = carry_state(vertex, 9, memory)
            pi[2 + 2 * a + bit] += count
            po[2 + 2 * b + emitted] += count
        pis.append(pi)
        pos.append(po)
    for j, po in enumerate(pos):
        pi = pis[(j + 1) % len(pis)]
        if any(
            a - b != (9 * offsets[j] if 2 <= c < 2 + 2 * modulus else 0)
            for c, (a, b) in enumerate(zip(po, pi, strict=True))
        ):
            raise ValueError('joint profile equality failed')
    gain = sum(carry_state(q, 9, memory)[2].bit_length() - 3 for q in endpoints)
    if sum(offsets) <= 0 or gain != 18 * modulus * sum(offsets):
        raise ValueError('positive total gain failed')
    return graph, root, pis, pos


def segment(
    order: list[int], endpoint: int, graph: tuple, prefix: int, memory: int
) -> tuple[int, int, tuple[int, ...], tuple[int, ...]]:
    """Decode the whole actual positive words and check their literal orbit."""
    vertex = len(graph) // 2 - 1
    for edge in order:
        if not 0 <= edge < len(graph) or graph[edge][0] != vertex:
            raise ValueError('disconnected path')
        vertex = graph[edge][3]
    if vertex != endpoint:
        raise ValueError('path ends at the wrong boundary')
    carry = carry_state(endpoint, 9, memory)[2]
    incoming = bits((1 << prefix) - 5) + tuple(graph[i][1] for i in order)
    outgoing = (
        bits((1 << (prefix - 3)) - 5) + tuple(graph[i][2] for i in order) + bits(carry)
    )
    if incoming[-1] != 1 or outgoing[-1] != 1:
        raise ValueError('noncanonical endpoint')
    n = int(''.join(map(str, incoming[::-1])), 2)
    y = int(''.join(map(str, outgoing[::-1])), 2)
    x = n
    for parity in (1, 1, 0):
        if x <= 1 or x % 8 == 7 or x % 2 != parity:
            raise ValueError('positive depth-two 110 guard failed')
        x = (3 * x + 1) // 2 if parity else x // 2
    if x != y or y != (9 * n + 5) // 8:
        raise ValueError('actual affine projection failed')
    return n, y, incoming, outgoing


def rejected(data: dict) -> bool:
    """Recognize invalid signed witness data."""
    try:
        graph, root, _, _ = validate(data)
        for row, endpoint in zip(data['counts'], data['endpoints'], strict=True):
            prepare_flow(row, endpoint, root, graph, [])
    except (ValueError, KeyError, TypeError, IndexError):
        return True
    return False


def main() -> int:
    """Check retained data, independent word arithmetic, pumps and mutations."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    data = json.loads(
        (
            Path(__file__).resolve().parent / 'assets/uniform_profile_cycle.json'
        ).read_text()
    )
    graph, root, pis, pos = validate(data)
    k, prefix, width = (
        data[key] for key in ('memory', 'prefix_length', 'residue_bits')
    )
    m = 1 << k
    check.check(
        'declared 36-leg signed cycle and positive complete-circuit gain',
        (k, prefix, width) == (1, 8, 5)
        and len(data['counts']) == 36
        and data['endpoints'] == [17] * 36
        and data['offsets'] == [0] * 35 + [1],
    )
    bound = prefix + k + 64 * m + 16
    setting, endpoint = walk(saturation(k, bound), root, graph)
    emitted = tuple(graph[i][2] for i in setting)
    check.check(
        'closed setting walk attains all four run maxima',
        endpoint == root
        and longest_runs(saturation(k, bound)) == (bound, bound)
        and longest_runs(emitted) == (bound, bound),
    )
    circuit = euler_trail([1] * len(graph), graph, root, root)
    prepared = [
        prepare_flow(row, end, root, graph, setting)
        for row, end in zip(data['counts'], data['endpoints'], strict=True)
    ]
    common = 1 + max(shift + len(cycles) for shift, cycles, _ in prepared)
    coherent = True
    results: dict[int, list[tuple[int, ...]]] = {}
    lengths = []
    for pump in (0, 1, 3):
        joint = []
        for j, item in enumerate(prepared):
            order = realize(item, common, setting, circuit, graph, pump)
            actual_counts = Counter(order)
            coherent &= all(
                actual_counts[i] == value + common + pump
                for i, value in enumerate(data['counts'][j])
            )
            n, y, incoming, outgoing = segment(
                order, data['endpoints'][j], graph, prefix, k
            )
            pn, py = profile(n, k), profile(y, k)
            coherent &= (
                longest_runs(incoming) == longest_runs(outgoing) == (bound, bound)
            )
            coherent &= n % (1 << width) == y % (1 << width) == (-5) % (1 << width)
            coherent &= all(
                observed == signed + (9 * (common + pump) if 2 <= c < 2 + 2 * m else 0)
                for source, target in ((pn, pis[j]), (py, pos[j]))
                for c, (observed, signed) in enumerate(zip(source, target, strict=True))
            )
            coherent &= y.bit_length() == n.bit_length() + 1
            joint.extend((pn, py))
            if pump == 0:
                lengths.append(n.bit_length())
        results[pump] = joint
    check.check(
        '108 actual positive segments, exact flows, fixed runs and uniform pumps',
        coherent,
    )
    check.check(
        'unshifted legs have consecutive lengths and positive final profile shift',
        lengths == list(range(lengths[0], lengths[0] + 36))
        and all(results[0][2 * j + 1] == results[0][2 * j + 2] for j in range(35))
        and results[0][-1] == results[1][0],
        f'r={bound}; common circuits={common}; length range={lengths[0]}..{lengths[-1]}',
    )
    changed = copy.deepcopy(data)
    changed['counts'][0][0] += 1
    check.check('damaged profile flow is rejected', rejected(changed))
    changed = copy.deepcopy(data)
    changed['endpoints'][0] = 0
    check.check('invalid positive endpoint is rejected', rejected(changed))
    changed = copy.deepcopy(data)
    changed['offsets'][-1] = 0
    check.check('missing positive pump is rejected', rejected(changed))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
