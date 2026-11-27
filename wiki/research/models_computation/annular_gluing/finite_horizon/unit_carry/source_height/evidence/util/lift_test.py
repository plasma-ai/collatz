"""One-block Euclidean lift, retaining the actual new source digit."""

import json
from pathlib import Path
from util.source_cells import Word, actual_closure, ROOT, occupancy


def test(word, mult=3, add=1, source=None, intervals=()):
    A, C, P, r = (0, 0, 1, 1)
    nonzero = []
    first_empty = {}
    for ell, a in enumerate(word):
        M = 1 << A + 1
        if (P * r + C) % (1 << A):
            raise AssertionError('nonintegral prefix numerator')
        N = P * r + C >> A
        if N % 2 != 1:
            raise AssertionError('prefix endpoint is not odd')
        Msmall = 1 << a
        z = ((1 << a - 1) - (mult * N + add) // 2) * pow(mult * P, -1, Msmall) % Msmall
        if z:
            nonzero.append([ell + 1, A, a, z])
        rnew = r + M * z
        Cnew = mult * C + add * (1 << A)
        Pnew = mult * P
        Anew = A + a
        full = ((1 << Anew) - Cnew) * pow(Pnew, -1, 1 << Anew + 1) % (1 << Anew + 1)
        if rnew != full or not 0 <= z < 1 << a:
            raise AssertionError('one-block lift differs from full inverse')
        if source is not None:
            if (source - rnew) % (1 << Anew + 1):
                raise AssertionError('actual source excluded')
            if A >= source.bit_length() - 1 and z != 0:
                raise AssertionError('source grew a bit after it was fixed')
        A, C, P, r = (Anew, Cnew, Pnew, rnew)
        for label, lo, hi in intervals:
            if label not in first_empty and occupancy((lo, hi), r, 1 << (A + 1)) == 0:
                first_empty[label] = dict(
                    letter=ell + 1, A=A, residue_bits=r.bit_length()
                )
    return dict(
        length=len(word),
        A=A,
        residue_bits=r.bit_length(),
        nonzero_lifts=len(nonzero),
        last_nonzero=nonzero[-1] if nonzero else None,
        first_empty=first_empty,
    )


data = json.loads(
    (
        ROOT
        / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json'
    ).read_text()
)
out = {
    'L5013': test(
        list(map(int, data['closure_word'])),
        intervals=[
            ('annulus', 2**37, 2**38 - 1),
            ('neighbors', 207450897437, 207450897439),
        ],
    )
}
if out['L5013']['first_empty']['annulus'] != dict(letter=25, A=37, residue_bits=35):
    raise AssertionError('stated first annulus exclusion')
if out['L5013']['first_empty']['neighbors']['letter'] != 5:
    raise AssertionError('stated first localized exclusion')
for m in [1723519, 6649279, 16408062403, 10383226991]:
    out[str(m)] = test(actual_closure(m), source=m)
for mult, add, m in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]:
    out[f'{mult},{add},{m}'] = test(actual_closure(m, mult=mult, add=add), mult, add, m)
pass
pass
