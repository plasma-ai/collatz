"""Complete residual finishers and the eventual fixed-tail normal form.

The written proof bounds the number of V steps possible on a nonzero
integer shadow under a fixed non-V budget. No floating-point log is used.
"""
from pathlib import Path
import importlib.util
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json

P=Path(__file__).with_name('zero_decoder.py')
spec=importlib.util.spec_from_file_location('z',P)
Z=importlib.util.module_from_spec(spec)
spec.loader.exec_module(Z)
C=Z.C
E=Z.E


def floor_log_three_halves(q):
    C.require(q>=1,'positive log bound')
    j=0
    p=Q(1)
    while p*Q(3,2)<=q:
        p*=Q(3,2)
        j+=1
    return j


def residual_bound(e):
    if e<2:
        return 0
    return e-2+floor_log_three_halves(Q(3)**(e-2))


@lru_cache(maxsize=None)
def finishers(e):
    """All reduced paying count pairs, with minimal residual s per pair."""
    if e<1:
        return ()
    result=[]
    for s in range(residual_bound(e)+1):
        d=e+s-1
        A=3**s
        for b in range(d,d+3):
            for a in range(max(0,(2*b-(2*e-s-1)+2)//3),b+1):
                H=Z.decode(2*3**a-A*2**(b-d),b,a)
                if H is None or (s and H.startswith('V')):
                    continue
                C.require(E.replay(Q(A,2**d),H)==2,'residual finishing word')
                beta=a-s
                epsilon=b-e-s
                C.require(beta>=0 and 2*epsilon-3*beta<0,'paying residual counts')
                result.append((s,H,beta,epsilon))
    return tuple(result)


def cutoff(g):
    ag,bg=C.counts(g)
    v=Q(0)
    for c in g:
        v=E.F[c](v)
    c=bg-ag
    ell=floor_log_three_halves(Q(6)**c*(abs(v)+1))
    return 2*c+1+ell


def predicted(g,t):
    ag,bg=C.counts(g)
    v=Q(0)
    for c in g:
        v=E.F[c](v)
    result={}
    for e in range(2,min(t,bg-ag-1)+1):
        H0=Z.decode(-v.numerator,bg,ag+e)
        if H0 is None:
            continue
        for s,J,beta,epsilon in finishers(e):
            if t<e+s:
                continue
            G=H0+'V'*(t-e-s)+J
            C.require(E.replay(E.state('o'*t+g),G)==2,'compiled full head')
            result[(beta,epsilon)]=G
    return result


def exact(g,t):
    f='o'*t+g
    aF,bF=C.counts(f)
    v=E.state(f)
    d=v.denominator.bit_length()-1
    result={}
    for bH in range(d,d+3):
        for aH in range(max(0,(2*bH-(2*bF-3*aF-1)+2)//3),bH+1):
            H=Z.decode(2*3**aH-v.numerator*2**(bH-d),bH,aH)
            if H is not None:
                result[(aH-aF,bH-bF)]=H
    return result


def main():
    cases=0
    nonempty=0
    largest=0
    for length in range(1,7):
        for first in 'up':
            for rest in product('oup',repeat=length-1):
                g=first+''.join(rest)
                bound=cutoff(g)
                largest=max(largest,bound)
                for t in (bound+1,bound+7):
                    old=exact(g,t)
                    new=predicted(g,t)
                    C.require(set(old)==set(new),('normal form mismatch',g,t,old,new))
                    cases+=1
                    nonempty+=bool(new)
    table=[]
    for e in range(1,65):
        fs=finishers(e)
        table.append(dict(e=e,complete_s_bound=residual_bound(e),
                          reduced_finishers=[dict(s=s,J=J,beta=beta,epsilon=epsilon)
                                             for s,J,beta,epsilon in fs]))
    out=dict(eventual_fixed_tail_comparisons=cases,nonempty_comparisons=nonempty,
             largest_tested_cutoff=largest,complete_finisher_table=table)
    (Path(__file__).resolve().parents[1] / 'output' / 'normal_form.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='complete_finisher_table'}))
    print(json.dumps(dict(finisher_holes_through_64=[r['e']for r in table if not r['reduced_finishers']])))


if __name__=='__main__':
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    main()
