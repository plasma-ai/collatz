"""Exact finite checks for return halving; no asymptotic inference."""

from __future__ import annotations

from .native import require
from .ordered_returns import domain, first_returns, phase_words


def run():
    hits = []
    for M in [24, 96, 384, 1536]:
        found = None
        for n in range(9):
            for w in phase_words(n):
                D = domain(M, w)
                if len(D) < 2:
                    continue
                rs = first_returns(w)
                Ds = [domain(M, r + w) for r in rs]
                if min(map(len, Ds)) * 2 > len(D):
                    found = {
                        'M': M,
                        'word': w,
                        'domain': list(D),
                        'returns': rs,
                        'children': [list(d) for d in Ds],
                    }
                    break
            if found:
                break
        if found:
            hits.append(found)
    require(
        hits[0]['M'] == 24 and hits[0]['word'] == (1,),
        "return_halving: hits[0]['M'] == 24 and hits[0]['word'] == (1,)",
    )
    require(
        len(hits[0]['domain']) == 10
        and [len(d) for d in hits[0]['children']] == [7, 7],
        "return_halving: len(hits[0]['domain']) == 10 and [len(d) for d in hits[0]['children']] == [7, 7]",
    )
