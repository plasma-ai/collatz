"""Exact half-cut identities, finite legal cells and literal context widths.

Uses the 16 retained modular-transport source words. Replays all rotations,
three complete small legal cells, six comparison doubles, and the stated
smooth-core and common-prefix certificates. No ordinary-source supplier is
inferred from these finite rational controls.
"""
from fractions import Fraction
from functools import reduce
from math import gcd
import json
import sys

from cycle_cells import need
from paths import EV, OUT

sys.path.insert(0, str(EV))
from util.model import profile, legal_heights, numerator
from controls import ordinary_cycle


def rho(word, multiplier=3):
    value = total = 0
    for exponent in word:
        value = multiplier * value + 2**total
        total += exponent
    return value


def rotation_check(word, multiplier=3, forcing=1):
    word = tuple(word)
    length, t, a = len(word), len(word)//2, sum(word)//2
    need(length == 2*t and sum(word) == 2*a, 'even-even word')
    D, M = 2**a-multiplier**t, 2**a+multiplier**t
    half, full, heights = [], [], []
    for i in range(length):
        w = word[i:]+word[:i]
        half.append(rho(w[:t], multiplier))
        full.append(rho(w, multiplier))
        heights.append(sum(w[:t])-a)
    for i in range(length):
        j, b = (i+1) % length, a+heights[i]
        need(2**word[i]*half[j] == multiplier*half[i]+2**b-multiplier**t,
             'rotating half numerator')
        need(full[i] == multiplier**t*half[i]+2**b*half[(i+t) % length],
             'half composition')
        need(2**word[i]*full[j] == multiplier*full[i]+D*M, 'full rotation')
        coupled = 2**a*half[i]+2**b*half[(i+t) % length]
        need(coupled == full[i]+D*half[i], 'coupled identity')
    passes = [v % D == 0 for v in full]
    need(len(set(passes)) == 1, 'rotation congruences are redundant')
    return dict(t=t, a=a, D=D, M=M, all_C=all(passes),
                all_M=all(v % M == 0 for v in full),
                actual_forcing_C=all(forcing*v % D == 0 for v in full),
                ordinary=all(Fraction(forcing*v, D*M).denominator == 1 for v in full),
                nonconstant_height=len(set(map(abs, heights))) > 1)


def legal_cell(p):
    qs = list(legal_heights(p['alpha'], p['H'][:p['t']]))
    ns = [numerator(p['c'], q) for q in qs]
    qset, edges = set(qs), []
    for q, value in zip(qs, ns, strict=True):
        for j in range(p['t']):
            qq = list(q)
            qq[j] += 1
            if tuple(qq) in qset:
                edges.append(numerator(p['c'], qq)-value)
    return dict(count=len(qs), zero_count=sum(v % p['D'] == 0 for v in ns),
                edge_gcd_with_D=reduce(gcd, edges, p['D']),
                rows=[(q, v, v % p['D']) for q, v in zip(qs, ns, strict=True)])


def minimum_cut(p):
    gaps = []
    for i, x in enumerate(p['x']):
        for j in range(i+1, len(p['x'])):
            value = abs(x-p['x'][j])
            if not value:
                continue
            n = value.numerator
            for prime in (2, 3):
                while n % prime == 0:
                    n //= prime
            gaps.append((Fraction(n, value.denominator), i, j))
    need(bool(gaps), 'nonconstant source for strict cut')
    return min(gaps)


def minimum_context(p):
    word, n = p['w'], len(p['w'])
    candidates = []
    for length in range(n):
        groups = {}
        for i in range(n):
            key = tuple(word[(i+j) % n] for j in range(length))
            groups.setdefault(key, []).append(p['x'][(i+length) % n])
        for values in groups.values():
            if len(values) < 2:
                continue
            need(len(set(values)) == len(values), 'distinct context terminals')
            ratio = (max(values)-min(values))/(2*3**length*(len(values)-1))
            candidates.append((ratio, length, len(values)))
    return min(candidates)


def main():
    expected_denominators = {
        'den11': (1, 11), 'den24917': (1, 24917), 'den1753': (1, 1753),
        'forcing59': (1, 59), 'forcing2741': (1, 2741),
        'W1016': (6487, 1), 'W2337': (43295774645, 1),
        'L1077': (84997, 439291),
    }
    expected_cuts = {
        'forcing47': ('1/47', 0, 1), 'forcing2617': ('5/2617', 0, 5),
        'W1016': ('79/6487', 0, 2),
        'W2337': ('110434187/43295774645', 27, 40),
        'corridor233': ('1/233', 0, 5), 'projection233': ('1/233', 5, 10),
        'closure2617': ('1/2617', 6, 9),
    }
    expected_contexts = {
        'W1016': ('158/6487', 5, 2),
        'W2337': ('192396737/43295774645', 8, 2),
        'corridor233': ('3/233', 6, 2),
    }
    sources = json.loads((EV/'assets/modular_transport.json').read_text())['sources']
    need(len(sources) == 16, 'retained identity control coverage')
    results = {}
    for source in sources:
        name, word, forcing = source['name'], tuple(source['word']), source['f']
        p = profile(word)
        row = rotation_check(word, forcing=forcing)
        sden, uden = p['S'][0].denominator, p['U'][0].denominator
        row.update(S_den=sden, U_den=uden)
        need(row['all_C'] == (sden == 1), 'C tests ordinary S')
        need(row['all_M'] == (uden == 1), 'M tests full U')
        need(row['actual_forcing_C'] and row['ordinary'], 'actual forcing source')
        for i in range(len(word)):
            w = word[i:]+word[:i]
            A, B = rho(w[:p['t']]), rho(w[p['t']:])
            ell, r = p['ell'][i], p['rr'][i]
            need(2**ell*A+2**r*B == p['D']*p['S'][i], 'exact S identity')
            need(2**r*B-2**ell*A == p['M']*p['U'][i], 'exact U identity')
            need(2**p['a']*A+2**sum(w[:p['t']])*B ==
                 2**(p['a']-ell)*p['D']*p['S'][i], 'exact coupled S identity')
        if name in expected_denominators:
            need((sden, uden) == expected_denominators[name], 'stated conductor defects')
        if name in ('den11', 'den1753', 'forcing59'):
            cell = legal_cell(p)
            need(cell['count'] == {'den11': 4, 'den1753': 79, 'forcing59': 7}[name],
                 'complete legal-cell count')
            need(cell['zero_count'] == 0 and cell['edge_gcd_with_D'] == 1,
                 'full residue group and empty target cell')
            if name == 'den11':
                need(cell['rows'] == [((0, 0, 0, 0), 89, 42), ((0, 0, 1, 0), 101, 7),
                                     ((0, 1, 1, 0), 119, 25), ((1, 1, 1, 0), 146, 5)],
                     'exposed four-state counterexample')
            row['legal_cell'] = cell
        if name in expected_cuts:
            value, i, j = minimum_cut(p)
            need((str(value), i, j) == expected_cuts[name] and 0 < value < 1,
                 'retained strict smooth cut')
            row['minimum_cut'] = (str(value), i, j)
        if name in expected_contexts:
            value, length, count = minimum_context(p)
            need((str(value), length, count) == expected_contexts[name] and 0 < value < 1,
                 'retained context width certificate')
            row['minimum_context'] = (str(value), length, count)
        results[name] = row
    need(set(expected_denominators) <= results.keys(), 'named denominator coverage')
    need(set(expected_cuts) <= results.keys(), 'named cut coverage')
    comparisons = []
    for m, f, start in ((3, -1, 1), (3, -1, 5), (3, -1, 17),
                        (5, 1, 1), (5, 1, 13), (5, 1, 17)):
        cycle = ordinary_cycle(m, f, start)
        row = rotation_check(cycle['word']*2, m, f)
        need(cycle['period'] % 2 or cycle['total'] % 2, 'absent primitive antecedent')
        need(not row['nonconstant_height'], 'comparison double has zero half height')
        need(row['all_C'] and row['all_M'] and row['ordinary'], 'comparison double')
        comparisons.append(dict(cycle=cycle, doubled=row))
    (OUT/'cut_coupling.json').write_text(json.dumps(
        dict(sources=results, comparisons=comparisons), indent=2)+'\n')
    print('Exact half-cut identities, legal-cell obstruction and context certificates passed.')


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    main()
