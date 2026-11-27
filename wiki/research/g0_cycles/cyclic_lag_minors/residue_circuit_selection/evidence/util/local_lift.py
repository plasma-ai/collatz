"""Expose the exact ordinary local lift behind every selected certificate."""
from checks import require
import circuit_paths
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from packing import ASSET, data_source, context_residues, affine_rows

HERE=circuit_paths.OUTPUT


def local_class(bits,left,right,mu=3,c=1):
    require(left <= 0 <= right, 'local_lift.py: left <= 0 <= right')
    # Integrality of all backward odd rows is one congruence mod mu^t.
    t=sum(bits[j%len(bits)] for j in range(left,0))
    U,V=1<<right,mu**t
    P=1;S=0
    for j in range(right):
        if bits[j%len(bits)]:P,S=mu*P,mu*S+c*(1<<j)
    r2=-S*pow(P,-1,U)%U if U>1 else 0
    S=0
    for j in range(-left):
        if bits[(left+j)%len(bits)]:S=mu*S+c*(1<<j)
    r3=S*pow(1<<(-left),-1,V)%V if V>1 else 0
    r=r2+U*((r3-r2)*pow(U,-1,V)%V) if V>1 else r2
    return r,U*V,right,t


def ceil(q):return -((-q.numerator)//q.denominator)


def main():
    data=json.loads(ASSET.read_text())
    words={name:w for name,w,mu,c in data['sources']}
    words.update({'long trial '+str(r['trial']):r['word'] for r in data['long']})
    out=[]
    for row in json.loads((HERE/'packing.json').read_text()):
        name=row['name'];wr,bits,D,ns,_,lo,hi,cut=data_source(words[name])
        cases=[('pair',row['pair']),('primitive',row['primitive'])]
        if row['triple']:
            cases += [('triple '+str(i+1),c) for i,c in enumerate(row['triple']['certificates'])]
        for kind,cc in cases:
            if cc is None:continue
            a,b,d=map(int,[cc['a'],cc['b'],cc['den']])
            M=int(cc.get('divisor',row['M']))
            r,L,h,t=local_class(bits,*cc['full_window'])
            u=F(a*L,d*M);v=F(a*r+b,d*M)
            require(u.denominator == v.denominator == 1, 'local_lift.py: u.denominator == v.denominator == 1')
            k0,k1=ceil((lo-r)/L),int((hi-r)//L)
            require(k0 > k1, 'local_lift.py: k0 > k1')
            # These are literal ordinary lifts, of either sign. Verify every
            # local row and both endpoint residues for three such lifts.
            ar=affine_rows(bits,list(range(cc['full_window'][0],cc['full_window'][1]+1)))
            for k in [-1,0,1]:
                m=r+L*k
                for j in range(cc['full_window'][0],cc['full_window'][1]):
                    aa,bb=ar[j];x=aa*m+bb
                    require(x.denominator == 1 and int(x) % 2 == bits[j % len(bits)], 'local_lift.py: x.denominator == 1 and int(x) % 2 == bits[j % len(bits)]')
                require(F(a * m + b, d * M) == int(u) * k + int(v), 'local_lift.py: F(a * m + b, d * M) == int(u) * k + int(v)')
            q=D//math.gcd(D,ns[0]);actual=F(a*ns[0]+b*D,d*D)
            require(actual, 'local_lift.py: actual')
            # Literal clearing must homogenize the constant coefficient too.
            clear=q*actual
            require(clear.denominator == 1, 'local_lift.py: clear.denominator == 1')
            norm=abs(clear.numerator)
            for p in [2,3]:
                while norm%p==0:norm//=p
            require(norm >= 1, 'local_lift.py: norm >= 1')
            out.append({'name':name,'kind':kind,'full_window':cc['full_window'],
                        'class_residue':str(r),'class_modulus':str(L),
                        'class_precision':[h,t],'class_residue_bits':r.bit_length(),
                        'class_modulus_bits':L.bit_length(),
                        'lift_slope':str(u),'lift_intercept':str(v),
                        'lift_slope_bits':abs(int(u)).bit_length(),
                        'interval_lift_indices':[k0,k1],
                        'normalized_interval_width':str(abs(F(a,d*M))*(hi-lo)),
                        'clearing_norm_bits':norm.bit_length()})
    expected = {
        'original 306': ([28, 2], 32, 21),
        'modified 306': ([65, 129], 270, 262),
        'third 306': ([106, 109], 279, 259),
        'long trial 1': ([24, 388], 639, 620),
        'long trial 3': ([30, 33], 83, 63),
    }
    for row in out:
        require(row['interval_lift_indices'] == [0, -1], 'empty paid lift interval pin')
        if row['kind'] == 'pair':
            precision, qbits, ubits = expected[row['name']]
            require(row['class_precision'] == precision and row['class_modulus_bits'] == qbits
                    and row['lift_slope_bits'] == ubits, 'full local cost pin')
    original = json.loads((HERE/'packing.json').read_text())[0]
    aa, bb, dd = map(int, (original['pair'][key] for key in ['a', 'b', 'den']))
    content = math.gcd(aa, bb)
    old_modulus = dd * original['M']
    new_modulus = old_modulus // math.gcd(content, old_modulus)
    local_root = 2249553343
    value = (aa // content) * local_root + bb // content
    require(content == 81 and old_modulus == 195689447424
            and new_modulus == 2415919104, 'primitive modulus loss pin')
    require(value == 2894300077621248 and value % new_modulus == 0
            and value % old_modulus == 53150220288, 'unreduced modulus counterexample')
    original_class = next(row for row in out if row['name'] == 'original 306'
                          and row['kind'] == 'pair')
    require(int(original_class['class_residue']) == local_root, 'counterexample is an ordinary local lift')
    (HERE/'local_lift.json').write_text(json.dumps(out,indent=2))
    for r in out:
        print({k:v for k,v in r.items() if k not in ['class_residue','class_modulus','lift_slope','lift_intercept','normalized_interval_width']})


if __name__=='__main__':main()
