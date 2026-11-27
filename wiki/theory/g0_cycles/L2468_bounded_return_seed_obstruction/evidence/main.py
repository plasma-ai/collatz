"""Rebuild every bounded periodic seed and certify infinite macro escape.

Default and --quick have the same domain. A cap or an unresolved trajectory
fails; it is never interpreted as an infinite-escape certificate.
"""
from pathlib import Path
from collections import Counter
from math import gcd
import json
import sys
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from checking import CHECK, need
from state_rows import native_cycles, emit, P, WORDS, check_row
from escape import escaped


def main():
    evidence_parser(__doc__).parse_args()
    native = {b: native_cycles(b) for b in range(1, 32, 2) if b % 3}
    counts = Counter()
    max_path = 0
    certificates = []
    for b, cycles in native.items():
        for a in range(1, 128, 2):
            if a % 3 == 0 or gcd(a, b) != 1:
                continue
            for d in range(-2, 7):
                for cycle in cycles:
                    for z in cycle:
                        seed = (d, 5 * a * 3**max(-d, 0) - z * 3**max(d, 0))
                        state = seed
                        for _ in range(len(cycle) // 3):
                            state, _ = emit(a, b, state, P)
                        need(state == seed, 'exact P-periodic seed')
                        for word in WORDS:
                            check_row(a, b, seed, word)
                        verdict, detail = escaped(a, b, seed)
                        need(verdict in ('identity', 'half_line', 'wrong_period'), 'complete escape certificate')
                        counts[verdict] += 1
                        max_path = max(max_path, len(detail.get('path', ())))
                        certificates.append(dict(a=a, b=b, seed=seed, verdict=verdict, detail=detail))
    need(dict(counts) == {'identity': 1, 'half_line': 22772, 'wrong_period': 1176}, 'all bounded seeds classified')
    need(max_path <= 2, 'two-macro certificate horizon')
    need(any(len(c) // 3 == 2 for c in native[17]), 'period-two native seeds')
    need(any(len(c) // 3 == 4 for c in native[29]), 'period-four native seeds')
    need(any(len(c) // 3 == 3 for c in native[31]), 'period-three native seeds')
    # Separate finite boundary-set first test; no unbounded dictionary claim.
    root = HERE.parents[4]
    source = root / 'wiki/research/g0_cycles/integral_return_folding/evidence/assets/memory5.json'
    cores = json.loads(source.read_text())['folds']
    cores += [dict(mu=7, states=[(1, 5), (2, 2)]),
              dict(mu=23, states=[(2, -50), (2, -65), (3, -74), (3, -68)]),
              dict(mu=211, states=[(4, -565), (4, -436), (4, -430), (4, -355),
                                   (5, -646), (5, -598), (5, -592), (5, -436)])]
    marker = (1,) + (1, 0) + (1,) + (1, 0) + (1,) + (1, 1, 0, 1, 0)
    marker_rows = []
    for core in cores:
        a = core['mu']
        states = {tuple(s) for s in core['states']}
        if a == 1 and (0, 0) in states:
            continue
        endpoints = {emit(a, 1, state, marker)[0] for state in states}
        need(endpoints.isdisjoint(states), 'least positive marker triple escapes boundary set')
        marker_rows.append(dict(mu=a, states=sorted(states), endpoints=sorted(endpoints)))
    need(len(marker_rows) == 27, '24 memory-five cores and three complete boundary sets')
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificates.json').write_text(json.dumps(dict(
        counts=dict(counts), max_path=max_path, native=native, certificates=certificates,
        markers=marker_rows), indent=2) + '\n')
    print(dict(counts))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
