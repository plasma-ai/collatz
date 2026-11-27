"""First tests of phase-dependent dyadic quotients preserving odd unit rows.

The exponents may change by b_i=a_i+T_(i+1)-T_i. The scalar quotient is
floor, ceiling or the least odd ceiling. Beta is determined by actual local
2-adic contexts, not by rounding the rational real shadow. No all-source
existence claim is assumed.
"""
from checks import require
import circuit_paths
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from packing import ASSET,context_residues
from audit import source
from residue_circuits import shortcut

HERE=circuit_paths.OUTPUT


def scale(T):return F(1<<T) if T>=0 else F(1,1<<(-T))


def beta(bits,phase,T,kind,mu,c):
    if T==0:return F(0)
    if T<0:return -scale(T) if kind=='oddceil' else None
    r,_,_=context_residues(bits,phase,T+1,0,mu,c)
    a=1<<T
    if kind=='floor':return F(r-a) if r>=a else None
    if kind=='ceil':return F(r-a) if r<a else None
    return F(r-a if r<a else r-3*a)


def test(name,w,mu=3,c=1,minimum_T=-3,maximum_T=8):
    D,ns=source(w,mu,c)
    if ns[0]>0:
        cut=min(range(len(w)),key=ns.__getitem__)
        w=w[cut:]+w[:cut];D,ns=source(w,mu,c)
    bits=shortcut(w);phases=[0]
    for a in w:phases.append(phases[-1]+a)
    out={'name':name,'mu':mu,'forcing':c,'A':sum(w),'K':len(w),'range':[minimum_T,maximum_T],'kinds':[]}
    states=range(minimum_T,maximum_T+1)
    for kind in ['floor','ceil','oddceil']:
        active={T:T for T in states if T!=0 and beta(bits,0,T,kind,mu,c) is not None}
        failures=[];tested_rows=0
        for i,a in enumerate(w):
            if not active:break
            tested_rows=i+1
            lookup={}
            for Tp in states:
                b=beta(bits,phases[i+1],Tp,kind,mu,c)
                if b is not None:
                    require(b not in lookup, 'quotient.py: b not in lookup')
                    lookup[b]=Tp
            update={}
            for initial,T in active.items():
                b0=beta(bits,phases[i],T,kind,mu,c)
                expected=(mu*b0+c*(1-scale(T)))/(1<<a)
                Tp=lookup.get(expected)
                if Tp is None or a+Tp-T<1:
                    failures.append([initial,i,T,None if Tp is None else Tp])
                else:update[initial]=Tp
            active=update
        closed=[T for T,end in active.items() if T==end]
        witnesses=[]
        for T0 in closed:
            T=T0;ws=[];ys=[];scales=[]
            for i,a in enumerate(w):
                b0=beta(bits,phases[i],T,kind,mu,c)
                y=(F(ns[i],D)-b0)/scale(T);ys.append(y);scales.append(T)
                expected=(mu*b0+c*(1-scale(T)))/(1<<a)
                Ts=[Tp for Tp in states if beta(bits,phases[i+1],Tp,kind,mu,c)==expected and a+Tp-T>=1]
                require(len(Ts) == 1, 'quotient.py: len(Ts) == 1')
                Tp=Ts[0];ws.append(a+Tp-T);T=Tp
            require(T == T0 and sum(ws) == sum(w), 'quotient.py: T == T0 and sum(ws) == sum(w)')
            require(all((y.numerator % 2 == 1 and y.denominator % 2 == 1 for y in ys)), 'quotient.py: all((y.numerator % 2 == 1 and y.denominator % 2 == 1 for y in ys))')
            for i,a in enumerate(ws):require((mu * ys[i] + c) / (1 << a) == ys[(i + 1) % len(ws)], 'quotient.py: (mu * ys[i] + c) / (1 << a) == ys[(i + 1) % len(ws)]')
            witnesses.append({'initial_T':T0,'scales':scales,'word':ws,'target_minimum':str(min(ys)),
                              'target_all_positive':all(y>0 for y in ys),'target_all_integral':all(y.denominator==1 for y in ys),
                              'strict_minimum_decrease':min(ys)<min(F(n,D) for n in ns),
                              'target_all_one':all(y==1 for y in ys)})
        out['kinds'].append({'kind':kind,'nonidentity_closed':closed,'failures':failures,
                             'last_tested_row':tested_rows-1 if tested_rows else None,'witnesses':witnesses})
    if mu==3 and c==1 and all(n>0 for n in ns):
        A,K=sum(w),len(w)
        out['all_target_below_two_permitted_by_totals']=(1<<(A+K))>7**K
        out['all_target_below_four_permitted_by_totals']=(1<<(A+2*K))>13**K
    print(name,[(r['kind'],r['nonidentity_closed']) for r in out['kinds']],flush=True)
    return out


def main():
    data=json.loads(ASSET.read_text());out=[]
    for name,w,mu,c in data['sources']:
        out.append(test(name,w,mu,c))
    for r in data['long']:out.append(test('long trial '+str(r['trial']),r['word']))
    out.append(test('trivial positive unit',[2]))
    out.append(test('native 5x+1 at 1,3',[1,4],5,1))
    stress=[r for r in out if r['name'] in ['original 306','modified 306','third 306','long trial 1','long trial 3']]
    require(len(stress) == 5, 'quotient.py: len(stress) == 5')
    for r in stress:
        require(all((not k['nonidentity_closed'] for k in r['kinds'])), "quotient.py: all((not k['nonidentity_closed'] for k in r['kinds']))")
        require(not r['all_target_below_two_permitted_by_totals'], "quotient.py: not r['all_target_below_two_permitted_by_totals']")
        require(not r['all_target_below_four_permitted_by_totals'], "quotient.py: not r['all_target_below_four_permitted_by_totals']")
    native=next(r for r in out if r['name']=='5x+1 at 13')['kinds'][2]['witnesses']
    require(len(native) == 1 and native[0]['scales'] == [-1, 1, 1], "quotient.py: len(native) == 1 and native[0]['scales'] == [-1, 1, 1]")
    require(native[0]['target_minimum'] == '17' and native[0]['target_all_integral'], "quotient.py: native[0]['target_minimum'] == '17' and native[0]['target_all_integral']")
    require(not native[0]['strict_minimum_decrease'], "quotient.py: not native[0]['strict_minimum_decrease']")
    (HERE/'quotient.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':main()
