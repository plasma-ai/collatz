"""Exact finite evidence for L2711--L2714 and zero-block compensation.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/main.py

Uses integers and Fraction, retained inputs and the enclosing source model.
Checks 2538 retained source rows, the native conductor controls, 107 targets,
the declared small graphs and explicit ordinary local paths. Usually seconds.
No private inputs, cached success, network or Lean. No universal target
supplier or closed ordinary counterexample is asserted. --quick is full scope.
"""
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sys

from tools import evidence_parser
from checks import CHECKER, EV, check_conductors, need, profile, rho, vp
from util.model import legal_heights, numerator, replay
from zero_checks import blocks, literal_pair, zero_transfer
from graph_checks import build

HERE=Path(__file__).resolve().parent


def bridge(path, S0=None, S1=None):
    H,u=path[0][0];B=2**H;C=B-1;s=-path[-1][1][1]
    need(path[-1][1][0]==-H and 0<3*u<C and 0<3*s<C,'opposite crossing seeds')
    n=next(i for i,row in enumerate(path) if row[0][0]==0)
    need(all(row[0][0]==H for row in path[:n]),'fixed nonzero height before zero')
    need(all(row[0][0]==0 for row in path[n:]),'single terminal zero block')
    a=tuple(row[2] for row in path[:n]);w=tuple(row[2] for row in path[n:])
    A=sum(a);c=sum(w);r=len(w);v=-path[n][0][1]
    need(n>=3 and a[-1]>H and v%2==0 and c==vp(v,2),'exact bridge entry')
    need(2**c*s==3**r*v and r<=c and s%3**r==0,'bridge zero arithmetic')
    mu=F(3**(n+r),2**(A+c))
    need(C*rho(a)==3**n*u+2**A*v,'normal difference equation')
    need(rho(a)>=3**n-2**n and mu<F(9,10),'quantitative gain bound')
    offset=(mu*u+F(s,B))/C+F(rho(w),B*2**c)
    need(B>=16 and F(rho(w),B*2**c)<F(1,6),'zero sum forcing bound')
    need(offset<mu/3+F(3,16) and 5*mu+offset<5,'decrease for Y at least five')
    if S0 is not None:
        Y=F(S0-u,2*B);Y1=F(S1-s,2*B)
        need(Y.denominator==Y1.denominator==1 and Y>=5,'ordinary physical endpoints')
        need(Y1==mu*Y+offset and Y1<Y,'full reset retained in physical decrease')


def check_local(data):
    pairs={}
    for name in ('crossing','expanding'):
        row=data[name]
        p=literal_pair(tuple(row['first']),tuple(row['second']),row['Y'],row['H'],row['u'])
        n=row['return_index'];U=p['U']
        need([i for i in range(len(U)-1) if U[i]*U[i+1]<0]==[0,n],
             'both consecutive crossing edges are actually realized')
        pairs[name]=p
    p=pairs['crossing'];n=data['crossing']['return_index']
    need((p['U'][0],p['U'][n])==(7,-9),'amplitude increases on ordinary local paths')
    need(p['S'][n]-p['S'][0]==-13484992448818686,'counterexample has unclosed sum seam')
    path=[((p['h'][i],p['U'][i]),(p['h'][i+1],p['U'][i+1]),
           p['alpha'][i],p['first'][i],p['second'][i]) for i in range(n)]
    bridge(path,p['S'][0],p['S'][n])
    extra=data['extra_bridge']
    for (h,u),(hn,un),a,e,f in extra:
        need(2**a*un==3*u+2**max(-h,0)-2**max(h,0),'extra bridge difference edge')
        need(e==a+max(-hn,0)-max(-h,0) and f==a+max(hn,0)-max(h,0) and min(e,f)>=1,
             'extra bridge physical exponents')
    bridge(extra)
    P=[2**max(-h,0)*x for h,x in zip(p['h'],p['paths'][0],strict=True)]
    R=[P[20]+8];etas=[];qs=[];ks=[]
    for i in range(20,24):
        z=R[-1];q=vp(z,2);k=z-P[i]
        need(0<z<p['S'][i] and q<=abs(p['h'][i]),'ordinary local target strip')
        ks.append(k);etas.append(k%abs(p['U'][i]));qs.append(q)
        if i<23:
            top=3*z+2**q
            need(top%2**p['alpha'][i]==0,'literal local target edge')
            R.append(top//2**p['alpha'][i])
    need(ks==[8,12,18,-18] and etas==[0,0,0,7] and qs==[0,0,1,1],
         'zero remainder is created into a nonzero remainder at the next edge')
    p=pairs['expanding'];n=data['expanding']['return_index'];Y=data['expanding']['Y']
    need(p['paths'][0][n]==182818559==F(3**12*Y+607537,2**17) and p['paths'][0][n]>4*Y,
         'changing-height ordinary light value increases')
    need(p['S'][n]-p['S'][0]==2203665408 and min(p['h'][1:n])<0,'sum reset and earlier negative height')
    for i,end in ((5,6),(7,8)):
        w=p['alpha'][i:end]
        need(2**sum(w)*p['S'][end]==3**len(w)*p['S'][i]+2*rho(w),'expanding return zero reset')
    for seed,expected in ((3,(4,4)),(67,(36,34))):
        p=literal_pair((1,1),(1,4),seed,0,12)
        P=p['paths'][0][0];Q=p['paths'][1][0];Pe=p['paths'][0][-1]
        zs=list(range(-(P//4),Q//4+1));forbidden=(-Pe*pow(9,-1,16))%16
        predicted={P+4*z for z in zs if z%16!=forbidden};actual=set()
        for x in range(1,p['S'][0]):
            R=x
            for j in range(2):
                if R%2==0:
                    break
                R=(3*R+1)//2
            else:
                if 0<R<p['S'][2] and vp(R,2)<=3:
                    actual.add(x)
        need(actual==predicted and (len(zs),len(actual))==expected,'entire local transfer including terminal holes')
        if seed==3:
            target=(7,11,17);eta=[]
            for i,R in enumerate(target):
                eta.append((R-p['paths'][0][i])%abs(p['U'][i]))
                if i<2:
                    need(2*target[i+1]==3*R+1,'nontrivial odd-part target edge')
            need(p['U']==[12,18,27] and eta==[4,6,9],'nonzero block remainder survives')
    p=literal_pair((1,2,1,1),(2,1,1,1),41,3,19)
    need(p['h']==[3,4,3,3,3] and p['paths'][0][-1]==881 and p['paths'][1][-1]==107,'L1078 literal paths have no zero')
    values=sorted(rho(tuple(2 if i==j else 1 for i in range(4))) for j in range(4))
    need(values==[65,73,85,103] and 32*193-81*75==101 and 101 not in values,'L1078 discrete obstruction unchanged')
    need(F(1,5)/((1-F(2,5)**3)/3-F(1,5))==F(25,14),'gain estimate does not contract multiplier five')


def check_targets():
    native={r['name']:r for r in json.loads((EV/'assets/modular_transport.json').read_text())['sources']}
    total=count=0
    for name,expected in (('forcing47',7),('forcing2617',16),('corridor233',12),('projection233',26),('closure2617',46)):
        row=native[name];f=row['f'];p=profile(row['word']);t=p['t'];found=0
        bs=list(blocks(p))
        for q in legal_heights(p['alpha'],p['H'][:t]):
            N=numerator(p['c'],q)
            if f*N%p['D']:
                continue
            R=replay(p,f*N//p['D'],f)
            need(R is not None and R[-1]==R[0] and tuple(vp(z,2) for z in R[:-1])==q,'literal full target seam and heights')
            for b in bs:
                zero_transfer(p,R,f,*b);count+=1
            found+=1
        need(found==expected,'complete retained target count');total+=found
    need((total,count)==(107,49),'all accepted targets and zero-block instances')


def main():
    evidence_parser(__doc__).parse_args()
    data=json.loads((HERE/'assets/controls.json').read_text())
    result=check_conductors()
    need(result['sample_counts']=={'sources':2538,'height_gcd_1':2538},'declared retained height-divisor sample')
    need(tuple(result['proximity_no_return']['word'])==tuple(data['no_return_word']),'no-return exact input agrees')
    for row in data['mixed_height_words']:
        w=tuple(row['word']);p=profile(w);g=row['gcd'];K=2**g-1
        need(all(w!=w[j:]+w[:j] for j in range(1,len(w))),'mixed-height word primitive')
        need(reduce(gcd,p['H'])==g and max(p['H'])==row['max_height'],'exact mixed-height alphabet')
        need(all(u.denominator==1 and int(u)%(K//gcd(K,p['M']))==0 for u in p['U']),'whole U and phase divisor coexist')
        need(min(p['x'])<1 and p['S'][0].denominator>1,'mixed-height witness lacks size and ordinary S')
    for H,vertices in {3:4,4:3,5:37,6:18,7:167,8:135,9:431,10:518}.items():
        row=build(H)
        need(row['cutoff_count']==0 and row['expanded']==row['vertices']==vertices,'entire declared finite reachable graph')
        need(not row['witnesses'],'no antipodal path for the declared small alphabet')
    check_local(data);check_targets()
    return CHECKER.finish()


if __name__=='__main__':
    sys.exit(main())
