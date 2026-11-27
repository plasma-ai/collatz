"""Independent literal and affine checks for the residual and full-head compiler repairs."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json

P=Path(__file__).with_name('zero_decoder.py')
spec=importlib.util.spec_from_file_location('z',P)
Z=importlib.util.module_from_spec(spec)
spec.loader.exec_module(Z)
C=Z.C
E=Z.E
P=Path(__file__).with_name('verify_compiler.py')
spec=importlib.util.spec_from_file_location('literal',P)
L=importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)


def main():
    folder=Path(__file__).resolve().parents[1] / 'assets'
    rows=json.loads((folder/'full_cycle_512_1_128.json').read_text())
    special=[r for r in rows if r['h'] in (12,35,48)]
    checked=0
    summary=[]
    for r in special:
        f='o'*r['t']+r['g']
        H=r['H']
        beta=r['aH']-r['aF']
        epsilon=r['bH']-r['bF']
        slope=Q(2)**epsilon/Q(3)**beta
        L.require(L.matrix(f+H)==(slope,3*slope-3),'full center-fixing affine identity')
        residue,bits=C.guard(f)
        L.require(bits==r['bF'] and (residue+3)%4==2,'literal boundary cylinder')
        for K in range(beta,beta+21):
            modulus=2**(bits-1)
            w=((residue+3)//2)*pow(3**K,-1,modulus)%modulus
            if w%3==0:
                w+=modulus
            L.require(w>0 and w%2 and w%3,'positive rough unit')
            x=2*w*3**K-3
            original=w*2**(1+3*(K//2))*3**(K%2)-3
            L.require(L.literal(original,'ou'*(K//2))==x,'original packets')
            meeting=L.literal(x,f)
            end=L.run_inverse(meeting,H)
            L.require(end+3==slope*(x+3),'exact shifted multiplier')
            normalize='UV'*((K-beta)//2)
            owner=L.run_inverse(end,normalize)
            L.require(0<=owner<original,'actual smaller owner')
            L.require(L.literal(owner,''.join({'U':'u','V':'o','P':'p'}[c] for c in (H+normalize)[::-1]))==meeting,
                      'independent forward common future')
            checked+=1
        # For w=1, a complete exponent congruence yields all unbounded K.
        K0=2**r['h']
        period=2**(bits-3)
        for j in (0,1,7):
            K=K0+period*j
            L.require((2*pow(3,K,2**bits)-3)%2**bits==residue,'unbounded K cylinder')
        # Check every factorization in the generalized zero-head class at
        # this exact prefix, including all residual s permitted by t.
        v=Q(0)
        for c in r['g']:
            v=E.F[c](v)
        ag,bg=C.counts(r['g'])
        factors=[]
        for e in range(1,r['t']+1):
            H0=Z.decode(-v.numerator,bg,ag+e)
            if H0 is None:
                continue
            for s in range(r['t']-e+1):
                vv=Q(2)**(1-e-s)*3**s
                J=Z.cycle_head(vv.numerator,vv.denominator.bit_length()-1,2*e-s-1)
                if J is None:
                    continue
                aa,bb=C.counts(J)
                if aa-s>K0:
                    continue
                G=H0+'V'*(r['t']-e-s)+J
                L.require(E.replay(E.state(f),G)==2,'residual compiler')
                factors.append(dict(e=e,s=s,J=J))
        summary.append(dict(h=r['h'],beta=beta,epsilon=epsilon,
                            original_ratio=r['shifted_original_ratio'],
                            K_base=f'2^{r["h"]}',K_period=f'2^{bits-3}',
                            generalized_zero_head_factorizations=factors))
    # The genuinely new residual finishers: no s=0 finish, valid s>0 finish.
    shifted=[]
    for e,s,J in [(11,1,'PPUVVUVV'),(17,1,'PPUVVVVVPVUVV'),(29,2,'PPPVUVVPUVVVUUUVVVVVVV')]:
        L.require(Z.cycle_head(1,e-1,2*e-1) is None,'unshifted finishing failure')
        v=Q(2)**(1-e-s)*3**s
        L.require(E.replay(v,J)==2,'shifted finisher succeeds')
        a,b=C.counts(J)
        change=-2*e+s+2*b-3*a
        L.require(change<0,'strict residual compiler weight')
        shifted.append(dict(e=e,s=s,J=J,beta=a-s,epsilon=b-e-s,change=change))
    print(json.dumps(dict(independent_literal_certificates=checked,
                         packet_families=summary,shifted_finishers=shifted),indent=2))


if __name__=='__main__':
    main()
