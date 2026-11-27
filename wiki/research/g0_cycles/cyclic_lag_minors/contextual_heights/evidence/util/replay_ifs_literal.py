"""Independent literal-row replay of the retained terminal-tail witness."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import affine_guard as ag

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
def main():
    meta=json.loads((HERE/'ifs_tail.json').read_text())
    data=json.loads((HERE/'ifs_tail_digits.json').read_text())
    alphabet={B:w for B,w in data['alphabet']}
    def bits(word):
        return [b for e in word for b in [1]+[0]*(e-1)]
    full=bits(meta['prefix'])+[b for B in data['digits'] for b in alphabet[B]]+[0]*meta['E']+bits(meta['suffix'])
    positions=[i for i,b in enumerate(full) if b]
    word=[v-u for u,v in zip(positions,positions[1:]+[len(full)])]
    ns,actual_bits,D=ag.source(word)
    ag.require(actual_bits==full,'literal parity reconstruction')
    ag.require(min(ns)==ns[0] and len(set(ns))==len(ns),'minimum and primitivity')
    for i,b in enumerate(full):
        ag.require(2*ns[(i+1)%len(ns)]==(3 if b else 1)*ns[i]+b*D,'every literal cyclic row')
    m=F(ns[0],D); delta=1279-m
    ag.require(0<delta<F(1,2**1143),'exact strict defect from literal reconstruction')
    q=D//gcd(D,ns[0])
    ag.require(q==m.denominator and gcd(q,6)==1,'literal conductor')
    ag.require(all(n*q%D==0 for n in ns),'every label clears with the same q')
    cleared=q*delta
    ag.require(cleared.denominator==1,'degree-one clearing')
    v2=ag.valuation(cleared.numerator,2); v3=ag.valuation(cleared.numerator,3)
    core=cleared.numerator//(2**v2*3**v3)
    ag.require(core>=1,'cleared two-three floor')
    out={'A':len(full),'K':len(word),'all_literal_rows_checked':True,
         'strict_positive_minimum':True,'distinct_labels':len(set(ns)),
         'defect_v2':v2,'defect_v3':v3,'conductor_bits':q.bit_length(),
         'cleared_norm_bits':core.bit_length(),'defect_bound_2pow_minus1143':True}
    (HERE/'replay_ifs_literal.json').write_text(json.dumps(out,indent=2))
    print(out)


if __name__ == "__main__":
    main()
