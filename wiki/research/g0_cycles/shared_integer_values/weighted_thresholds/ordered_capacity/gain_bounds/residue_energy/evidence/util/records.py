"""Integer-only record tests and literal native-cycle witnesses."""
import json
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path


def need(test, message):
    if not test:
        raise ValueError(message)


def records(word, multiplier=3):
    k = len(word)
    rho = Q(multiplier**k, 1 << sum(word))
    result = []
    for r in range(k):
        gain = Q(1)
        for j in range(1, k):
            gain *= Q(multiplier, 1 << word[(r+j-1) % k])
            if gain <= rho:
                break
        else:
            result.append(r)
    return result


def upper_gap_record(k, e):
    for j in range(1, k):
        ej = (3**j).bit_length()
        if (1 << e)*3**j > (1 << ej)*3**k:
            return False
    return (1 << e) > 3**k


def cycle(start, multiplier=3, offset=1):
    values, word, seen = [], [], set()
    x = start
    while x not in seen:
        need(x > 0 and x % 2, 'positive odd shared vertex')
        seen.add(x)
        values.append(x)
        z = multiplier*x+offset
        need(z > 0, 'positive affine image')
        e = (z & -z).bit_length()-1
        need(e >= 1, 'odd-only halving exponent')
        word.append(e)
        x = z >> e
        need(len(values) <= 1000, 'declared cycle replay limit')
    need(x == start, 'literal cycle closes at its source')
    return values, word


def analyse(multiplier, offset, start):
    values, word = cycle(start, multiplier, offset)
    k = len(word)
    rho = Q(multiplier**k, 1 << sum(word))
    result = dict(multiplier=multiplier, offset=offset, start=start,
                  values=values, word=word, rho=str(rho), records=None)
    if rho >= 1:
        return result
    height = Q(offset*k, multiplier)/(1-rho)
    need(height > 1, 'native positive height')
    ceil_log = 0
    while (1 << ceil_log) < height:
        ceil_log += 1
    depth = ceil_log+1
    recs = records(word, multiplier)
    need(bool(recs), 'cyclic record exists')
    worst = Q(0)
    for r in recs:
        total = 0
        for i in range(k-1):
            if i:
                total += word[(r+i-1) % k]
            window = sum(word[(r+i+j) % k] for j in range(depth))
            gain = Q(multiplier**i, 1 << total)
            ratio = multiplier*gain*(height-1)/((1 << (window+1))*multiplier**depth)
            need(ratio <= 1, 'native record is flat')
            worst = max(worst, ratio)
    result.update(records=recs, height=str(height), depth=depth,
                  largest_forcing_ratio=str(worst), native_all_flat=True)
    return result


def check():
    cells = []
    for k in range(2, 11):
        e = (3**k).bit_length()
        if not upper_gap_record(k, e):
            continue
        count = 0
        for cuts in combinations(range(1, e), k-1):
            points = (0,)+cuts+(e,)
            word = [b-a for a, b in zip(points, points[1:])]
            need(len(records(word)) == 1, 'unique homogeneous record')
            count += 1
        cells.append(dict(K=k, E=e, words=count))
    need(cells == [dict(K=3,E=5,words=6), dict(K=5,E=8,words=35)],
         'complete small composition cells')
    best = [(k, (3**k).bit_length()) for k in range(1,1001)
            if upper_gap_record(k, (3**k).bit_length())]
    need(best == [(1,2),(3,5),(5,8),(17,27),(29,46),(41,65),
                  (94,149),(147,233),(200,317),(253,401),(306,485),(971,1539)],
         'record-gap cells through length 1000')
    controls = []
    for m, q, start in ((3,1,1),(3,5,187),(3,5,347),(3,59,217),
                        (3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        row = analyse(m, q, start)
        if (m,q,start) in ((3,5,187),(3,5,347)):
            need(len(row['records']) == 1 and Q(row['rho'])**6 > Q(3,37),
                 'offset-five singleton and numerical near-balance control')
        controls.append(row)
    need([row['rho'] for row in controls[4:6]] == ['9/8','2187/2048'],
         'negative-offset controls lie outside positive-height domain')

    # The asset is a list of exact witnesses, not a completeness certificate
    # for all affine cycles or for a search through unbounded trajectories.
    asset = Path(__file__).resolve().parents[1] / 'assets/native_cycles.json'
    witnesses = json.loads(asset.read_text())
    triples = [tuple(row) for row in witnesses['cycles']]
    need(len(triples) == len(set(triples)), 'distinct retained cycle sources')
    counts = {3: 0, 5: 0}
    nontrivial = 0
    offsets = set()
    minimum_counterexample = None
    for m,q,start in triples:
        need(m in counts and q > 0 and q % 2 and gcd(start,q) == 1,
             'primitive native cycle parameters')
        row = analyse(m,q,start)
        need(min(row['values']) == start, 'canonical least cycle vertex')
        need(row.get('native_all_flat') is True, 'retained witness has all records flat')
        counts[m] += 1
        if m == 3 and len(row['word']) > 1:
            nontrivial += 1
            offsets.add(q)
        if (m,q,start) == (3,1931,5):
            need(max(row['values']) == 291127, 'small-minimum excursion witness')
            # 2 log_2(3) < 4, so max>6*min^4 refutes the stronger
            # minimum-based comparison without a numerical logarithm.
            need(max(row['values']) > 6*start**4, 'minimum-based bound fails')
            minimum_counterexample = row
    need(counts == {3:4369,5:95}, 'retained native witness counts')
    need(nontrivial == 4359 and len(offsets) == 1000, 'nontrivial offset witnesses')
    need(minimum_counterexample is not None, 'excursion witness present')
    return dict(exhaustive_cells=cells, upper_gap_cells=best, controls=controls,
                retained_native_counts=counts, nontrivial_three_cycles=nontrivial,
                distinct_nontrivial_offsets=len(offsets),
                minimum_based_counterexample=minimum_counterexample)
