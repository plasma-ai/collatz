"""Exact path split and tail damping, including persistent zero pairs.

This proves no arithmetic exclusion. Synthetic profiles are marked as such;
native profiles are read from a fresh exact-cylinder generation.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import os
import random

HERE = Path(os.environ["P5_ZERO_FIBRE_OUTPUT"])


def need(ok,msg):
    if not ok:
        raise AssertionError(msg)


def psi(v):
    return sum(v)**2-sum(x*x for x in v)


def check_profile(zeros,offs,qs):
    e=Q(0)
    ez=Q(0)
    ec=Q(0)
    eo=Q(0)
    a0=psi(zeros)
    initial=psi([n+o for n,o in zip(zeros,offs[0])])
    eta=Q(1)
    for old,new,q in zip(offs,offs[1:],qs):
        oldfull=[n+o for n,o in zip(zeros,old)]
        newfull=[n+o for n,o in zip(zeros,new)]
        zterm=(1-Q(1,q))*a0
        crossold=2*sum(zeros[i]*old[j] for i in range(len(zeros)) for j in range(len(zeros)) if i!=j)
        crossnew=2*sum(zeros[i]*new[j] for i in range(len(zeros)) for j in range(len(zeros)) if i!=j)
        cterm=crossnew-Q(crossold,q)
        oterm=psi(new)-Q(psi(old),q)
        delta=psi(newfull)-Q(psi(oldfull),q)
        need(delta==zterm+cterm+oterm,"full split keeps every cross term")
        e=e/q+max(delta,0)
        ez=ez/q+zterm
        ec=ec/q+max(cterm,0)
        eo=eo/q+max(oterm,0)
        eta/=q
        need(e<=ez+ec+eo,"positive-part upper bound")
        need(e>=a0-eta*initial,"persistent zero lower bound")
    need(offs[-1]==[0]*len(zeros),"all nonzero differences resolved")
    resolved=e
    qq=1
    for q in (9,27,9,9):
        e=e/q+(1-Q(1,q))*a0
        qq*=q
        need(e==a0+(resolved-a0)/qq,"exact post-resolution damping")
    return dict(zeros=zeros,A0=a0,E_resolved=str(resolved),E_extended=str(e),extension=qq)


def main():
    rng=random.Random(4250)
    synthetic=[]
    for _ in range(40):
        zeros=[rng.randrange(4) for _ in range(5)]
        off=[rng.randrange(100) for _ in range(5)]
        rows=[off]
        qs=[rng.choice((9,27)) for _ in range(6)]
        for q in qs[:-1]:
            off=[rng.randrange(n+1) for n in off]
            rows.append(off)
        rows.append([0]*len(zeros))
        synthetic.append(check_profile(zeros,rows,qs))
    # Negative transient defects really can compensate the separated diagonal
    # on individual steps; they are not forbidden by a flat Fourier term.
    compensated=check_profile([1,1],[[26,26],[2,2],[0,0]],[9,9])
    need(compensated['E_resolved']=='0',"two true zeros with a zero short path error")
    native=json.loads((HERE/'crt_geometry_result.json').read_text())['bands']
    zeros=[row['zeros'] for row in native]
    # q=9 path; extend every band to a common resolved horizon.
    last=max(row['profiles'][-1][0] for row in native)
    end=(last+1)//2*2
    rows=[]
    for ell in range(0,end+1,2):
        rows.append([row['profiles'][min(ell,len(row['profiles'])-1)][2] for row in native])
    native_check=check_profile(zeros,rows,[9]*(len(rows)-1))
    out=dict(synthetic=synthetic,compensated=compensated,native=native_check,
             standing="Exact split and damping identity; the persistent zero count remains unbounded.")
    (HERE/'path_resolution_result.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(synthetic_profiles=len(synthetic),compensated=compensated,native=native_check)))


if __name__=='__main__':
    main()
