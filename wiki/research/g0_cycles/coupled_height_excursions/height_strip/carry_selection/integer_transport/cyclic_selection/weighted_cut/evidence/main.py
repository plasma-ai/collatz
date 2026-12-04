"""Exact word-weighted cut certificates and their scoped counterexamples.

Run from the repository root with uv run --no-sync python -O followed by
this path. Expected runtime is under one minute. --quick is full scope.
Reconstructs 45 input evaluations (rotations may repeat): 16 named source
controls, 9 stress words, 12 retained full-U sources and 8 additional full-U
controls, including the forcing-125 and forcing-251 empty half cells.
Checks all roots of the weighted cut bound, the 82-letter forward-context
counterexample, coefficient bounds, actual-forcing and comparison cycles,
cyclotomic overlap and the exact forcing-1909 leastness-scope counterexample.
This establishes no universal source-conditioned inequality.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / 'evidence'
sys.path.insert(0, str(HERE / 'util'))
from envelopes import need, bounds, bound_min, contexts, exact_prefix_envelope, cyclotomic_at
import comparisons
sys.path.insert(0, str(SOURCE / 'util'))
from model import profile, rho, compositions


def coefficients(p, out):
    w, n = p['w'], len(p['w'])
    epsilon = F(2**sum(w)-3**n, 2**sum(w)+3**n)
    results = []
    for record in out['roots']:
        r = record['root']
        i, j, _, backward, d = record['certificate'][1:]
        lam, beta = F(1), F(0)
        slopes, offsets = [None]*n, [None]*n
        for k in range(n):
            index = (r+k) % n
            slopes[index], offsets[index] = lam, beta
            lam, beta = 3*lam/2**w[index], (3*beta+1)/2**w[index]
        C = sum(min(F(1), 1/v) for v in slopes)
        den = 2**d*3**backward
        K, J = abs(slopes[i]-slopes[j])/den, abs(offsets[i]-offsets[j])/den
        gamma = C*K/(6*epsilon)+J
        pruned = record['upper']*K+J
        need(record['certificate'][0] <= pruned <= gamma, 'coefficient upper bounds')
        results.append(dict(root=r, K=K, J=J, gamma=gamma, pruned=pruned))
    return dict(gamma=max((r['gamma'] for r in results), default=F(0)),
                pruned=max((r['pruned'] for r in results), default=F(0)), roots=results)


def check_words():
    inputs = json.loads((HERE/'assets/words.json').read_text())
    need(len(inputs) == 45, 'complete retained input list')
    groups = {name: sum(r['group'] == name for r in inputs) for name in
              ('named_control', 'stress', 'retained_full_u', 'additional_full_u')}
    need(groups == dict(named_control=16, stress=9, retained_full_u=12,
                        additional_full_u=8), 'input group scopes')
    expected = {
        'W1016': F(513372680440391, 38559162405224448),
        'W2337': F(2494294133, 527254421504),
        'corridor233': F(62311, 4525461),
    }
    literal_expected = {
        'W1016': F(669763, 8388608),
        'W2337': F(1280473, 100663296),
        'corridor233': F(1591, 55296),
    }
    rows = []
    for source in inputs:
        name, f = source['name'], source['forcing']
        p = profile(source['word'])
        w, x = p['w'], p['x']
        n, s = len(w), sum(w)
        need(all(w != w[d:]+w[:d] for d in range(1, n) if n % d == 0),
             'primitive retained word')
        need(all(x[i] > 0 and 3*x[i]+1 == 2**w[i]*x[(i+1) % n]
                 for i in range(n)), 'same positive source at every phase')
        need(all((f*v).denominator == 1 for v in x), 'actual-forcing ordinary source')
        if source['group'] in ('retained_full_u', 'additional_full_u'):
            need(all(u.denominator == 1 for u in p['U']), 'full unit U')
        if source['group'] == 'additional_full_u':
            need(min(x) >= 3, 'additional full-U size condition')
        B = bound_min(n, s)
        need(min(x) < B, 'exact scalar minimum bound')
        out = bounds(p)
        need(out['bound'] < 1, 'weighted certificate on retained word')
        actual_root = min(range(n), key=lambda i: x[i])
        if min(x) >= 3:
            record = next(r for r in out['roots'] if r['root'] == actual_root)
            need(min(x) < record['upper'], 'actual minimum retained by strict bounds')
            _, i, j, _, backward, d = record['certificate']
            need(abs(x[i]-x[j])/(2**d*3**backward) <= record['certificate'][0],
                 'actual quotient lies in its certified envelope')
        coeff = coefficients(p, out)
        if source['group'] == 'additional_full_u':
            need(coeff['gamma'] < 1, 'separated coefficient test on eight controls')
        row = dict(name=name, group=source['group'], forcing=f,
                   S_den=p['S'][0].denominator, U_den=p['U'][0].denominator,
                   minimum=min(x), certificate=out, coefficients=coeff)
        if name in expected:
            need(out['bound'] == expected[name], 'named weighted bound')
            literal, _ = exact_prefix_envelope(p, B)
            need(literal[0] == literal_expected[name], 'named literal prefix bound')
            global_width = F(3, 2)**(n-1)*(B+1)-1
            coarse = min(global_width/c['den'] for c in contexts(p))
            need(coarse > 1, 'scalar width estimate does not force a cut')
            row.update(literal_bound=literal, scalar_bound=coarse)
        if name == 'word_82_130_1':
            need(min(c['ratio'] for c in contexts(p)) ==
                 F(48656333659161702553636419132889969529,
                   30850002954640544008749537869623167415) > 1,
                 'complete forward-context counterexample')
            need(bounds(p, weighted=False)['bound'] == F(16157, 8192),
                 'unweighted two-sided failure')
            need(out['bound'] < F(11, 40), 'weighted repair')
            need(coeff['gamma'] > F(3, 2) and coeff['pruned'] < F(11, 40),
                 'root pruning cannot be dropped for these selected pairs')
        g = gcd(p['t'], p['a'])
        factors = cyclotomic_at(2**(p['a']//g), 3**(p['t']//g), 2*g)
        need(all(f*rho(w) % v == 0 for v in factors.values()),
             'actual-forcing cumulative conductor factors')
        if source['group'] == 'named_control':
            row['actual_forcing'] = comparisons.bound(3, f, [int(f*z) for z in x], w)
        rows.append(row)
    return rows


def check_census_scope():
    f = 1909
    for n in range(2, 7):
        for s in range(n, 2*n):
            den = 2**s-3**n
            if den <= 0:
                continue
            need(all(f*rho(w) % den for w in compositions(n, s)),
                 'no forcing-1909 word in the shorter slope band')
    w = (1, 1, 1, 1, 1, 1, 6)
    den = 2**sum(w)-3**len(w)
    need(f*rho(w) % den == 0 and len(w) == 7, 'slope-band minimum seven')
    need(3*415+f == 2*1577 and 3*1577+f == 16*415 and 415 != 1577,
         'actual nonfixed period-two competitor outside the band')
    factors = cyclotomic_at(32, 27, 10)
    lcm = 1
    for v in factors.values():
        lcm = lcm*v//gcd(lcm, v)
    need((32**10-27**10)//lcm == 5 and all(lcm % v == 0 for v in factors.values()),
         'separate cyclotomic factors lose a cumulative factor five')
    return dict(forcing=f, band_word=w, shorter_word=(1, 4), shorter_values=(415, 1577),
                factors=factors, product_over_lcm=5)


def check_comparisons():
    rows = []
    for mu, f, start in ((3, -1, 1), (3, -1, 5), (3, -1, 17),
                         (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        xs, w = comparisons.cycle(mu, f, start)
        need(len(w) % 2 or sum(w) % 2, 'absent primitive even-even antecedent')
        rows.append(dict(multiplier=mu, forcing=f, values=xs, word=w,
                         checks=comparisons.bound(mu, f, xs, w)))
    return rows


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    results = {}
    for name, fn in [('source_words', check_words), ('scope_controls', check_census_scope),
                     ('comparison_cycles', check_comparisons)]:
        try:
            results[name] = fn()
        except Exception as exc:
            checker.check(name, False, str(exc))
            return checker.finish()
        checker.check(name, True)
    (output/'certificates.json').write_text(json.dumps(results, default=str, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
