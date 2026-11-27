"""Paid arity-four repair, complete pair-sum grid on a declared annulus."""
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import core, grid, source
from control_sources import SOURCES, CTRL, shortcut_from_bits
HERE = OUTPUT

def repair(n, d, multiplier=3, widths=(1, 2, 3, 4, 5, 6)):
    orient = 1 if min(n) > 0 else -1
    m = min((orient * y for y in n))
    rows = []
    for width in widths:
        inds = [i for i, y in enumerate(n) if orient * y <= (1 << width) * m]
        vals = {}
        for i, j in itertools.combinations_with_replacement(inds, 2):
            vals.setdefault(n[i] + n[j], (i, j))
        sums = sorted(vals)
        if multiplier == 3:
            r, b = grid(sums, d)
            v, a, bb, v2, v3 = b
        else:
            b = None
            for i, j in itertools.combinations(range(len(sums)), 2):
                val, vp = core(sums[j] - sums[i], (2, multiplier))
                if b is None or val < b[0]:
                    b = (val, i, j, *vp)
            v, a, bb, v2, v3 = b
            r = {'norm': v / d, 'strict': v < d}
        left, right = (vals[sums[a]], vals[sums[bb]])
        coeff = {}
        for i in left:
            coeff[i] = coeff.get(i, 0) - 1
        for i in right:
            coeff[i] = coeff.get(i, 0) + 1
        coeff = {i: u for i, u in coeff.items() if u}
        real = sums[bb] - sums[a]
        require(real == sum((u * n[i] for i, u in coeff.items())) > 0, 'real == sum((u * n[i] for i, u in coeff.items())) > 0')
        require(real == v * 2 ** v2 * multiplier ** v3, 'real == v * 2 ** v2 * multiplier ** v3')
        Cplus = sum((u for u in coeff.values() if u > 0))
        supp = list(coeff)
        charged_height = Cplus * (max((n[i] for i in supp)) - min((n[i] for i in supp)))
        require(real <= charged_height, 'real <= charged_height')
        rows.append({'width_bits': width, 'labels': len(inds), 'distinct_sums': len(sums), 'arity': len(coeff), 'coeff': sorted(coeff.items()), 'vp': [v2, v3], 'norm': v / d, 'strict': v < d, 'zero_combinations': len(inds) * (len(inds) + 1) // 2 - len(sums), 'height_over_forcing': real / d, 'span_bound_norm': charged_height / (d * 2 ** v2 * multiplier ** v3), 'Cplus': Cplus})
        print(rows[-1], flush=True)
        if v < d:
            break
    return rows

def main():
    out = {}
    large = json.loads((HERE / 'pairs.json').read_text())
    for item in large:
        n, bits, d = source(item['word'])
        name = 'large ' + str(item['trial'])
        print(name, flush=True)
        out[name] = repair(n, d)
        (HERE / 'balanced_sums.json').write_text(json.dumps(out, indent=1))
    for name, word, mu, c in SOURCES:
        if name not in ['original 306', 'modified 306', 'third 306'] and len(word) > 10:
            continue
        n, bits, d = source(word, mu, c)
        print(name, flush=True)
        out[name] = repair(n, d, mu, widths=(1, 2, 3))
        if all((y % d == 0 for y in n)):
            require(all((r['norm'] >= 1 for r in out[name])), "all((r['norm'] >= 1 for r in out[name]))")
    for name, word in [('B165+2', CTRL['edited_word']), ('929 cancelling', CTRL['modular_cancellation_word'])]:
        print(name, flush=True)
        n, bits, d = source(word)
        out[name] = repair(n, d, widths=(1, 2, 3))
    hc = CTRL['high_control']
    lab = shortcut_from_bits([int(c) for c in hc['word']], 3, hc['c'])
    require(all((y.denominator == 1 for y in lab)), 'all((y.denominator == 1 for y in lab))')
    print('native offset 5077565', flush=True)
    out['native offset 5077565'] = repair([int(y) for y in lab], 1, widths=(1, 2, 3))
    require(all((r['norm'] >= 1 for r in out['native offset 5077565'])), "all((r['norm'] >= 1 for r in out['native offset 5077565']))")
    (HERE / 'balanced_sums.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
