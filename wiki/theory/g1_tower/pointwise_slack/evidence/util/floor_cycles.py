"""Exact finite cycles through bank one; no growing-clock ladder is inferred."""

import json

import gmpy2 as gp
from gmpy2 import mpz

from .model import IntegerPath, require
from .tree_prices import greedy_tree
from .selective_trees import selective


def run(checker, here):
    raw = json.loads((here / 'assets' / 'floor_cycle_controls.json').read_text())
    require(
        checker,
        'cycle-control declared coverage',
        [(r['minimum_D'], r['minimum_K']) for r in raw]
        == [(99, 183), (5, 235), (4, 241)],
    )
    results = []
    for entry in raw:
        bank = mpz(entry['start_bank'])
        require(checker, 'cycle-control original source', bank == 1)
        sequence = []
        for d, k in entry['edges_D_K']:
            numerator = mpz(3) ** d * bank
            modulus = mpz(1) << k
            nxt = (numerator + modulus - 1) // modulus
            toll = modulus * nxt - numerator
            require(
                checker,
                'ceiling cycle edge has positive unit bank and toll',
                nxt > 0 and toll > 0 and gp.gcd(nxt, 6) == gp.gcd(toll, 6) == 1,
            )
            require(
                checker,
                'ceiling cycle edge satisfies its pointwise floor',
                toll**1000 <= mpz(1) << (951 * k),
            )
            sequence.append((d, k, toll))
            bank = nxt
        path = IntegerPath(checker, 1, sequence, f'cycle_minimum_{entry["minimum_K"]}')
        require(checker, 'cycle-control return to the same source', path.m[-1] == 1)
        require(
            checker,
            'cycle-control exact minima',
            min(d for d, k, c in sequence) == entry['minimum_D']
            and min(k for d, k, c in sequence) == entry['minimum_K'],
        )
        envelope = path.least_integer_envelope()
        path.check_envelope(checker, envelope)
        results.append(
            dict(
                edges=path.n,
                N=path.N,
                E=path.Etot,
                minimum_D=entry['minimum_D'],
                minimum_K=entry['minimum_K'],
                finite_envelope=envelope,
                complete_tree=greedy_tree(checker, path),
                selective_tree=selective(checker, path),
            )
        )
    return results
