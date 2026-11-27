"""Exact first tests of the matched-congruence repair and second-row repair."""
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / 'matched_paths/evidence'
sys.path.insert(0, str(ROOT))
from util.sources import Table, physical, need


def classify(aa, bb, mod, n, q):
    need((aa*n+bb*q) % mod == 0, 'rational source satisfies cleared congruence')
    h = gcd(aa, mod)
    if bb % h:
        return 'empty', None
    ell = mod//h
    need(gcd(q, ell) == 1, 'surviving modulus is prime to the denominator')
    residue = (-bb//h)*pow(aa//h, -1, ell) % ell if ell > 1 else 0
    need((q*residue-n) % ell == 0, 'surviving class equals rational source residue')
    return 'class', ell


def matched_test(word):
    t = Table(physical(word))
    n, q = int(t.ns[0]), int(t.q)
    pairs = [(i, j) for i in sorted({0, 1, t.k//4, t.k//2, t.k-2}) if i < t.k-1
             for j in range(i+1, t.k)]
    stats = dict(constraints=0, empty=0, nontrivial=0, same_source_recurrence=True)
    for i, j in pairs:
        cuts = (i, j, i+t.k, j+t.k)
        fwd = [(F(int(t.pp[z]), 2**t.sp[z]), F(int(t.cp[z]), 2**t.sp[z])) for z in (i, j)]
        ends = fwd+[(t.match[z][0]*a, t.match[z][0]*b+t.match[z][1]) for z, (a, b) in zip((i,j), fwd)]
        for a, b in ends:
            den = lcm(a.denominator, b.denominator)
            aa, bb = int(a*den), int(b*den)-den
            kind, ell = classify(aa, bb, 2*den, n, q)
            need(kind == 'class', 'two-adic endpoint parity is solvable')
        for edge, (u,v) in enumerate(zip(cuts,cuts[1:]+cuts[:1])):
            g = t.content(u,v)
            a = ends[(edge+1)%4][0]-ends[edge][0]
            b = ends[(edge+1)%4][1]-ends[edge][1]
            den = lcm(a.denominator,b.denominator)
            kind, ell = classify(int(a*den),int(b*den),den*g,n,q)
            stats['constraints'] += 1
            stats['empty'] += kind == 'empty'
            stats['nontrivial'] += kind == 'class' and ell > 1
    return stats


def decode(c, length, total):
    """Unique literal positive-exponent word with prescribed numerator/counts."""
    prefix = []
    for remaining in range(length, 1, -1):
        diff = c-3**(remaining-1)
        if diff <= 0:
            return dict(ok=False, reason='nonpositive remainder', prefix=prefix,
                        residual=str(c), remaining=remaining, sum_left=total)
        e = (diff & -diff).bit_length()-1
        if e < 1 or total-e < remaining-1:
            return dict(ok=False, reason='no positive exponent budget', prefix=prefix,
                        residual=str(c), remaining=remaining, sum_left=total)
        prefix.append(e)
        c, total = diff >> e, total-e
    return dict(ok=c == 1 and total >= 1, reason='terminal numerator',
                prefix=prefix, residual=str(c), remaining=1, sum_left=total)


def barycentre(word):
    row = physical(word)
    k,e,c,d = row['k'],row['e'],int(row['c']),int(row['d'])
    need((4*c+d)%3 == 0, 'integer target numerator for B=(4X+1)/3')
    need(F(int(row['nums'][k-1]), int(row['q'])) == (4*F(c,d)+1)/3,
         'barycentre is the existing predecessor of the opposite canonical value')
    result = decode((4*c+d)//3,k,e)
    need(result['reason'] == 'terminal numerator' and result['residual'] == '7'
         and result['sum_left'] == 4, 'exact final forcing-seven boundary')
    repaired_c = (4*c+d)//3 - 6*2**(e-4)
    repaired = decode(repaired_c,k,e)
    need(repaired['ok'], 'replacing the boundary seven by one gives a literal word')
    need(gcd(d,6*2**(e-4)) == 1, 'unit repair destroys integer closure when D divides the old numerator')
    result['source_k'] = k
    result['source_e'] = e
    result['source_min_floor'] = int(min(row['nums'])//row['q'])
    result['is_existing_source_state'] = True
    result['forcing_one_repair_decodes'] = repaired['ok']
    result['repair_numerator_difference'] = str(6*2**(e-4))
    # Test all canonical rotations, with the same complete source and counts.
    x = F(c,d)
    failures = 0
    for a in word:
        cc = x*d
        need(cc.denominator == 1 and (4*cc+d).numerator % 3 == 0,
             'rotated target numerator')
        test = decode(int((4*cc+d)/3),k,e)
        need(test['reason'] == 'terminal numerator' and test['residual'] == '7'
             and test['sum_left'] == 4, 'every canonical cut has terminal forcing seven')
        failures += not test['ok']
        x = (3**(a+4)*(x+1)+2**(a+1))/2**(a+8)
    need(x == F(c,d), 'canonical same-source closure')
    result['rotations'] = len(word)
    result['failed_rotations'] = failures
    return result


words = json.loads((ROOT/'assets/words.json').read_text())
out = dict(congruences={}, barycentre={})
for name, word in [('one_zero',[0]),('one_one',[1]),('one_two',[2]),
                   ('actual_61',words['coprime_contents_61']),
                   ('actual_179',words['sparse_certificates_179'])]:
    out['congruences'][name] = matched_test(word)
    out['barycentre'][name] = barycentre(word)
(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
for name, result in out['congruences'].items():
    print('congruence',name,result)
for name, result in out['barycentre'].items():
    print('barycentre',name,{key:result[key] for key in ('ok','reason','remaining','sum_left','rotations','failed_rotations')},
          'forced_prefix_length',len(result['prefix']))
