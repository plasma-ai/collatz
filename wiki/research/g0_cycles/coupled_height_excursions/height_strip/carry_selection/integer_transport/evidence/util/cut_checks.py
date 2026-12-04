"""Finite cut controls and exact local-supplier counterexamples."""

import json
from fractions import Fraction as F
from pathlib import Path

from .cut_spacing import (check_residue_gap, context_cut, context_exponent,
                          find_cut, signed_coordinates, source_values, valuation)
from .model import profile, replay


def check_group(words, need):
    rows = []
    for word in words:
        word = tuple(word)
        forcing, xs = source_values(word, need)
        full = find_cut(word, forcing, xs, need)
        mixed = find_cut(word, forcing, xs, need, remove_three=True)
        half = find_cut(word, forcing, xs, need, half_only=True)
        half_mixed = find_cut(word, forcing, xs, need, half_only=True, remove_three=True)
        need(full is not None and mixed is not None, 'retained arbitrary-cut certificates')
        need(find_cut(word, 1, xs, need) is None, 'all actual-forcing dyadic pairs accepted')
        check_residue_gap(xs, forcing, need)
        local = context_cut(word, forcing, xs, need)
        need(local is not None, 'retained local-context certificate')
        need(context_cut(word, 1, xs, need) is None, 'actual-forcing context bound accepted')
        rows.append(dict(dyadic=full, mixed=mixed, half=half, half_mixed=half_mixed, context=local,
                         global_context=context_cut(word, forcing, xs, need, global_only=True)))
    return rows


def check_cuts(need):
    ev = Path(__file__).resolve().parents[1]
    native = json.loads((ev/'assets/modular_transport.json').read_text())['sources']
    rows = check_group([r['word'] for r in native], need)
    pins = {'den11': ('3/11', 11), 'den24917': ('1561/24917', 24917),
            'den1753': ('17/1753', 1753), 'forcing59': ('13/59', 59),
            'forcing2741': ('155/2741', 2741), 'W1016': ('237/6487', 1),
            'W2337': ('-1402322807/43295774645', 1),
            'L1077': ('26240045583/37338417127', 439291)}
    pinned = 0
    for source, result in zip(native, rows, strict=True):
        if source['name'] in pins:
            need((result['dyadic']['quotient'], result['dyadic']['m_denominator']) == pins[source['name']],
                 'native cut quotient and entire-M obstruction')
            pinned += 1
    need(pinned == len(pins), 'all named native cut witnesses checked')
    retained = json.loads((ev/'assets/transport_continuation.json').read_text())
    groups = {}
    for key, counts in [('crossing_sources', (135, 121, 125, 132)), ('empty_sources', (25, 24, 25, 25))]:
        group = check_group([r['word'] for r in retained[key]], need)
        need((len(group), sum(r['half'] is not None for r in group),
              sum(r['half_mixed'] is not None for r in group),
              sum(r['global_context'] is not None for r in group)) == counts,
             'exact declared cut counts for retained finite set')
        groups[key] = group
    controls = json.loads((ev/'assets/cut_controls.json').read_text())
    least = check_group(controls['small_leastness_words'], need)
    need(len(least) == 7, 'seven fixed small leastness controls')
    for word in controls['small_leastness_words']:
        p = profile(word)
        size, t = len(word), p['t']
        need(all((p['h'][i], p['U'][i]) != (p['h'][(i+l) % size], p['U'][(i+l) % size])
                 for i in range(size) for l in range(1, t)), 'no internal proper half-arc signed-state return')
    discovered = []
    for word in controls['discovered_words']:
        word = tuple(word)
        f, xs = source_values(word, need)
        p = signed_coordinates(word, f, xs, need)
        need(p['D'] % f == 0 and len(set(p['H'])) > 1, 'discovered word is changing-height full U')
        cut = context_cut(word, f, xs, need)
        need(cut is not None and context_cut(word, 1, xs, need) is None, 'discovered context cut and actual forcing')
        discovered.append(cut)
    need(len(discovered) == 32, 'thirty-two retained discovered words')
    word = (1,1,1,1,1,2,1,1,1,3,2,1,2,4,1,3)
    f, xs = source_values(word, need)
    p = profile(word)
    need(f == 233 and min(xs) == 727 and all(u.denominator == 1 for u in p['U']),
         'counterexample same-source denominator and entire U')
    need(p['h'][:8] == [-4,-4,-2,-1,-1,0,2,2] and p['U'][:8] == [-3,3,3,3,5,4,3,3],
         'exact signed counterexample phases')
    dyadic, mixed = [], []
    for i in range(8):
        gap = abs(xs[i+8]-xs[i])
        dyadic.append(F(gap, f*2**valuation(gap, 2)))
        mixed.append(dyadic[-1]/3**valuation(gap, 3))
    need(dyadic == [F(v, 233) for v in (2901,8703,2541,577,1731,233,1047,3141)], 'all eight half-pair dyadic cores')
    need(mixed == [F(v, 233) for v in (967,967,847,577,577,233,349,349)], 'all eight half-pair mixed cores')
    need(min(dyadic) == min(mixed) == 1 and min(map(abs, p['U'])) == 3,
         'both proposed local suppliers fail')
    need(find_cut(word, f, xs, need)['quotient'] == '15/233', 'unrelated cut repairs the counterexample')
    path = replay(p, 4987, 233)
    need(path == (4987,7597,2878,2275,3529,2705,2087,3247,4987), 'explicit shorter actual-forcing target seam')
    need(tuple(valuation(v, 2) for v in path[:-1]) == (0,0,1,0,0,0,0,0), 'exact shorter target heights')
    need(len(set(v//(v & -v) for v in path[:-1])) > 1, 'shorter target is nonfixed')
    tiny = (1, 3)
    f, xs = source_values(tiny, need)
    need(context_cut(tiny, f, xs, need) is None and find_cut(tiny, f, xs, need)['quotient'] == '3/7',
         'first mismatch strengthens the nonempty-context test')
    for m, forcing, start in ((3,-1,1),(3,-1,5),(3,-1,17),(5,1,1),(5,1,13),(5,1,17)):
        xs, word, x = [], [], start
        while x not in xs:
            xs.append(x)
            value = m*x+forcing
            exponent = valuation(value, 2)
            word.append(exponent)
            x = value >> exponent
        need(x == start and (len(word) % 2 or sum(word) % 2), 'comparison cycle lacks primitive even-even antecedent')
        for i in range(len(word)):
            for j in range(i+1, len(word)):
                _, total, mismatch = context_exponent(word, i, j)
                gap = abs(xs[j]-xs[i])
                two = valuation(gap, 2)
                need(two == total+mismatch, 'comparison first-mismatch identity')
                need(gap >= 2**two*m**valuation(gap, m), 'ordinary comparison smooth-core bound')
    out = ev/'output'
    out.mkdir(exist_ok=True)
    (out/'cyclic_cuts.json').write_text(json.dumps(dict(native=rows, retained=groups, leastness=least,
                                                      discovered=discovered), indent=2)+'\n')
