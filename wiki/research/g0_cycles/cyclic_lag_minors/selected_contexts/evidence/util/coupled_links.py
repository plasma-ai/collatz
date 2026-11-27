"""First tests for the remaining named links: two ends, tails, unit pairs."""
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source, core
HERE = OUTPUT

def max_ballot(a, k):
    b = [0]
    power = 1
    for t in range(1, k):
        power *= 3
        b.append(power.bit_length() - 1)
    b.append(a)
    return [v - u for u, v in zip(b, b[1:])]

def rotate(word, maximum=False):
    n, bits, d = source(word)
    pos = [i for i, bit in enumerate(bits) if bit]
    t = (max if maximum else min)(range(len(word)), key=lambda j: n[pos[j]])
    return word[t:] + word[:t]

def two_ends(word):
    word = rotate(word)
    n, bits, d = source(word)
    x = [F(y, d) for y, bit in zip(n, bits) if bit]
    m = x[0]
    rec, top, b = ([], F(1), 0)
    for t, e in enumerate(word[:-1], 1):
        b += e
        pot = F(2 ** b, 3 ** t)
        if pot > top:
            mass = 3 * (x[t] - m / pot)
            rec.append({'phase': t, 'mass': float(mass), 'gap': float(x[t] - m), 'weak': mass > 6, 'strong': x[t] - m >= 2})
            top = pot
    wm = rotate(word, True)
    nn, bb, dd = source(wm)
    xx = [F(y, dd) for y, bit in zip(nn, bb) if bit]
    mo = xx[0]
    a, k = (sum(wm), len(wm))
    ccs, b = ([], 0)
    for s, e in enumerate(wm[:-1], 1):
        b += e
        fac = F(2 ** b * 3 ** (k - s), 2 ** a)
        if fac < 1:
            mass = 3 * (mo - fac * xx[s])
            ccs.append({'back_phase': k - s, 'mass_over_threshold': float(mass / (6 * fac)), 'gap': float(mo - xx[s]), 'weak': mass > 6 * fac, 'strong': mo - xx[s] >= 2})
    return {'word': word, 'A': sum(word), 'K': len(word), 'minimum': float(m), 'minimum_exact': str(m), 'rungs': rec, 'co_records': ccs, 'weak_pass': bool(rec) and all((r['weak'] for r in rec + ccs)), 'strong_pass': bool(rec) and all((r['strong'] for r in rec + ccs))}

def pow_interval(base_n, base_d, exp, precision=256):
    scale = 1 << precision
    lo = base_n * scale // base_d
    hi = (base_n * scale + base_d - 1) // base_d
    rlo = rhi = scale
    while exp:
        if exp & 1:
            rlo = rlo * lo // scale
            rhi = (rhi * hi + scale - 1) // scale
        exp >>= 1
        if exp:
            lo = lo * lo // scale
            hi = (hi * hi + scale - 1) // scale
    return (rlo, rhi, scale)

def tail_test(item):
    n, bits, d = source(item['word'])
    i, j = item['grid']['pair']
    r, vp = core(n[j] - n[i])
    a, k = (len(n), sum(bits))

    def bounds(periods):
        lo, hi, q = pow_interval(3 ** k, 2 ** a, periods)
        return (lo * r * 8 < q * d, hi * r * 8 < q * d)
    upper = 1
    while not bounds(upper)[1]:
        upper *= 2
    lower = 0
    while upper - lower > 1:
        mid = (upper + lower) // 2
        lo, hi = bounds(mid)
        require(lo == hi, 'increase precision for this boundary')
        if hi:
            upper = mid
        else:
            lower = mid
    require(bounds(upper) == (True, True), 'bounds(upper) == (True, True)')
    require(bounds(upper - 1) == (False, False), 'bounds(upper - 1) == (False, False)')
    return {'trial': item['trial'], 'tolerance': '1/8', 'periods': upper, 'shortcut_steps': a * upper, 'norm': r / d, 'one_period_error': r * 3 ** k / (d * 2 ** a)}

def main():
    out = {'two_ends': [], 'tails': []}
    inputs = json.loads((EVIDENCE / 'assets/inputs.json').read_text())
    for word in inputs['two_ended_words']:
        r = two_ends(word)
        require(r['weak_pass'] and r['strong_pass'], 'both real charge tests pass')
        require(F(r['minimum_exact']) > 33, 'nontrivial positive minimum')
        require(r['rungs'] and (not r['co_records']), 'declared interior and empty opposite record')
        out['two_ends'].append(r)
    for item in json.loads((HERE / 'pairs.json').read_text()):
        r = tail_test(item)
        print('tail', r, flush=True)
        out['tails'].append(r)
    n, bits, d = source([1, 1, 3])
    require(F(n[2] - n[0], d) == 6, 'F(n[2] - n[0], d) == 6')
    r, vp = core(n[2] - n[0])
    require(r == d and vp == [1, 1], 'r == d and vp == [1, 1]')
    out['unit_pair'] = {'word': [1, 1, 3], 'phases': [0, 2], 'labels': ['19/5', '49/5'], 'difference': 6, 'norm': 1}
    (HERE / 'coupled_links.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
