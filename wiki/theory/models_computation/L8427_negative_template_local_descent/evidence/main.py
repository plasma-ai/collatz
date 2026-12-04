"""Exact author evidence for L8427, using the retained L8425 bound routines.

Inputs: the sibling L8425 evidence/main.py (phase prefixes and exact real-pivot
bounds), and no external data. Standard library and tools are the only other
dependencies. The proof explains the transfer from integral fixed points to
ordinary finite paths. All oriented input residues are tested. This is not
independent verification or a proof of the external logarithm theorem.

Full coverage, no quick mode; expected runtime under a minute.
All mathematical checks survive python -O.
"""

import importlib.util
import json
import sys
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def support_module():
    path = (
        Path(__file__).resolve().parents[2]
        / 'L8425_negative_template_three_run_exclusion'
        / 'evidence'
        / 'main.py'
    )
    spec = importlib.util.spec_from_file_location('l8425_shared_evidence', path)
    require(spec is not None and spec.loader is not None, 'public support module')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@lru_cache(None)
def inverse_power(k, n):
    return pow(3**k, -1, 1 << n)


def literal(x, word):
    rows = [x]
    for bit in word:
        require(x % 2 == int(bit), 'actual physical parity')
        x = (3 * x + 1) // 2 if bit == '1' else x // 2
        require(x > 0, 'positive ordinary row')
        rows.append(x)
    return rows


def first_crossing(word):
    A, B = 1, 1
    for index, bit in enumerate(word):
        A *= 3 ** int(bit)
        B *= 2
        if A < B:
            return index == len(word) - 1
    return False


def enumerate_paths(support):
    cut, short_cap, reductions = support.finite_gap_reduction()
    require((cut, short_cap) == (55, 15), 'complete real-pivot bounds')
    ps = support.prefixes(cut)
    require(len(ps) == 351, 'all phase prefixes')
    triples = candidates = tested = 0
    bad, equal = set(), set()
    for i, p in enumerate(ps):
        if p.length > short_cap:
            break
        for q in ps[i:]:
            for r in ps[i:]:
                triples += 1
                K = p.odds + q.odds + r.odds
                L = p.length + q.length + r.length
                A = p.A * q.A * r.A
                B = 1 << L
                high = 2 * K - L
                low = max(0, A.bit_length() - L)
                if high < low:
                    continue
                H = max(
                    B - p.a * q.B * r.B - r.A * q.c - q.B * r.c,
                    B - q.a * r.B * p.B - p.A * r.c - r.B * p.c,
                    B - r.a * p.B * q.B - q.A * p.c - p.B * q.c,
                )
                if H > 0:
                    if H << low >= A:
                        continue
                    high = min(high, ((A - 1) // H).bit_length() - 1)
                for total in range(low, high + 1):
                    candidates += 1
                    modulus = B << total
                    D = modulus - A
                    inv = inverse_power(K, L + total)
                    for b1 in range(total + 1):
                        for b2 in range(total - b1 + 1):
                            b3 = total - b1 - b2
                            C = (
                                r.A * q.A * p.c
                                + (r.A * q.c * p.B << b1)
                                + (r.c * p.B * q.B << (b1 + b2))
                            )
                            blocks, zeros = [p, q, r], [b1, b2, b3]
                            for _ in range(3):
                                tested += 1
                                residue = (-C * inv) % modulus or modulus
                                if D * residue <= C:
                                    word = ''.join(
                                        blocks[j].word + '0' * zeros[j]
                                        for j in range(3)
                                    )
                                    for x in range(residue, C // D + 1, modulus):
                                        rows = literal(x, word)
                                        require(
                                            rows[-1] >= x,
                                            'nondecreasing guard interval',
                                        )
                                        if rows[-1] == x:
                                            equal.add((x, word))
                                        else:
                                            bad.add((x, word, rows[-1]))
                                        if x > 1:
                                            require(
                                                not first_crossing(word),
                                                'no nonterminal first-crossing exception',
                                            )
                                            require(
                                                rows[-1] == x + 1 and rows[-1] % 2 == 0,
                                                'only an even one-row overshoot',
                                            )
                                            require(
                                                rows[-1] // 2 < x,
                                                'one-step repair descends',
                                            )
                                block, b = blocks[0], zeros[0]
                                numerator = block.A * C + block.c * D
                                denominator = block.B << b
                                require(
                                    numerator % denominator == 0,
                                    'exact virtual rotation carry',
                                )
                                C = numerator // denominator
                                blocks = blocks[1:] + blocks[:1]
                                zeros = zeros[1:] + zeros[:1]
    expected_bad = {
        (7, '11101001', 8),
        (9, '10111010', 10),
        (19, '11001101', 20),
        (25, '10110011', 26),
    }
    expected_bad.update((1, '10' * (j - 1) + '1', 2) for j in range(3, 7))
    require(bad == expected_bad, 'complete nondecreasing exception list')
    require(equal == {(1, '10' * j) for j in range(3, 7)}, 'complete equality list')
    require(
        (triples, candidates, tested) == (7805240, 9162, 4397571),
        'complete oriented enumeration counts',
    )
    for word, guard in [('10', 1), ('1100', 3), ('1010', 1), ('1001', 13)]:
        A, B, C = support.word_data(word)
        require((-C * pow(A, -1, B)) % B == guard, 'small odd-count least guard')
        rows = literal(guard, word)
        require(rows[-1] <= guard, 'small odd-count endpoint')
        require(
            rows[-1] == guard if guard == 1 else rows[-1] < guard,
            'small odd-count terminal-only equality',
        )
    return dict(
        triples=triples,
        connector_totals=candidates,
        guards=tested,
        bad=sorted(bad),
        equal=sorted(equal),
        reductions=reductions,
    )


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    support = support_module()
    result = enumerate_paths(support)
    require(len(support.control_checks()) == 9, 'all native controls')
    print(json.dumps(result, sort_keys=True))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
