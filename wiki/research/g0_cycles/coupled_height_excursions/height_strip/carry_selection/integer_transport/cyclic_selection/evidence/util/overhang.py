"""Exact widened-strip tests on the nine named source controls.

At width b, use Z=2**b R so every height is nonnegative. Relative to
2**b*f*P and the original unit U, the coefficient seam is
A_t=-A_0-2**b*f. A source zero no longer fixes the target power.
"""
import json
from itertools import product
from math import gcd
from pathlib import Path
import sys
from cycle_cells import cell, need

from paths import OUT, ROOT, EV, ASSETS, half_sources
sys.path.insert(0,str(EV))
from util.model import profile, rho


def best_lift(p,targets):
    t=p['t'];H=p['H'];best=None
    for target in targets:
        w=target['word']
        for rot in range(t):
            v=w[rot:]+w[:rot]; delta=[0]
            for e,alpha in zip(v,p['alpha'],strict=True):
                delta.append(delta[-1]+e-alpha)
            need(delta[-1]==0,'periodic target height')
            L=max(-d for d in delta[:-1])
            V=min(H[i]-delta[i] for i in range(t))
            b=max(0,(L-V+1)//2)
            c=L-b
            q=[c+d for d in delta]
            need(all(-b<=q[i]<=H[i]+b for i in range(t)),'widened envelope')
            if best is None or b<best['width']:
                best=dict(width=b,q=q,target_word=v,rotation=rot,minimum=target['minimum'])
    return best


def check_lift(p,f,lift):
    b=lift['width'];scale=2**b;t=p['t'];q=[v+b for v in lift['q']]
    P=[scale*f*(s+u)/2 for s,u in zip(p['S'],p['U'])]
    need(all(v.denominator==1 for v in P),'scaled actual source reference')
    P=list(map(int,P));U=p['U'];need(all(v.denominator==1 and v for v in U),'full U')
    U=list(map(int,U))
    R=f*rho(lift['target_word'])//p['D']*2**q[0]
    need(f*rho(lift['target_word'])%p['D']==0,'whole D target acceptance')
    Z=[R];eta=[];A=[];new_zero=[];scaled_eta=[];scaled_A=[]
    for i in range(t+1):
        k=Z[i]-P[i];ee=k%abs(U[i]);aa=(k-ee)//U[i]
        eta.append(ee);A.append(aa)
        ese=k%abs(scale*U[i]);ase=(k-ese)//(scale*U[i])
        scaled_eta.append(ese);scaled_A.append(ase)
        need(Z[i]>0 and (Z[i]&-Z[i])==2**q[i],'exact positive target valuation')
        need(Z[i]<scale**2*f*p['S'][i],'correct enlarged positive envelope')
        if i==t: break
        value=3*Z[i]+f*2**q[i]
        need(value%2**p['alpha'][i]==0,'literal scaled target division')
        Z.append(value//2**p['alpha'][i])
        defect=f*(2**q[i]-scale*2**p['ell'][i])
        need(2**p['alpha'][i]*(Z[i+1]-P[i+1])-3*k==defect,'full carry edge')
        if p['H'][i]==0:
            new_zero.append(dict(phase=i,height=q[i],reference_height=b,forcing_defect=defect))
    need(Z[-1]==Z[0] and eta[-1]==eta[0] and A[-1]==-A[0]-scale*f,'scaled twisted seam')
    need(scaled_eta[-1]==scaled_eta[0] and scaled_A[-1]==-scaled_A[0]-f,'rescaling U restores the odd coefficient seam')
    return dict(Z=Z,q_scaled=q,A=A,eta=eta,zero_edges=new_zero,
                doubled_U_A=scaled_A,doubled_U_eta=scaled_eta)


def complete_local_block():
    # The ordinary local zero-block fixture, in its unscaled source coordinates.
    # P=(15,23,35), Q=(3,5,8), alpha=(1,1), H=(0,0,3).
    # At width one use Z=2R, so q' lies in (0..2,0..2,0..5).
    alpha=(1,1); H=(0,0,3); S=(18,28,43); f=1; c=2;r=2
    bound=4*S[0]
    predicted={};branches=[]
    for q in product(range(3),range(3),range(6)):
        v=tuple(alpha[i]+q[i+1]-q[i] for i in range(r))
        if min(v)<1:continue
        E=sum(v);modulus=2**(c+q[-1]+1)
        residue=2**q[0]*((2**E-f*rho(v))*pow(3**r,-1,2**(E+1))%2**(E+1))
        starts=[]
        for z in range(residue or modulus,bound,modulus):
            y=z;actual=[z]
            for i,a in enumerate(alpha):
                need((y&-y)==2**q[i],'all predicted interior valuations')
                top=3*y+f*2**q[i]
                need(top%2**a==0,'all predicted interior divisions')
                y=top//2**a;actual.append(y)
                need(0<y<4*S[i+1],'envelope propagated')
            need((y&-y)==2**q[-1],'predicted terminal valuation')
            need(z not in predicted,'distinct powers define disjoint cylinders')
            predicted[z]=y;starts.append(z)
            # Explicitly verify the repaired inhomogeneous carry, including its inverse residue.
            Pref=(30,46,70);k0=z-Pref[0];ke=y-Pref[-1]
            B=sum(3**(r-1-j)*2**sum(alpha[:j])*(2**q[j]-2) for j in range(r))
            need(2**c*ke==3**r*k0+f*B,'inhomogeneous zero-block transport')
            need((k0+f*B*pow(3,-r,2**c))%2**c==0,'shifted entrance congruence')
        if starts:branches.append(dict(q=q,v=v,modulus=modulus,residue=residue,starts=starts))
    observed={}
    for z in range(1,bound):
        y=z
        for i,a in enumerate(alpha):
            q=(y&-y).bit_length()-1
            if q>H[i]+2:break
            top=3*y+2**q
            if top%2**a:break
            y=top//2**a
        else:
            if (y&-y).bit_length()-1<=H[-1]+2:observed[z]=y
    need(predicted==observed,'complete cylinder union equals independent literal map')
    return dict(bound=bound,accepted_entrances=len(predicted),occupied_branches=len(branches),
                branches=branches,complete_return_pairs=sorted(predicted.items()))


def main():
    records=[]
    inputs=json.loads((ASSETS/'overhang_sources.json').read_text())
    for row in inputs:
        f=row['f'];word=row['source_word'];p=profile(word);t=p['t'];a=p['a']
        need(p['x'][0].denominator==f,'source has the stated reduced forcing')
        need(all((f*x).denominator==1 for x in p['x']),'every actual source phase is ordinary')
        need(min(f*x for x in p['x'])==row['source_minimum']>f,'source size and exact minimum')
        need(gcd(row['source_minimum'],f)==1 and len(set(p['x']))==2*t,'primitive coprime source')
        need(len(set(p['H']))>1 and all(u.denominator==1 for u in p['U']),'nonconstant height and full U')
        target_cell=cell(t,a,f)
        targets=[r for r in target_cell['cycles'] if gcd(r['minimum'],f)==1]
        lift=best_lift(p,targets)
        need(lift is not None and lift['width']==1,'least width among all coprime half targets is one')
        data=check_lift(p,f,lift)
        records.append(dict(f=f,source_word=word,source_minimum=row['source_minimum'],t=t,a=a,
                            target_bound=target_cell['strict_bound'],half_cycle_count=len(targets),lift=lift,carry=data))
    need(len(records)==9,'all nine specified source words')
    local=complete_local_block()
    need((local['accepted_entrances'],local['occupied_branches'])==(49,23),'complete local widened branch coverage')
    (OUT/'overhang.json').write_text(json.dumps(dict(sources=records,local_block=local),indent=2)+'\n')


if __name__=='__main__':main()
