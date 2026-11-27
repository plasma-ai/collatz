"""Scalar defect counterexamples and exact global rank-cut controls."""
from fractions import Fraction as Q
import json
from .common import EVIDENCE, CONTROLS, core_words, m, need
from .zones import forced_rows


def sums(word):
    data = m.prepare(word)
    K, depth = len(word), data['budget']-1
    cells = [m.cylinder(data,i,depth,depth) for i in range(K)]
    residues = [cell['residue'] for cell in cells]
    defects = [(1 << data['word'][i])*residues[(i+1) % K]-3*residues[i]-1
               for i in range(K)]
    ranks = [0]*K
    for rank,phase in enumerate(data['order']):
        ranks[phase] = rank
    for defect,cell in zip(defects,cells):
        need(defect % cell['modulus'] == 0, 'least-residue row multiple')
    return data,residues,defects,ranks,(sum(defects),sum(r*d for r,d in zip(ranks,defects)))


def scalar_counterexamples():
    records = json.loads((EVIDENCE/'assets/constructions.json').read_text())['scalar_words']
    need(len(records) == 3, 'three scalar repair witnesses')
    for row in records:
        data,residues,defects,ranks,totals = sums(list(map(int,row['word'])))
        q = Q(data['numerators'][0],data['denominator']).denominator
        need(q == row['denominator'] > 1, 'stated noninteger denominator')
        need(min(data['numerators']) > data['denominator'], 'positive source exceeds one')
        need(all(forced_rows(data,data['budget']-1)), 'counterexample is in the flat domain')
        if row['label'] == 'sum_zero':
            need(totals == (0,-20736), 'unweighted scalar cancellation')
        elif row['label'] == 'rank_zero':
            need(totals == (62208,0), 'rank-weighted scalar cancellation')
        else:
            need(totals == (0,0), 'simultaneous scalar cancellation')
            need(residues == [274375,411563,617345,836257,253945,190459,1405433,
                              307579,461369,719275,705665,156001,863497], 'displayed residues')
            need(defects == [0,0,1492992,-1492992,0,2239488,-2985984,0,
                             1492992,-746496,-1492992,2985984,-1492992], 'displayed defects')
            need(ranks == [0,6,12,9,4,1,7,2,10,5,11,8,3], 'actual ranks')
    retained = dict(core_words())
    first,second,third = [sums(retained[name])[-1] for name in ('pack0','pack2','pack3')]
    need(second[0]*third[0] < 0 and first[1]*second[1] < 0, 'both signs of both scalars')


def cut_identity(values,word,multiplier,offset):
    K = len(values)
    order = sorted(range(K),key=values.__getitem__)
    ranks = [0]*K
    for rank,phase in enumerate(order):
        ranks[phase] = rank
    cuts,partial = [],0
    for phase in order[:-1]:
        partial += ranks[(phase-1) % K]-ranks[phase]
        need(partial >= 1, 'strict rank-cut coefficient on a connected cycle')
        cuts.append(partial)
    area = sum(ranks[i]*(values[i]-values[(i+1) % K]) for i in range(K))
    need(area == sum(c*(values[j]-values[i]) for c,i,j in zip(cuts,order,order[1:])),
         'summation by rank cuts')
    need(multiplier*area == sum(ranks[i]*(((1 << word[i])-multiplier)*values[(i+1) % K]-offset)
                               for i in range(K)), 'literal unit-sensitive rank identity')
    return area,2*sum(cuts),min((values[j]-values[i] for i,j in zip(order,order[1:])),default=None)


def rank_controls():
    expected = [(0,0),(2,2),(242,48),(90,6),(42,6),(42,6),(22,6),
                (27192,370),(16716,294),(1742,60)]
    for (seed,multiplier,offset),pair in zip(CONTROLS,expected):
        values,word = m.actual_cycle(seed,multiplier,offset)
        area,floor,gap = cut_identity(values,word,multiplier,offset)
        need((area,floor) == pair and area >= floor, 'exact literal rank control')
        if seed == 187 and offset == 5:
            normalized = [Q(value,5) for value in values]
            area,floor,gap = cut_identity(normalized,word,3,1)
            need((area,floor,gap) == (Q(27192,5),370,Q(56,5)), 'normalized offset-five control')
            need(gap >= 2 and area >= floor, 'unit rational cycle passes every monotone gap bound')
    for label,bound in [('pack4',99),('pack5',120)]:
        data = m.prepare(dict(core_words())[label])
        values = [Q(n,data['denominator']) for n in data['numerators']]
        area,floor,gap = cut_identity(values,data['word'],3,1)
        need(gap > bound and area >= floor, 'retained noninteger large-gap source')
