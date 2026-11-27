"""Couple complete binary contact to ternary/quinary coefficient content."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
from math import gcd
import os,json
import positive_hankel as h
from parameter_ideal import specialize
from parameter_source_roots import lift_root,gauss_basis


def crt_pair(a,m,b,n):
    h.require(gcd(m,n)==1,'coprime local moduli')
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n),m*n


def directions(conditions):
    s0=t0=0;mod=1
    for s,t,m in conditions:
        s0,newmod=crt_pair(s0,mod,s,m);t0,_=crt_pair(t0,mod,t,m);mod=newmod
    g=gcd(s0,mod);mm=mod//g
    r=t0*pow(s0//g,-1,mm)%mm if mm>1 else 0
    v,w=gauss_basis((g,r),(0,mm));pairs=set()
    # Enumerate a small reduced-basis strip, including its intersections with
    # both positive coordinate axes. This is a construction, not a proof of
    # global optimality among all positive lattice points.
    for vv,ww in ((v,w),(w,v)):
        for j in range(-12,13):
            centers={0}
            for k in (0,1):
                if vv[k]:centers.add((-j*ww[k])//vv[k])
            if vv[0]!=vv[1]:centers.add((j*(ww[1]-ww[0]))//(vv[0]-vv[1]))
            for center in centers:
                for delta in range(-8,9):
                    i=center+delta;s=i*vv[0]+j*ww[0];t=i*vv[1]+j*ww[1]
                    if s>0 and t>0 and gcd(s,t)==1:pairs.add((s,t))
    s=s0 or mod;t=t0 or mod;gg=gcd(s,t);pairs.add((s//gg,t//gg))
    for s,t in pairs:
        for a,b,m in conditions:
            h.require((b*s-a*t)%m==0,'full binary/ternary/quinary projective contact')
            h.require(gcd(gcd(s,t),m)==1,'primitive direction in each local chart')
    return sorted(pairs,key=lambda st:max(st))[:5]


def main():

    base=json.loads((OUTPUT/'parameter_ideal.json').read_text())['records']
    rootdata=json.loads((OUTPUT/'parameter_source_roots.json').read_text())['records']
    content=json.loads((OUTPUT/'parameter_content_tree.json').read_text())['records']
    rows=[]
    for record,rd in zip(base,rootdata):
        n=record['N'];ct=next(r for r in content if r['N']==n and r['prime']==3)
        native=3*n*n
        choices=[]
        for label,level in (('native_ternary',native),('maximal_ternary',ct['max_content'])):
            leaf=min((x for x in ct['leaves'] if x['content']>=level),key=lambda x:(int(x['modulus']),int(x['residue'])))
            z=int(leaf['residue']);m=int(leaf['modulus'])
            condition=(1,z,m) if leaf['chart']==0 else (3*z,1,3*m)
            choices.append((label,leaf,condition))
        for index,root in enumerate(rd['roots']):
            for bits in (32,128,512):
                u=lift_root(root,bits);step=int(root['step']);z=int(root['offset'])+step*u;m=step*(1<<bits)
                binary=(1,z,m) if root['chart']==0 else (2*z,1,2*m)
                for label,leaf,ternary in choices:
                    tests=[specialize(record,s,t) for s,t in directions([binary,ternary,(1,4,5)])]
                    for test in tests:
                        h.require(test['content_v3']==leaf['content'],'purchased full ternary content')
                        h.require(int(test['content_other'])==5**n,'purchased full quinary content')
                    best=max(tests,key=lambda x:x['gain'])
                    best.update(N=n,root_index=index,local_contact_bits=bits,choice=label,directions_tested=len(tests),
                                ternary_leaf=leaf,binary_condition=list(map(str,binary)))
                    rows.append(best)
            local=[r for r in rows if r['N']==n and r['root_index']==index]
            best=max(local,key=lambda x:x['gain'])
            print(json.dumps({k:v for k,v in best.items() if k not in ('polynomial','S','T','ternary_leaf','binary_condition')}),flush=True)
        (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',h.CHECKS,'joint contact and full-content positive lift checks',flush=True)

if __name__=='__main__':main()
