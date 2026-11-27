"""Finite binary feasibility and modular formal-output rank tests."""

from __future__ import annotations

import gc
import json
from pathlib import Path

from util import odd_descent as O, scalar_deformation as S
from util.odd_descent import require

ASSETS = Path(__file__).resolve().parent.parent / 'assets/taylor_quotient'


def run(checker):
    held = json.loads((ASSETS / 'binary_odd.json').read_text())
    require(
        [(r['h'], r['a'], r['d']) for r in held]
        == [(18, 3, 59), (18, 3, 60), (18, 5, 59), (18, 5, 60)],
        'binary test domain',
    )
    for a in (3, 5):
        for r in [v for v in held if v['a'] == a]:
            z = O.parity_system(r['h'], a, r['d'])
            witness = int(r['binary_witness_hex'], 16)
            require(witness.bit_length() <= z['columns'], 'binary witness domain')
            require(
                z['rank'] == r['rank'] and z['columns'] == r['columns'], 'binary ranks'
            )
            require(
                all((row & witness).bit_count() % 2 == 0 for row in z['rows']),
                'all binary equations',
            )
            require(
                (z['ell'] & witness).bit_count() % 2 == 1, 'prescribed odd character'
            )
            checker.check(
                f'h=18, a={a}, d={r["d"]}: exact binary odd witness, without integral-lift inference',
                True,
            )
            del z
        O.columns.cache_clear()
        O.a_source.cache_clear()
        gc.collect()
    held = json.loads((ASSETS / 'modular_ranks.json').read_text())
    require(
        [(r['a'], r['d']) for r in held]
        == [(a, d) for a in (3, 5) for d in (15, 16, 17)],
        'modular rank domain',
    )
    for a in (3, 5):
        cs, outs = S.columns(6, a)
        for r in [v for v in held if v['a'] == a]:
            M, _ = S.blocks(cs, r['d'], 1000000007)
            require(
                M.rank() == r['rank5_modp'],
                'five-row system rank modulo the stated prime',
            )
            del M
            G, _ = S.blocks([c + [o[0]] for c, o in zip(cs, outs)], r['d'], 1000000007)
            require(
                G.ncols() == r['columns'] and G.rank() == r['rank6_modp'],
                'augmented rank modulo the stated prime',
            )
            del G
            checker.check(
                f'h=6, a={a}, d={r["d"]}: modular formal-output rank, without rational deficiency inference',
                True,
            )
        S.columns.cache_clear()
        S.source.cache_clear()
