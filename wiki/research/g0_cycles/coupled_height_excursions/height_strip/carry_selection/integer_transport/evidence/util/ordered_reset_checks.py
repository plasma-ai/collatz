"""Single-center reset identities, balanced growth and finite source controls."""

import json
from fractions import Fraction as F
from pathlib import Path

from .cut_spacing import context_cut, signed_coordinates, source_values, width_length
from .model import rho
from .return_words import BPAIR, EXP, LOOPS, MID, PRE, SUF, signed_check


def concat(*pairs):
    return tuple(sum((pair[i] for pair in pairs), ()) for i in range(2))


def power(pair, count):
    return tuple(word*count for word in pair)


def affine(word):
    return F(3**len(word), 2**sum(word)), F(rho(word), 2**sum(word))


def check_source(pair, need, local=False):
    signed_check(*pair, need)
    word = pair[0]+pair[1]
    forcing, xs = source_values(word, need)
    p = signed_coordinates(word, forcing, xs, need)
    need(p['D'] % forcing == 0 and forcing > 1, 'full-U source misses ordinary S')
    need(all(u.denominator == 1 for u in p['U']), 'every signed phase is integral')
    need(max(p['H']) == 3 and len(set(p['H'])) > 1, 'changing height-three source')
    need(p['a'] < 2*p['t'], 'source exponent mean below two')
    seam = F(xs[p['t']], forcing)
    need(seam == F(rho(pair[1])-2**sum(pair[1]), p['D']), 'independent physical seam')
    if local:
        modulus = 2**(max(sum(pair[1]), sum(pair[0])-3)+1)
        Y = seam.numerator*pow(seam.denominator, -1, modulus) % modulus
        if Y == 0:
            Y += modulus
        ends = []
        for start, half in zip((8*Y+1, Y), pair, strict=True):
            x = start
            for exponent in half:
                value = 3*x+1
                need(x > 0 and x % 2 == 1 and (value & -value) == 2**exponent,
                     'ordinary local cylinder has exact positive phases')
                x = value >> exponent
            ends.append(x)
        need(8*ends[0]-ends[1] == -1, 'local signed seam is exact')
        need(tuple(ends) != (Y, 8*Y+1), 'ordinary local cylinder does not close')
    return word, forcing, xs, p


def check_ordered_resets(need):
    ev = Path(__file__).resolve().parents[1]
    controls = json.loads((ev/'assets/cut_controls.json').read_text())
    C = LOOPS['C']
    lower_pair, upper_pair = concat(power(BPAIR, 4), C), concat(power(BPAIR, 5), C)
    f, beta_f = affine(lower_pair[1])
    e, beta_e = affine(upper_pair[1])
    b, beta_b = affine(BPAIR[1])
    center = beta_b/(b-1)
    q, r = center.denominator, center.numerator
    need(0 < f < 1 < e and (q, r) == (588665, 5106041), 'balanced macro slopes and center')
    need((len(lower_pair[1]), sum(lower_pair[1]), len(upper_pair[1]), sum(upper_pair[1]))
         == (58, 92, 72, 114), 'exact balanced macro totals')
    def reset(word):
        return q*rho(word)-r*(3**len(word)-2**sum(word))
    pair, slope, beta, upper_count = ((), ()), F(1), F(0), 0
    rows = []
    for n in range(1, max(controls['balanced_sample_counts'])+1):
        use_upper = slope <= 1
        block = upper_pair if use_upper else lower_pair
        mult, add = (e, beta_e) if use_upper else (f, beta_f)
        old = pair[1]
        pair = concat(pair, block)
        upper_count += use_upper
        slope, beta = mult*slope, mult*beta+add
        need(f <= slope <= e and affine(pair[1]) == (slope, beta), 'exact ordered balanced prefix')
        need(reset(pair[1]) == 3**len(block[1])*reset(old)+2**sum(old)*reset(block[1]),
             'single-reference integer reset composition')
        need(n*min(beta_f, beta_e)*f/e <= beta <= n*max(beta_f, beta_e)*e/f,
             'linear intercept bounds')
        need(29*sum(pair[1])-46*len(pair[1]) == -6*upper_count, 'no uniform surplus from balance')
        if n not in controls['balanced_sample_counts']:
            continue
        word, forcing, xs, p = check_source(concat(PRE, MID, pair, SUF), need, n in {1, 8, 128})
        need(forcing == p['D'], 'sampled balanced target gate is one')
        need((min(xs) > forcing) == (n >= 2), 'sampled balanced size qualification')
        need(F(reset(pair[1]), q*2**sum(pair[1])) == beta-center*(slope-1),
             'normalized single-reference reset')
        cut = context_cut(word, forcing, xs, need)
        need(cut is not None, 'balanced source has a strict context cut')
        rows.append(dict(n=n, t=p['t'], a=p['a'], cut=cut))
    for count in (0, 1, 4, 16, 64):
        word = C[1]+BPAIR[1]*count
        mult, add = affine(word)
        need(add-center*(mult-1) == b**count*(affine(C[1])[1]-center*(affine(C[1])[0]-1)),
             'exact reset amplification with fixed reference denominator')
    long_rows = []
    for (n, m), expected in zip(controls['long_arc_counts'],
                                ((173, 7, 11), (114, 7, 11), (54, 7, 11), (186, 6, 9)), strict=True):
        pair = concat(PRE, power(EXP, n), MID, power(C, m), SUF)
        word, forcing, xs, p = check_source(pair, need)
        need(min(xs) > forcing, 'long-context test has minimum above one')
        cut = context_cut(word, forcing, xs, need)
        need(cut is not None, 'large-width source has a local cut')
        need((width_length(xs, forcing), cut['length'], cut['total']) == expected,
             'large-width witness context lengths and totals')
        long_rows.append(dict(n=n, m=m, t=p['t'], a=p['a'], cut=cut))
    out = ev/'output'
    out.mkdir(exist_ok=True)
    (out/'ordered_resets.json').write_text(json.dumps(dict(balanced=rows, long_arcs=long_rows), indent=2)+'\n')
