"""Complete envelope, ordinary box counterexample and exact finite bounds."""
from fractions import Fraction as F
import json
from math import gcd
from pathlib import Path
import random
import re
import shutil
import subprocess
import tempfile

from .arithmetic import compositions, primitive_period, require as need, rho, valuation
from .joint_sources import profile
from .finite_correction import finite_columns

EVIDENCE_ROOT = Path(__file__).resolve().parents[1]

def inputs():
    return json.loads((EVIDENCE_ROOT/'assets/complete_bounds.json').read_text())

def rotations(v):
    v=tuple(v)
    return [v[i:]+v[:i] for i in range(len(v))]

def lift(v,alpha):
    q=[0]
    for i in range(len(v)-1):
        q.append(q[-1]+v[i]-alpha[i])
    q=[z-min(q) for z in q]
    need(all(alpha[i]+q[(i+1)%len(v)]-q[i]==v[i] for i in range(len(v))), 'canonical target edges')
    return q,[rho(z)<<qi for z,qi in zip(rotations(v),q)]

def check_box_counterexample():
    data=inputs()
    w,d=data['word'],data['d']
    p=profile(w,d)
    t,a,D,M=p['t'],p['a'],p['D'],p['M']
    need((t,a,D,M)==(9,17,111389,150755), 'exact counterexample cell')
    need(primitive_period(w)==18 and len(set(p['H'][:t]))>1, 'primitive changing-height source')
    need(D*M//gcd(D*M,rho(w))==d and gcd(d,D)==29, 'least ordinary forcing and target modulus')
    need(p['x']==data['source_values'] and len(set(p['x']))==18, 'all ordinary source values')
    for i,x in enumerate(p['x']):
        need(x.denominator==1 and x>0 and int(x)%2, 'positive ordinary source')
        need(3*x+d==(1<<w[i])*p['x'][(i+1)%(2*t)], 'literal source edge')
    alpha,H,S=p['alpha'][:t],p['H'][:t],p['S'][:t]
    need(alpha==data['alpha'] and H==data['H'] and S==data['S'], 'retained coupled witness')
    P,Q,U=([int(z) for z in p[key]] for key in ('P','Q','U'))
    for i in range(t):
        finite_columns(P[i],P[i+1]<<alpha[i],p['ell'][i],d)
        finite_columns(Q[i],Q[i+1]<<alpha[i],p['r'][i],d)
    rows=[]
    count=0
    for v in compositions(t,a):
        count+=1
        if d*rho(v)%D:
            continue
        q,nums=lift(v,alpha)
        need(all(d*n%D==0 for n in nums), 'every full target D divisibility')
        R=[d*n//D for n in nums]
        y=[z>>qi for z,qi in zip(R,q)]
        need(primitive_period(v)==t and sum(v)==a, 'strict original primitive ranks')
        need(all(z>0 and z%2 for z in y) and not set(y)&set(p['x']), 'positive unanchored target')
        E=[R[i%t]-P[i] for i in range(t+1)]
        need(E[-1]==E[0]+U[0], 'twisted correction seam')
        for i in range(t):
            need(3*y[i]+d==(1<<v[i])*y[(i+1)%t] and valuation(3*y[i]+d)==v[i], 'literal target and exact valuation')
            finite_columns(R[i],R[(i+1)%t]<<alpha[i],q[i],d)
            need((E[i+1]<<alpha[i])==3*E[i]+d*((1<<q[i])-(1<<p['ell'][i])), 'signed correction edge')
        N=sum(c*(1<<qi) for c,qi in zip(p['c'],q))
        k=Q[0]-R[0]
        I=D*Q[0]-d*N
        need(d*N==D*R[0] and I==D*k and k!=0, 'full charge and nonzero quotient')
        need(D*E[0]==d*sum(p['c'][i]*((1<<q[i])-(1<<p['ell'][i])) for i in range(t))-(1<<a)*U[0], 'full source U charge')
        ratio=max(F(x,s) for x,s in zip(R,S))
        need(ratio>1, 'every ordinary target leaves source box')
        rows.append(dict(v=list(v),q=q,R=R,k=k,I=I,ratio=ratio))
    need(count==data['word_count']==12870 and len(rows)==9, 'complete target word census')
    need([str(z['ratio']) for z in rows]==data['ratios'], 'all exact failed ratios')
    best=min(rows,key=lambda z:z['ratio'])
    need(best['ratio']==F(122,105) and all(best[k]==v for k,v in data['best'].items()), 'exact optimum and signed witness')
    # The failed stronger assertion concerns one specified target orbit.
    p=profile((1,1,1,2,2,1,2,2,2,4),203095)
    ratios=[]
    for v in rotations((1,1,1,1,5)):
        _,nums=lift(v,p['alpha'][:5])
        ratios.append(max(F(203095*n,p['D']*s) for n,s in zip(nums,p['S'])))
    need(min(ratios)==F(811,803), 'specified target-orbit alignment fails')

def check_envelopes(joint,fixtures):
    data=inputs()
    cases=[(z['word'],z['forcing']) for z in joint['controls']+joint['mirror_controls']]
    cases += [(fixtures['interior']['word'],5063),(joint['switch_word'],2617),(data['word'],data['d'])]
    expected={59:(6,0,0),2741:(12870,0,0),149:(125970,0,0),49:(43758,0,0),151:(70,0,0),5063:(462,14,7),2617:(3003,504,337),4371895:(12870,9,0)}
    for w,d in cases:
        p=profile(w,d)
        t,a,D=p['t'],p['a'],p['D']
        alpha=p['alpha'][:t]
        beta=[z-1 for z in alpha]
        B=a-t
        extremes=[]
        for j in range(t):
            v=[1+B if i==j else 1 for i in range(t)]
            q,nums=lift(v,alpha)
            qq=[sum(beta[(i+k)%t] for k in range((j-i)%t)) for i in range(t)]
            need(q==qq and q[j]==0, 'extreme word is the anchor maximum')
            extremes.append((q,nums))
        caps=[max(z[1][i] for z in extremes) for i in range(t)]
        need(all(F(d*c,D)<(1<<(B-1))*s for c,s in zip(caps,p['S'])), 'strict complete enlarged source box')
        if t<=13:
            words=compositions(t,a)
        else:
            gen=random.Random(d)
            def samples():
                for _ in range(500):
                    cc=[0]+sorted(gen.sample(range(1,a),t-1))+[a]
                    yield [cc[i+1]-cc[i] for i in range(t)]
            words=samples()
        count=integral=boxed=0
        maxima=[0]*t
        for v in words:
            q,nums=lift(v,alpha)
            j=q.index(0)
            need(all(x<=y for x,y in zip(q,extremes[j][0])), 'anchor height domination')
            need(all(x<=y for x,y in zip(nums,extremes[j][1])), 'anchor row domination')
            maxima=[max(x,y) for x,y in zip(maxima,nums)]
            count+=1
            if d*rho(v)%D==0:
                integral+=1
                boxed+=all(F(d*n,D)<s for n,s in zip(nums,p['S']))
                need(all(d*n%D==0 and d*n//D<=d*c//D for n,c in zip(nums,caps)), 'inclusive ordinary envelope bounds')
        if t<=13:
            need((count,integral,boxed)==expected[d], 'complete envelope target census')
            need(maxima==caps, 'exact per-phase maxima over all rational target words')
        else:
            need(count==500, 'declared larger-control sample')

def check_minimum_floor():
    bounds=[]
    for t in range(3,402,2):
        a=(3**t).bit_length()
        if a>=2*t:
            continue
        def clears(b):
            return (3*b+1)**t <= (1<<a)*b**t
        lo,hi=0,1
        while not clears(hi):
            hi*=2
        while hi-lo>1:
            mid=(lo+hi)//2
            if clears(mid): hi=mid
            else: lo=mid
        need(clears(hi) and (hi==1 or not clears(hi-1)), 'exact bound ceiling')
        bounds.append((hi,t,a))
    need(len(bounds)==200 and max(bounds)==(27114,253,401), 'complete odd half-period range')
    steps=[]
    for x in range(3,27114,2):
        y=x
        for n in range(1,10001):
            z=3*y+1
            y=z//(z&-z)
            if y<x:
                steps.append(n)
                break
        else:
            raise RuntimeError(f'unfinished descent at {x}')
    need(len(steps)==13556 and max(steps)==66, 'all possible ordinary minima descend')

def max_rho(t,E):
    return 3**(t-1)+(1<<(E-t+1))*(3**(t-1)-(1<<(t-1)))

def check_seam_bounds():
    for t in range(1,7):
        for E in range(t,t+5):
            need(max(rho(v) for v in compositions(t,E))==max_rho(t,E), 'exact numerator maximum calibration')
    ceilings=[]
    for H in range(1,11):
        z=F(max_rho(17,27+H)+(1<<H)*max_rho(17,27-H),(1<<27)-3**17)
        ceilings.append(-(-z.numerator//z.denominator))
    need(ceilings==inputs()['seam_ceilings'] and max(ceilings)==17778252, 'complete-cell cutoff from exact fractions')
    ends=[]
    for x in (459,243):
        E=0
        for _ in range(17):
            z=3*x+1
            e=valuation(z)
            E+=e
            x=z>>e
            need(x>1, 'extremal seam path avoids one')
        ends.append((x,E))
    need(ends==[(233,28),(479,26)], 'exact extremal seam witness')
    need(459+2*243==2*233+479 and F(abs(459-2*233),abs(459-479))==F(7,20), 'exact witness sum and ratio')

def check_compiled_censuses():
    compiler=shutil.which('c++') or shutil.which('clang++') or shutil.which('g++')
    need(compiler is not None, 'a C++17 compiler with __int128 is required')
    out=EVIDENCE_ROOT/'output'
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as directory:
        bins={}
        for name in ('box_calibrations','complete_seam','crossing_slice'):
            binary=Path(directory)/name
            subprocess.run([compiler,'-std=c++17','-O3',str(EVIDENCE_ROOT/'util'/f'{name}.cpp'),'-o',str(binary)],check=True,capture_output=True,text=True,timeout=120)
            bins[name]=binary
        def run(name,*args):
            p=subprocess.run([str(bins[name]),*map(str,args)],check=True,capture_output=True,text=True,timeout=600)
            return p.stdout
        for rec in inputs()['calibrations']:
            result=run('box_calibrations',rec['t'],rec['a'])
            header=result.splitlines()[0]
            vals={k:int(v) for k,v in re.findall(r'(\w+)=(\d+)',header)}
            for key in ('total','domain','occupied_word_modulus_pairs'):
                need(vals.get(key)==rec[key], 'complete all-forcing source calibration count')
            need(vals.get('boxempty')==0, 'finite source calibration has no box failure')
            for g,count in rec['counts'].items():
                need(f'g={g} occupied={count} boxempty=0' in result.splitlines(), 'each proper and trivial forcing class')
        result=run('complete_seam',17,27,17778253)
        need('survivors=8677839 high=5510074 low=749541 seams=117 reversals=0 guarded=0' in result, 'complete (17,27) seam census')
        need('BEST H=1 x=459 y=243 xt=233 yt=479' in result, 'extremal witness retained by exact bounded check')
        result=run('complete_seam',41,65,2000001)
        need('seams=144 reversals=0 guarded=0' in result, 'bounded (41,65) calibration')
        result=run('complete_seam',147,233,10000001)
        need('survivors=6310 high=6283 low=14 seams=0 reversals=0 guarded=0' in result, 'bounded (147,233) probe')
        result=run('crossing_slice')
        need('pairs=1680000' in result and 'steps=45111919' in result, 'complete declared first-crossing slice')
        final=result.splitlines()[-1]
        need('seams=0' in final and 'overflow_guards=0' in final and 'capped=0' in final, 'no first-crossing slice seam, skipped arithmetic or unfinished path')
