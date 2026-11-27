"""First test of complete source intervals, including original residue occupancy."""

import json
from pathlib import Path
from util.source_cells import Word, actual_closure, occupancy, analyse, ROOT

out = {}


def summarize(word, lo, hi, mult=3, add=1, source=None):
    w = Word(word, mult, add)
    cells = w.cells(lo, hi)
    r, mod = w.residue()
    complete = [c for c in cells if c['complete']]
    failed = [c for c in complete if c['failure'] is not None]
    occupied = sum((occupancy(c['failure'], r, mod) for c in failed))
    result = dict(
        length=w.L,
        A=w.A[-1],
        cells=len(cells),
        complete=len(complete),
        failure_cells=len(failed),
        failure_integer_points=sum(
            (c['failure'][1] - c['failure'][0] + 1 for c in failed)
        ),
        failure_odd_points=sum(
            ((c['failure'][1] + 1) // 2 - c['failure'][0] // 2 for c in failed)
        ),
        occupied_failures=occupied,
        residue_bits=r.bit_length(),
        residue_occupancy_before_rank=occupancy((lo, hi), r, mod),
    )
    if source is not None:
        own = next((c for c in cells if c['lo'] <= source <= c['hi']))
        truth = analyse(source, 16, mult, add)['first_rank_drop'] is None
        cell_truth = (
            own['failure'] is not None
            and own['failure'][0] <= source <= own['failure'][1]
        )
        if not own['complete'] or truth != cell_truth:
            raise AssertionError('direct actual orbit differs from compiled cell')
        if occupancy((source, source), r, mod) != 1:
            raise AssertionError('actual source rejected by residue')
        result['source_cell'] = own
        result['actual_failure'] = truth
    return (result, cells)


data = json.loads(
    (
        ROOT
        / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json'
    ).read_text()
)
w = list(map(int, data['closure_word']))
out['L5013'], cells = summarize(w, 2**37, 2**38 - 1)
for n in [207450897437, 207450897439]:
    cell = next((c for c in cells if c['lo'] <= n <= c['hi']))
    if (
        not cell['complete']
        or cell['failure'] is None
        or (not cell['failure'][0] <= n <= cell['failure'][1])
    ):
        raise AssertionError(
            'retained rational-word neighbor must pass real constraints'
        )
    out['L5013'][str(n)] = cell
if out['L5013']['occupied_failures'] != 0:
    raise AssertionError('compact cylinder should be empty')
pass
for n in [16408062403, 10383226991]:
    k = n.bit_length() - 1
    word = actual_closure(n, 2 ** (k + 1) - 1)
    result, cells = summarize(word, 2**k, 2 ** (k + 1) - 1, source=n)
    out[str(n)] = result
    if result['actual_failure']:
        raise AssertionError('named occupied control has rank descent')
    pass
for mult, add, n in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]:
    k = n.bit_length() - 1
    word = actual_closure(n, 2 ** (k + 1) - 1, mult, add)
    result, _ = summarize(word, 2**k, 2 ** (k + 1) - 1, mult, add, n)
    if result['occupied_failures'] < 1 or not result['actual_failure']:
        raise AssertionError('native cycle minimum must survive')
    key = f'{mult}n{add:+}_{n}'
    out[key] = result
    pass
from fractions import Fraction
from bisect import bisect_right
from util.source_cells import H

checks = 0
for source in [3, 7, 27, 63, 127, 255]:
    k = source.bit_length() - 1
    word = actual_closure(source, 2 ** (k + 1) - 1)
    wordobj = Word(word)
    cells = wordobj.cells(2**k, 2 ** (k + 1) - 1)
    for cell in cells:
        for n in range(cell['lo'], cell['hi'] + 1):
            ns = [
                Fraction(p * n + c, 1 << a)
                for p, c, a in zip(wordobj.P, wordobj.C, wordobj.A)
            ]
            K1 = wordobj.A[1] + H(ns[1], 16)
            T = bisect_right(wordobj.A, K1) - 1
            js = [
                bisect_right(wordobj.A, wordobj.A[t] + H(ns[t], 16)) - 1
                for t in range(T + 1)
            ]
            ranks = [
                ns[t] ** 10 * 2 ** (max(wordobj.w[t : j + 1]) - wordobj.w[t])
                for t, j in enumerate(js)
            ]
            truth = all((rank >= ranks[0] for rank in ranks[1:]))
            f = cell['failure']
            compiled = f is not None and f[0] <= n <= f[1]
            if truth != compiled:
                raise AssertionError('independent fraction evaluation disagrees')
            checks += 1
out['independent_fraction_points'] = checks
pass
pass
