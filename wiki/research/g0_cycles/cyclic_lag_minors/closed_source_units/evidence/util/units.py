"""First test of the norm-one height-difference basis repair.

For gcd(A,K)=1, theta^K=2.  If s divides K then theta^s-1 has
norm one and explicit inverse 1+theta^s+...+theta^(K-s).
Apply its first six powers (s=1) or first two (s=2,3,6), retaining
every coefficient and the literal degree clearing of selected minors.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

from flint import fmpz_poly
from phase_minors import matrix_data, core, det
from sources import SOURCES
from full_algebra import require, norm

OUT = OUTPUT


def step(cc, s):
    K = len(cc)
    return [cc[(r-s) % K]*2**(r < s)-cc[r] for r in range(K)]


def test(word, mu=3, c=1, small=False):
    K, A = len(word), sum(word)
    if gcd(K, A) != 1:
        return {'outside_coprime_unit_basis': True}
    w,D,xs,B,q,H,powers,phase,initial,en = matrix_data(word,mu,c)
    mod = fmpz_poly([-2]+[0]*(K-1)+[1])
    out = {'K':K, 'A':A, 'mu':mu, 'c':str(c), 'q':str(q),
           'word':w, 'H':H, 'minimum':str(min(xs)), 'operators': []}
    operators = [(1,6),(2,2),(3,2),(6,2)] if not small else [(1,2)]
    best = None
    for s, maxpower in operators:
        if s >= K or K % s:
            continue
        up = fmpz_poly([-1]+[0]*(s-1)+[1])
        inv = fmpz_poly([int(r % s == 0) for r in range(K-s+1)])
        require((up*inv) % mod == fmpz_poly([1]), 'explicit norm-one inverse')
        require(abs(int(mod.resultant(up))) == 1, 'paid unimodular determinant')
        cc = initial
        for j in range(1,maxpower+1):
            cc = step(cc,s)
            require(fmpz_poly(cc) == (up**j*fmpz_poly(initial)) % mod,
                    'difference operator coefficient identity')
            def entry(r,z):
                return cc[(r-z) % K]*2**(r < z)
            rec = {'s':s,'power':j,'basis_determinant_absolute':1,
                   'row_coefficient_L1_bound':3**j, 'degrees':{}}
            for n in (1,2,3):
                zero = nonzero = subunit = 0
                local = None
                if n == 1:
                    masks = [([0],[z]) for z in range(K)]
                else:
                    masks = []
                    for h,t in product((1,2,3),repeat=2):
                        rows = [(-A*h*i) % K for i in range(n)]
                        if len(set(rows)) < n:
                            continue
                        for z in range(K):
                            cols = [(z-A*t*i) % K for i in range(n)]
                            if len(set(cols)) == n:
                                masks.append((rows,cols))
                for rows,cols in masks:
                    raw = (entry(rows[0],cols[0]) if n == 1 else
                           det([[entry(r,z) for z in cols] for r in rows]))
                    if raw == 0:
                        zero += 1
                        continue
                    nonzero += 1
                    nn = F(core(raw,mu),core(q,mu)**n)
                    subunit += nn < 1
                    if q == 1:
                        require(nn >= 1, 'native-prime ordinary norm floor')
                        require(norm(F(raw,2**(H*n)),3) >= 1,
                                'literal two-three ordinary norm floor')
                    if local is None or nn < local[0]:
                        local = (nn,{'rows':rows,'columns':cols,'degree':n,
                                     'raw_integer_numerator':str(raw),
                                     'norm':str(nn),'norm_approx':float(nn),
                                     'value':str(F(raw,q**n*2**(H*n))),
                                     'entry_clearing_H':H,'determinant_clearing_exponent':n*H,
                                     'row_coefficient_L1_bound':3**j,
                                     's':s,'power':j})
                rec['degrees'][str(n)] = {'nonzero':nonzero,'zero':zero,'subunit':subunit,
                                         'best':None if local is None else local[1]}
                if local is not None and (best is None or local[0] < best[0]):
                    best = local
            out['operators'].append(rec)
    out['best'] = None if best is None else best[1]
    out['subunit'] = sum(z['subunit'] for op in out['operators'] for z in op['degrees'].values())
    return out


def main():
    out = {}
    cases = [z for z in SOURCES if z[0].endswith('306') or len(z[1]) <= 7]
    witness = json.loads((OUT/'height_residues.json').read_text())['modular_cancellation']
    cases.append(('929-cancelling 306',witness['word'],3,1))
    for name,word,mu,c in cases:
        val = test(word,mu,c,small=len(word)<30)
        out[name] = val
        print(name,'subunit',val.get('subunit'), 'best',
              None if not val.get('best') else
              [val['best']['norm_approx'],val['best']['s'],val['best']['power'],val['best']['degree']],
              flush=True)
        if name.endswith('306') and val.get('best'):
            # Literal clearing changes c to q*c; raw integer matrices agree.
            q = int(val['q'])
            cleared = matrix_data(word,mu,c*q)
            require(cleared[4] == 1, 'offset clearing is ordinary')
            chosen = val['best']
            cc = cleared[8]
            for _ in range(chosen['power']):
                cc = step(cc,chosen['s'])
            def entry(r,z):
                return cc[(r-z) % len(word)]*2**(r < z)
            rr, ss, n = chosen['rows'],chosen['columns'],chosen['degree']
            raw = entry(rr[0],ss[0]) if n == 1 else det([[entry(r,z) for z in ss] for r in rr])
            require(str(raw) == chosen['raw_integer_numerator'], 'literal q^degree clearing')
            require(core(raw,mu) == q**n*F(chosen['norm']), 'offset norm cost')
            require(core(raw,mu) >= 1, 'ordinary offset floor')
            val['cleared_forcing'] = str(c*q)
            val['cleared_norm'] = str(core(raw,mu))
    (OUT/'units.json').write_text(json.dumps(out,indent=2))
    print('PASS: norm-one operators, charged minors and native/offset controls',flush=True)


if __name__ == '__main__':
    main()
