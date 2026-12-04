"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import json
from .macro_test import source, N
from .press_run_extension import decode_num
from .press_transient_run import MU, H, G


def candidate(r, pat, nuout):
    ns, Es, C = source(pat)
    nt, Et = (ns + 3 * r - 8, Es + 8)
    num = 2**Et * nuout - F(3**nt, 13) + 256 * MU * C
    if nt > Et:
        return ('count_budget', None)
    if num.denominator != 1:
        return ('nonintegral_numerator', None)
    if num <= 0:
        return ('nonpositive_numerator', None)
    w = decode_num(nt, Et, num)
    return ('decoded', w) if w is not None else ('native_decoder_failure', None)


def main():
    counts = Counter()
    witnesses = []
    cases = []
    for r in (8, 9, 10, 12, 16):
        local = Counter()
        pats = {}
        for h in range(1, 1025):
            for tail in ('PPQ' * 2, 'PPQ' * 3, 'PPQ' + 'PQ' * 2):
                pats['Q' + 'P' * h + 'Q' + tail] = ('long_P', h, tail)
        for j in range(1, 65):
            for k in (1, 2, 3, 5, 8, 13, 21, 34, 55):
                pats['Q' + ('PPQ' + 'PQ' * j) * k + 'PPQ' * 2] = ('packets', j, k)
        for pat, key in pats.items():
            for state, nuout in (('H', H), ('G', G)):
                verdict, w = candidate(r, pat, nuout)
                local[verdict] += 1
                if w is not None:
                    witnesses.append(
                        {
                            'r': r,
                            'source': pat,
                            'exit_state': state,
                            'target': list(w),
                            'family': key,
                        }
                    )
        counts.update(local)
        cases.append({'r': r, 'counts': dict(local)})
        print(r, dict(local), flush=True)
    require(not witnesses, 'no decoded return in the declared finite families')
    require(sum(counts.values()) == 36480, 'complete finite candidate domain')
    require(
        dict(counts)
        == {
            'nonintegral_numerator': 18239,
            'nonpositive_numerator': 7389,
            'count_budget': 2,
            'native_decoder_failure': 10850,
        },
        'exact exit classifications',
    )
    out = {
        'standing': 'finite construction test; not ordinary-source coverage',
        'counts': dict(counts),
        'cases': cases,
        'witnesses': witnesses,
    }
    print('TOTAL', dict(counts), 'decoded', len(witnesses), flush=True)
