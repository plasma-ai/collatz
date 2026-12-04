"""Exact finite checks for correlated rounding and unit adjacent strips."""
from fractions import Fraction as F
from math import gcd
import json

from util.whole_phase_rounding import (
    OWNER, profile, require, valuation, primitive_period, envelope, solve,
    legal_envelopes, rounding, checks, run as baseline_run,
)
from util.correlated_sweeps import run as sweep_run
from util.cyclic_binary_rounding import cyclic_binary_round, exact_fixture
from util.arithmetic import compositions, rho
from util.joint_sources import minimum_bound, half_cycles


def inputs():
    fixtures=json.loads((OWNER/'assets/fixtures.json').read_text())
    joint=json.loads((OWNER/'assets/joint_sources.json').read_text())
    big=json.loads((OWNER/'assets/complete_bounds.json').read_text())
    words={x['forcing']:tuple(x['word']) for x in fixtures['empty_cells']}
    words.update({5063:tuple(fixtures['interior']['word']),2617:tuple(joint['switch_word']),
                  big['d']:tuple(big['word']),19*big['d']:tuple(big['word'])})
    words.update({x['forcing']:tuple(x['word']) for x in joint['mirror_controls']})
    data=json.loads((OWNER/'assets/correlated_rounding.json').read_text())
    return words,data


def graph_checks(guarded=True):
    words,data=inputs()
    for expected in data['baseline_expected']:
        if not guarded and expected['t']>9:continue
        d=expected['d']
        result=baseline_run(words[d],d,guard=20000 if expected['t']<=9 else 2000,
                            project_conductor=expected['conductor_projected'])
        for key,value in expected.items():require(result[key]==value,f'baseline exact domain {d}: {key}')
    for expected in data['sweep_expected']:
        if not guarded and expected['t']>9:continue
        d=expected['d']
        result=sweep_run(words[d],d,expected['kind'],guard=20000 if expected['t']<=9 else 2000)
        for key,value in expected.items():require(result[key]==value,f'sweep exact domain {d}: {key}')


def scaled_counterexample():
    words,data=inputs();z=data['scaled_source'];d=z['d'];p=profile(words[d],d)
    D=p['D'];t=p['t'];alpha=p['alpha'][:t];caps=envelope(p,d)
    require(d==z['scale']*z['base_d'] and gcd(z['scale'],D)==1,'coprime ordinary-source rescaling')
    require(primitive_period(words[d])==2*t and len(set(p['H']))>1,'primitive changing-height source')
    require(all(x.denominator==1 and x>0 for x in p['x']),'ordinary positive scaled source')
    for i,x in enumerate(p['x']):
        require(3*x+d==(1<<words[d][i])*p['x'][(i+1)%(2*t)],'all original literal edges')
    hits=[];count=0
    for v in compositions(t,p['a']):
        count+=1
        require((d*rho(v)%D==0)==(z['base_d']*rho(v)%D==0),'wordwise rescaling equivalence')
        if d*rho(v)%D==0:hits.append(v)
    require(count==z['words_checked'] and len(hits)==z['native_target_words'],'complete inhabited target cell')
    result=sweep_run(words[d],d,'baseline',keep_graph=True)
    require(result['closed'] and result['generated']==z['baseline_states'] and result['targets']==0,
            'complete baseline failure reconstructed by the sweep implementation')
    states={tuple(x['q']) for x in result['states']}
    require(all(tuple(q) in states for row in result['states'] for q in row['edges']),
            'the exhausted state set contains every successor')
    require(all(d*sum(p['c'][i]*(1<<q[i]) for i in range(t))%D for q in states),
            'all states miss the full conductor')
    witness=data['scaled_witness'];chain=witness['chain'];first=chain[0]
    require(first['rule']=='arithmetic/nearest/majorant','source seed rule')
    seed=[max(1,min(caps[i],rounding(d*p['S'][i]/2,F(1,2)))) for i in range(t)]
    require(seed==first['seed'],'actual arithmetic source mean')
    require(('majorant',tuple(first['q'])) in legal_envelopes(alpha,[valuation(x) for x in seed]),
            'initial legal majorant')
    for previous,current in zip(chain,chain[1:]):
        q=tuple(previous['q']);R=solve(alpha,[d*(1<<h) for h in q])
        parts=current['rule'].split('/')
        require(parts[0]=='projection','only prescribed projection edges in the witness')
        if parts[1]=='common':theta=[F('/'.join(parts[2:-1]))]*t
        elif parts[1]=='floor':theta=[F(0)]*t
        elif parts[1]=='nearest':theta=[F(1,2)]*t
        else:
            require(parts[1] in ('plus','minus'),'signed source threshold rule')
            sign=1 if parts[1]=='plus' else -1
            theta=[(p['S'][i]+sign*((-1)**i)*p['U'][i])/(2*p['S'][i]) for i in range(t)]
        seed=[max(1,min(caps[i],rounding(R[i],theta[i]))) for i in range(t)]
        require(seed==current['seed'],'exact cyclic rounding and inclusive bounds')
        require((parts[-1],tuple(current['q'])) in legal_envelopes(alpha,[valuation(x) for x in seed]),
                'the prescribed whole-phase legalizer')
    target=witness['target'];q=target['q'];R=solve(alpha,[d*(1<<h) for h in q])
    checked=checks(p,d,q,R,caps)
    require(checked==target,'full target, signed charge, seam, carries and original ranks')
    require(tuple(target['v']) in hits,'witness belongs to the inhabited cell')


def threshold_and_trap_checks():
    words,_=inputs();counts={59:3,2741:0,5063:5,2617:9,4371895:0,83066005:0,125:0,251:0}
    def ceiling(x):return -(-x.numerator//x.denominator)
    for d,w in words.items():
        p=profile(w,d);m=p['D']//gcd(d,p['D']);collapsed=0
        for i in range(p['t']):
            S=d*p['S'][i];V=((-1)**i)*d*p['U'][i]
            plus=ceiling(m*(S-V)/(2*S));minus=ceiling(m*(S+V)/(2*S));near=(m+1)//2
            if m*abs(V)<S:require(plus==minus==near,'strict signed-threshold squeeze')
            collapsed+=plus==minus==near
            for j in {0,m-1,plus-1,plus,minus-1,minus,near-1,near}:
                if 0<=j<m:
                    require(rounding(F(j,m),(S+V)/(2*S))==int(j>=plus),'plus integer threshold')
                    require(rounding(F(j,m),(S-V)/(2*S))==int(j>=minus),'minus integer threshold')
            lam=F(1<<p['a'],3**p['t']);r=p['P'][i]/p['Q'][i]
            require(1/lam<r<lam and abs(p['U'][i])/p['S'][i]<F(p['D'],p['M']),
                    'positive paired-product squeeze holds already rationally')
        require(collapsed==counts[d],'complete native collapsed-phase count')
        if d in (125,251):
            require(all(x.denominator==1 for x in p['U']), 'ordinary antiperiodic mirror mode')
            require(any(x.denominator!=1 for x in p['S']), 'the other mirror mode is nonordinary')
            crossings=set()
            for i in range(2*p['t']):
                if p['U'][i]>0>p['U'][(i+1)%(2*p['t'])]:
                    H,u=p['h'][i],p['U'][i]
                    require(H>0 and 0<3*u+1<(1<<H), 'exact oriented crossing inequality')
                    crossings.add((H,int(u)))
            require({125:(3,1),251:(4,3)}[d] in crossings, 'retained integral crossing with full M closure')
    p=profile(words[59],59);alpha=p['alpha'][:3];q=(1,0,0);k=59
    R=solve(alpha,[59*(1<<h) for h in q])
    require(R==[F(2242,5),F(1829,5),F(2891,5)],'exact nonintegral trap root')
    theta_plus=[(p['S'][i]+((-1)**i)*p['U'][i])/(2*p['S'][i]) for i in range(3)]
    seed=[k*rounding(p['S'][i]/2,theta_plus[i]) for i in range(3)]
    require((0,0,0) in [z for _,z in legal_envelopes(alpha,[valuation(x) for x in seed])],
            'source reaches zero-height branch')
    zero=solve(alpha,[59]*3);seed=[k*rounding(x/k,F(1,2)) for x in zero]
    require(q in [z for _,z in legal_envelopes(alpha,[valuation(x) for x in seed])],
            'zero-height branch reaches trap')
    for sign in (0,1,-1):
        theta=[F(1,2)]*3 if sign==0 else [(p['S'][i]+sign*((-1)**i)*p['U'][i])/(2*p['S'][i]) for i in range(3)]
        seed=[k*rounding(R[i]/k,theta[i]) for i in range(3)]
        require(seed==[472,354,590],'exact nearest and signed seed')
        require([z for _,z in legal_envelopes(alpha,[valuation(x) for x in seed])]==[q],
                'both legalizers return to the nonintegral state')


def binary_checks():
    exact_fixture()
    alpha=(2,1,2);q=(1,0,1);R=solve(alpha,[1<<h for h in q])
    z=cyclic_binary_round(R,alpha,1)
    require(R==[F(46,5),F(37,5),F(58,5)],'unit local-to-global counterexample')
    require(z['matrices']==[[[True,False],[False,True]],[[True,False],[False,False]],[[False,False],[False,True]]],
            'each exact unit edge matrix')
    require(all(any(map(any,M)) for M in z['matrices']) and not z['witnesses'],
            'local edges exist but no cyclic binary assignment exists')
    alpha=(2,2,2);R=solve(alpha,[2,1,1]);z=cyclic_binary_round(R,alpha,1)
    require([x['row'] for x in z['witnesses']]==[[1,1,1],[2,2,2]],'out-of-scope trivial-cycle positive control')
    words,_=inputs()
    for d,w in words.items():
        p=profile(w,d);t=p['t'];alpha=p['alpha'][:t]
        B=[int(d*max(p['P'][i],p['Q'][i])) for i in range(t)]
        raw=[valuation(x) for x in B];q=[x-min(raw) for x in raw]
        require(min(alpha[i]+q[(i+1)%t]-q[i] for i in range(t))>=1,'source maximum branch is legal on this fixture')
        R=solve(alpha,[d*(1<<h) for h in q])
        require(d>=max((1<<a)+3 for a in alpha),'native large-forcing bound')
        require(not cyclic_binary_round(R,alpha,d,envelope(p,d))['witnesses'],'no nearest-cube native literal correction')


def adjacent_and_controls():
    def low(n):return abs(n)&-abs(n)
    def adjacent(n,a,m=3,d=1):
        x=F(m*n+d*low(n),1<<a);y=F(m*(n+1)+d*low(n+1),1<<a)
        return x,y,x.denominator==y.denominator==1 and abs(y-x)<=1
    def predicted(n,a):
        if n%4==1:return a==2
        if n%4==2:return a==1
        if n%8==4:return (3*n+4)%(1<<a)==0
        if n%16==8:return a==2
        return False
    for n in range(1,257):
        for a in range(1,11):
            x,y,ok=adjacent(n,a)
            require(ok==predicted(n,a),'four exact adjacent-edge types')
            if ok and y<x:
                require(int(y)%4==3,'reversal ends in a forbidden next type')
                require(not any(adjacent(int(y),b)[2] for b in range(1,11)),'reversal cannot continue through another total edge')
    require(adjacent(4,2)==(F(4),F(4),True),'unit positive merger')
    require(adjacent(3,2,3,-1)==(F(2),F(2),True),'minus control also merges')
    require(not any(abs((1<<k)-1)==5 for k in range(1,12)),'five-map finite merger check')
    controls=[(-1,3,1,(1,1)),(-5,3,1,(2,3)),(-17,3,1,(7,11)),
              (5,3,-1,(2,3)),(17,3,-1,(7,11)),(13,5,1,(3,7)),(17,5,1,(3,7))]
    for start,m,d,expected in controls:
        x=start;values=[];word=[]
        while x not in values:
            values.append(x);z=m*x+d;a=valuation(abs(z));word.append(a);x=z//(1<<a)
            require(len(values)<=100,'finite named control closes')
        require(x==start and (len(word),sum(word))==expected,'exact primitive control ranks')
        n,A=expected
        require(not(n%2==0 and (n//2)%2==1 and A%2==0),'named control lacks the odd-half/even-total antecedent')


def model_and_empty_checks():
    for t,a in ((3,5),(5,8)):
        D=(1<<a)-3**t;M=(1<<a)+3**t
        for v in compositions(t,a):
            require((1<<v[0])*rho(v[1:]+v[:1])==3*rho(v)+D,'rotation ties zero residues')
            require(rho(v+v)==M*rho(v),'repetition carries the M factor')
    require(2**638<3**403<2**639,'first positive conductor at t403')
    B=minimum_bound(403,639,1)
    require(B==744,'exact maximum integer minimum in that necessary domain')
    longest=0
    for start in range(3,B+1,2):
        x=start;steps=0
        while x>=start and steps<1000:
            z=3*x+1;x=z>>(valuation(z));steps+=1
        require(x<start,'all admissible odd minima descend below themselves')
        longest=max(longest,steps)
    require(longest==51 and 2**676*6**403>19**403,'finite descent coverage and model maximum already excluded')
    words,_=inputs()
    for d in (59,2741):
        p=profile(words[d],d);count=0
        for v in compositions(p['t'],p['a']):
            count+=1;require(d*rho(v)%p['D']!=0,'complete empty native half cell')
        require(count=={59:6,2741:12870}[d],'complete word domain size')
    for d,bound in ((125,6220),(251,7985)):
        p=profile(words[d],d);z=half_cycles(p['t'],p['a'],d)
        require(z['bound']==bound and not z['hits'],'complete mirror half-cell minimum check')
