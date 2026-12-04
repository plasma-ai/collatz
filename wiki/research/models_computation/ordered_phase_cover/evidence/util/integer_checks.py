"""Declared finite checks for the common-integer and full-conductor covers.

No cached output is read. All inputs are generated from their mathematical
domains or read from the owner's complete native-word assets.
"""
from fractions import Fraction as F

from .band_language import req, numerators, log_ratio_bounds
from . import band_language, band_audit, ordinary_cylinders, residue_lifts
from . import common_level_cover, streamed_level_cover, common_level_checks


def language_tests():
    out = band_language.first_tests()
    req(out['binary_signature_and_product_checks'] == 9950, 'complete binary signature domain')
    req(all(v['separation_violations'] == 0 for v in out['mandatory_full_witnesses']),
        'both complete proper-denominator words defeat the pair-only consumer')
    D,C = numerators((2,2))
    req(D == 7 and C == [7,7], 'equal phases can be an integral repeated terminal word')
    req(band_language.language(3,5,3,[1])[0] == 8, 'repeated ranks give a relaxed language')
    actual = set()
    for J in ([],[1]):
        w = residue_lifts.word(3,5,J)
        actual.update(tuple(w[j:]+w[:j]) for j in range(3))
    req(len(actual) == 6, 'actual common-choice cyclic language is smaller')
    print('  positive-label signatures: 9950; full-word pair tests: both survive')


def rotation_visits():
    checked = 0
    for theta in (F(7,12), F(179,306), F(9126,15601)):
        for p,q in ((1,2),(3,5),(7,12)):
            for n in (1,2,7,19):
                for start in (F(0),F(1,13)):
                    for lo,hi in ((F(0),F(1,3)),(F(1,7),F(5,7))):
                        visits = sum(lo <= (start+j*theta) % 1 < hi for j in range(n))
                        bound = n*(2*q*abs(theta-F(p,q))+F(2,q))+q
                        req(abs(visits-n*(hi-lo)) <= bound, 'uniform interval-visit bound')
                        checked += 1
    req(checked == 144, 'declared rational visit domain')


def cylinder_tests():
    out = ordinary_cylinders.first_tests()
    req([x['nodes'] for x in out['finite_band']] == [13232,55471], 'complete finite band trees')
    for K,hi,nodes in ((F(16,5),10**10,20075),(F(173,50),10**10,87984),
                       (F(19,5),10**10,237313),(F(8),10**6,26429)):
        z = ordinary_cylinders.run(3,hi,K)
        req(not z['cycles'] and not z['unresolved'] and z['nodes'] == nodes,
            'complete wider interval first test')
    # Construct one actual ordinary h in the common residue of each long
    # lower-mechanical prefix. The complete conductor is negative.
    Xlo,Xhi,_ = log_ratio_bounds(512)
    for n in (16,64,256):
        V = [(j*Xlo) >> 512 for j in range(n+1)]
        req(V == [(j*Xhi) >> 512 for j in range(n+1)], 'certified mechanical prefix')
        w = [V[j+1]-V[j] for j in range(n)]
        P,C,total,lower = 1,0,0,3
        for a in w:
            P,C,total = 3*P,3*C+(1 << total),total+a
            req((1 << total) < P < (2 << total), 'finite multiplier strictly between one and two')
            lower = max(lower,-(-(C-(1 << total))//((3 << total)-P)))
        modulus = 2 << total
        res = (((1 << total)-C)*pow(P,-1,modulus)) % modulus
        h = lower+(res-lower) % modulus
        x = h
        for a in w:
            z = 3*x+1
            req((z & -z) == 1 << a, 'same positive integer gives every native letter')
            x = z >> a
            req(h < x <= 3*h+1, 'long actual prefix confined to band')
        req((1 << total)-P < 0 and x != h, 'prefix is not a positive cycle')
    print('  complete ordinary band cylinders: 68703 nodes; wider and long-prefix tests passed')


def residue_tests():
    out = residue_lifts.first_tests()
    shallow = out['witnesses']['19/5']
    req(shallow['B'] == 3 and shallow['span'] == 4 and not shallow['rejected'],
        'shallow common-order criterion has the stated rational counterexample')
    expected = {'19/5': (8,6,106), '5/7': (6,1,10),
                'wide_word': (43,23624647553,8653787578542),
                'prime_word': (37,425837110,134352625272)}
    for name, values in expected.items():
        z = out['common_lift_tests'][name]
        req((z['B'],z['W'],z['span']) == values and not z['cover'], 'full-conductor common-lift witness')
    print('  common residue lifts preserve native controls and reject both full wide words')


def common_tests():
    out = common_level_cover.first_tests()
    for name,variables,nodes in (('wide_word',116,7),('prime_word',118,3)):
        z = out['wide_covers'][name]
        req(z['variables'] == variables and z['counts']['nodes'] == nodes,
            'complete one-level families around the mandatory wide words')
    D,C,ids,co,ps,qs = common_level_cover.band_data(5,8)
    req((D,C,co) == (13,319,[36,32]), 'interval-gcd counterexample data')
    bits,why = common_level_cover.completion(23,D,C,ids,co,ps,qs,{})
    req(bits is None and why['kind'] == 'missing_native_radix_digit', 'exact digits repair the false scalar consumer')
    checked = common_level_checks.first_tests()
    req(checked['native_crosscheck'] == dict(cases=216,words=8373,ordinary_profiles=1),
        'complete declared native family enumeration')
    req(checked['band_crosscheck'] == dict(cases=5,words=66070), 'complete small band enumeration')
    for z in checked['fixed_depth']:
        req(z['alive'] == z['branches'] == z['native_checks'], 'same integer realizes both surviving ends')
    print('  exact common-level covers agree with 74443 brute words; both wide families empty')


def streamed_tests(quick):
    if quick:
        for r,A in ((41,65),(306,485)):
            z = streamed_level_cover.run(r,A,'left')
            req(not z['cycles'] and not z['unresolved'], 'quick streamed cover fully empty')
        return
    out = streamed_level_cover.first_tests()
    req([z['counts']['nodes'] for z in out['large']] == [1023,28241], 'complete large common-J covers')
    print('  streamed common-level covers: 1023 and 28241 states, no unresolved leaves')


def audit_tests(quick):
    out = band_audit.first_tests(quick)
    cf = out['continued_fraction']
    print('  certified periods: 5715 candidates, 46 height residuals;',
          cf['upper_tested'], 'upper convergents; last zero-based index',cf['largest']['index'])


def tests(quick):
    return [
        ('native prefix separation and positive-letter signatures', language_tests),
        ('uniform rational interval visits', rotation_visits),
        ('ordinary correlated cylinders and unbounded-depth obstruction', cylinder_tests),
        ('full-conductor common residue lifts and their shallow counterexample', residue_tests),
        ('complete common-level covers and same-integer end tests', common_tests),
        ('streamed common-level covers and exact size bounds', lambda: streamed_tests(quick)),
        ('certified band periods and all residual integer minima', lambda: audit_tests(quick)),
    ]
