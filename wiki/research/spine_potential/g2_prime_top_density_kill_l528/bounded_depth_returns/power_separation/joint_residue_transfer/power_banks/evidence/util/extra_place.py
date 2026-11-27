"""First test of extra-place run forms, including their exact merger charge.

The smallness at 11 is real. A fixed run length lies on a fixed rational
hyperplane, whose elimination replaces that smallness by a lower-dimensional
bank. No uniform Subspace constant is asserted.
"""

from util.checking import need
from pathlib import Path
import importlib.util
import json
import math

HERE=Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
BASE=ROOT/'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns'
spec=importlib.util.spec_from_file_location('extra_place_arithmetic',HERE/'divided_cuts.py')
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)




def vp(x,p):
    x=abs(x)
    need(x!=0,'nonzero valuation')
    n=0
    while x%p==0:
        n+=1
        x//=p
    return n


def strip(x,primes):
    x=abs(x)
    for p in primes:
        while x and x%p==0: x//=p
    return x


def expanded(w):
    T,O,_=a.data(w)
    s=b=0
    pairs=[]
    for d,n in a.runs(w):
        if d==3:
            A=-72*2**s*3**(O-b)
            B=72*2**(s+4*n)*3**(O-b-3*n)
            D=27**n-16**n
            need(A+B==-72*2**s*3**(O-b-3*n)*D,'run pair exact')
            need(vp(A+B,11)==1+vp(n,11),'exact LTE at eleven')
            need(16**n*A+27**n*B==0,'fixed-length exceptional relation')
            need(strip(A+B,(2,3,11))==D//11**(1+vp(n,11)), 'merged outside-S charge')
            pairs.append(dict(n=n,T_start=s,O_start=b,v11=vp(A+B,11),
                              extra_smallness_bits=vp(A+B,11)*math.log2(11),
                              merged_coefficient=str(D),
                              merged_core_outside_2_3_11=str(strip(D,(2,3,11))),
                              merged_core_bits=math.log2(strip(D,(2,3,11))),
                              hyperplane_three_spread=3*n))
        s+=(d+1)*n
        b+=d*n
    return pairs


def main():
    out={}
    for N in (122420,5334230,1215047510):
        w,ys,exitd=a.word_from_res(a.zres(N,480),480)
        w=w[:-1]
        T,O,_=a.data(w)
        ps=expanded(w)
        # y0+81 is split into 7*3^N and 81. Every run pair is kept.
        M=1<<480
        S=(7*pow(3,N+O,M)+81*pow(3,O,M))%M
        s=b=0
        for d,n in a.runs(w):
            if d==3:
                S+=72*2**s*pow(3,O-b-3*n,M)*(2**(4*n)-3**(3*n))
            s+=(d+1)*n
            b+=d*n
        S%=M
        z,prec=ys[-2]
        q=T+a.v2res(22*z+88,prec)
        need(a.v2res(S,480)==q,'expanded exact source bank precision')
        out[str(N)]=dict(word=''.join(map(str,w)),T=T,O=O,q=q,
                         raw_dimension=2+2*len(ps),pairs=ps,
                         smallness_at_11=sum(p['extra_smallness_bits'] for p in ps),
                         merged_dimension=2+len(ps),
                         merged_total_charge=math.log2(7)+sum(p['merged_core_bits'] for p in ps),
                         initial_static_relation=(w[0]==3))
    out['nonpowers']=[]
    for label in ('weak_fake','strong_fake'):
        row=json.loads((BASE/f'terminal_bank/evidence/assets/{label}.json').read_text())
        w=[int(c) for c in row['word'][:128]]
        U=int(row['U_hex'],16)
        ps=expanded(w)
        out['nonpowers'].append(dict(label=label,scope='first 128 literal blocks',
                                    source_charge_bits=math.log2(strip(7*U,(2,3,11))),
                                    number_three_runs=len(ps),
                                    smallness_at_11=sum(p['extra_smallness_bits'] for p in ps),
                                    merged_charge_bits=sum(p['merged_core_bits'] for p in ps)))
    out['fixed_length_elimination']=[dict(n=n,D=str(27**n-16**n),
                                         v11=vp(27**n-16**n,11),
                                         outside_core=str(strip(27**n-16**n,(2,3,11))))
                                    for n in (1,2,3,4,5,11,22)]
    # The shortest next merger leaves the fixed prime set, even with all runs 1.
    need((243+128)==7*53,'second layer introduces prime 53')
    out['second_layer']=dict(coefficient='11*(243+128)=11*7*53',
                            outside_2_3_7_11=53,
                            note='Repeated equal pairs can instead be summed geometrically, with denominator 115; arbitrary pair sequences still need payment.')
    # A merger prime is not necessarily a divisor of the actual endpoint.
    # Hence the endpoint's height is not a prime budget for all merger cores.
    y=7*pow(3,1215047510,43)%43
    for d in map(int,'2223322223222'):
        y=(3**d*y+(81 if d==2 else 99))*pow(2**(d+1),-1,43)%43
    need((y+81)%43==23,'same-source counterexample to endpoint divisibility')
    out['endpoint_prime_budget_counterexample']=dict(N=1215047510,word='2223322223222',
                                                     merger_prime=43,endpoint_centre_residue=23)
    # Quinary control: two independent three-run forms gain at 109, and its
    # two-run pair gains at 17. The phenomenon is not ternary-specific.
    w=(3,3,2,2,2,3)
    z=14743768
    for d in w:
        need(a.v2(z)==d,'quinary literal depth')
        z,r=divmod(5**d*z+2**d,2**(d+1))
        need(r==0,'quinary literal integer division')
    need(z==214550063188,'quinary endpoint')
    out['quinary']=[]
    for d,n in a.runs(w):
        P=109 if d==3 else 17
        D=5**(d*n)-2**((d+1)*n)
        need(vp(D,P)==1+vp(n,P),'quinary run-form valuation')
        out['quinary'].append(dict(d=d,n=n,prime=P,gain_bits=vp(D,P)*math.log2(P)))
    out['signed_control']='The depth-two 3x-1 cycle has zero source-centre form; no finite valuation or nonzero-sum theorem applies.'
    return out
