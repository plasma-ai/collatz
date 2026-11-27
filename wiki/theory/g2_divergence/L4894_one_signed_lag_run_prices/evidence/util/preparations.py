"""Exact finite replays; no ordinary infinite occurrence is inferred."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from math import isqrt

BASE = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / 'assets'
sys.path.insert(0, str(BASE / 'L4887_bounded_lag_formal_carry_controls/evidence/util'))
from carry import replay, ordinary_source, complete_pair, T, require, step
import checks

def search(a, c, ell, cap=600000, prep_ratio=F(5, 4)):

    def extend(s, e, t):
        a, c, run, start, ones, ew, fw = s
        aa, cc, f = step(a, c, e)
        if not -5 <= aa <= -1 or cc >= 0 or (t == 0 and f):
            return None
        if f:
            if not run:
                start = t
            run += 1
            if 3 * run - 2 * start > 12:
                return None
        else:
            run, start = (0, 0)
        return (aa, cc, run, start, ones + f, ew + str(e), fw + str(f))
    nodes = [(a, c, 0, 0, 0, '', '')]
    total, count, best, complete = (1, 0, None, True)
    maxp = (prep_ratio * ell).__floor__()
    for p in range(maxp + 1):
        for s in nodes:
            if s[0] != -1:
                continue
            z = s
            for j in range(ell):
                z = extend(z, 1, p + j)
                if z is None:
                    break
            if z is None or (z[0] == -5 and z[1] & 1):
                continue
            C = F(-z[1], 3 ** (-z[0]))
            lam = F(3 ** z[4], 2 ** (p + ell))
            key = (C / lam, p, z[5])
            count += 1
            if best is None or key < best[0]:
                best = (key, z, lam)
        if p == maxp:
            break
        nexts = {}
        for s in nodes:
            for e in (0, 1):
                z = extend(s, e, p)
                if z is not None and (z[:4] not in nexts or z[4] > nexts[z[:4]][4]):
                    nexts[z[:4]] = z
        total += len(nexts)
        if total > cap:
            complete = False
            break
        nodes = list(nexts.values())
    row = dict(ell=ell, start=[a, c], complete=complete, states=total, tested_preparation_depth=p, candidates=count, prep_ratio=str(prep_ratio))
    if best:
        key, z, lam = best
        row.update(p=key[1], end=list(z[:2]), e=z[5], f=z[6], C_end=str(F(-z[1], 3 ** (-z[0]))), local_multiplier=str(lam), original_normalized_score=str(key[0]), ratio=str(key[0] / F(-c, 3 ** (-a))))
    return row

def run():
    word = checks.ENTRY
    (a, c), fs, _ = replay((1, 0), word)
    for ell, count in ((6, 66), (7, 119)):
        small = search(a, c, ell)
        require(small['complete'] and small['candidates'] == 0 and small['states'] == count,
                'complete initial preparation failure')
    expected = json.loads((OUT / 'one_sign_search.json').read_text())
    h, G = ordinary_source(word), F(3 ** fs.count('1'), 2 ** len(fs))
    rows = []
    for saved in expected['rows']:
        row = search(a, c, saved['ell'])
        require(row['complete'], 'search state cap must not certify absence')
        if 'prep_ratio' not in saved:
            row.pop('prep_ratio')
        if 'e' in row:
            hh = ordinary_source(word + row['e'])
            lift, rem = divmod(hh - h, 2 ** len(word))
            require(rem == 0 and lift >= 0, 'nested original lift')
            row.update(original_lift=lift, original_prefix_length=len(word),
                       h=hh, half_source_bits=hh.bit_length())
            G *= F(row['local_multiplier'])
            row['full_normalized_C'] = str(F(row['C_end']) / G)
            a, c = row['end']
            h, word = hh, word + row['e']
        rows.append(row)
    repair = search(-5, -16371541800, 25, cap=1600000, prep_ratio=F(11, 8))
    require(repair['complete'], 'repair search completion')
    return [dict(entry=checks.ENTRY, rows=rows), repair]
