"""Cyclic completion of source-built literal gap shadows, then an all-phase repair.

Every target is computed from the source's actual gap before testing a target
cell. The repair balances the shadow's exponent sum over every phase, retaining
all positive possibilities at its minimum one-sided L1 edit distance.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from util.denominator_controls import cycle
from util.sum_cycle_control import need
from util.dyadic_selection import profile,solve,envelope,q_for_word,primitive_period,OWNER
from util.gap_shadow import half_endpoint

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def balanced_words(e,a):
    t=len(e);E=sum(e)
    lower=[1]*t if E>=a else list(e)
    upper=list(e) if E>=a else [a-sum(e)+v for v in e]
    def generate(i,remaining,prefix):
        if i==t:
            if not remaining:yield tuple(prefix)
            return
        lo=max(lower[i],remaining-sum(upper[i+1:]))
        hi=min(upper[i],remaining-sum(lower[i+1:]))
        for v in range(lo,hi+1):
            yield from generate(i+1,remaining-v,prefix+[v])
    yield from generate(0,a,[])


def check_word(p,v,d,caps,source_d):
    t,a,D=p['t'],p['a'],p['D'];alpha=p['alpha'][:t]
    need(len(v)==t and sum(v)==a and min(v)>0,'balanced positive target word')
    q=q_for_word(alpha,v)
    N=sum(c*(1 << z) for c,z in zip(p['c'],q))
    if d*N%D:return None
    R=solve(alpha,[d*(1 << z) for z in q])
    need(all(r.denominator==1 and 1<=r<=cap for r,cap in zip(R,caps)),
         'whole positive ordinary row including the complete upper envelope')
    odd=[F(r,1 << z) for r,z in zip(map(int,R),q)]
    need(all(x.denominator==1 and x.numerator%2 for x in odd),'exact ordinary odd cores')
    need(all(3*odd[i]+d == (1 << v[i])*odd[(i+1)%t] for i in range(t)),
         'all literal cyclic equations including the seam')
    p0=primitive_period(v)
    need(p0<=t<2*t and sum(v[:p0])<=a<2*a,'strict original primitive ranks')
    delta=[R[i]-source_d*p['P'][i] for i in range(t)]
    end=R[0]-source_d*p['Q'][0]
    need(end-delta[0]==source_d*p['U'][0],'actual source seam retained')
    charge=sum(p['c'][i]*(d*(1 << q[i])-source_d*(1 << p['ell'][i])) for i in range(t))
    charge-=(1 << a)*source_d*p['U'][0]
    need(charge==D*delta[0],'full conductor correction with its actual source seam')
    return dict(v=v,q=q,N=N,unit_residual=N%D,R=list(map(int,R)),
                odd=list(map(int,odd)),rank=[p0,sum(v[:p0])],
                source_correction=list(map(str,delta)),source_correction_end=str(end))


def test(word,d,repair):
    base=profile(word,d);n=len(word);t,a,D=base['t'],base['a'],base['D'];out=[]
    for i in range(n):
        if base['h'][i]<=0 or not (base['U'][i]>0>base['U'][(i+1)%n]):continue
        w=tuple(word[i:]+word[:i]);p=profile(w,d);b=d*p['U'][0]
        need(b.denominator==1 and b>0 and b.numerator%2,'actual positive ordinary gap')
        b=int(b); ep=half_endpoint(b,t,a,d);alpha=p['alpha'][:t]
        qq=[0]
        for e,aa in zip(ep['word'],alpha):qq.append(qq[-1]+e-aa)
        q0=-min(qq[:-1]);q=[v+q0 for v in qq[:-1]];qt=qq[-1]+q0
        B=[F((1 << z)*x) for z,x in zip(q,ep['values'][:-1])]
        Bt=(F(2)**qt)*ep['end']
        N=sum(c*(1 << z) for c,z in zip(p['c'],q))
        R=solve(alpha,[d*(1 << z) for z in q])
        need(R[0]-B[0] == F(1 << a,D)*(Bt-B[0]), 'full conductor correction with exact endpoint')
        for j in range(t):
            need(R[j]-B[j] == F(3**j,1 << p['A'][j])*(R[0]-B[0]),
                 'simultaneous correction at every phase')
        v=[alpha[j]+q[(j+1)%t]-q[j] for j in range(t)]
        need(v[:-1]==ep['word'][:-1] and v[-1]==ep['word'][-1]+a-ep['total'],
             'exact one-seam rank correction')
        rec=dict(source_forcing=d,phase=i,t=t,a=a,alpha=alpha,b=b,shadow=ep,
                 q=q,wrapped_word=v,N=N,legal=min(v)>0,
                 actual_integral=(d*N)%D==0,unit_integral=N%D==0,
                 cyclic_actual_row=list(map(str,R)),cyclic_unit_row=list(map(str,[r/d for r in R])),
                 simultaneous_correction=list(map(str,[r-bb for r,bb in zip(R,B)])),
                 unit_shadow_is_ordinary=b%d==0)
        if repair:
            tested=0;native=[];unit=[];caps=envelope(p,d);caps1=envelope(p,1)
            for vv in balanced_words(ep['word'],a):
                tested+=1
                need(tested<=2000000,'explicit small first-test ceiling')
                rr=check_word(p,vv,d,caps,d)
                if rr:native.append(rr)
                rr=check_word(p,vv,1,caps1,d)
                if rr:unit.append(rr)
            rec['all_phase_repair']=dict(words=tested,edit_distance=abs(ep['total']-a),
                                          actual_targets=native,unit_targets=unit)
        out.append(rec)
    return out


def check_shadow_completion():
    fixtures=json.loads((OWNER/'assets/fixtures.json').read_text())
    joint=json.loads((OWNER/'assets/joint_sources.json').read_text())
    inputs=[(r['word'],r['forcing'],True) for r in fixtures['empty_cells']]
    inputs += [(fixtures['interior']['word'],5063,True),(joint['switch_word'],2617,True)]
    inputs += [(cycle(d,x)[1],d,False) for d,x in [(49,25),(193,91),(125,899),(251,1445)]]
    rows=[]
    for w,d,repair in inputs:
        rr=test(list(w),d,repair);rows.extend(rr)
        for r in rr:
            short={k:r[k] for k in ['source_forcing','phase','t','a','b','legal','actual_integral','unit_integral']}
            short['shadow_total']=r['shadow']['total'];short['wrapped_word']=r['wrapped_word']
            if repair:
                re=r['all_phase_repair']
                short['repair']=[re['words'],len(re['actual_targets']),len(re['unit_targets'])]
            print(short,flush=True)
    expected=[(59,3,2,0),(2741,4,165,0),(5063,5,111,5),
              (5063,8,462,14),(5063,13,7,0),(2617,3,84,9)]
    actual=[(r['source_forcing'],r['phase'],r['all_phase_repair']['words'],
             len(r['all_phase_repair']['actual_targets']))
            for r in rows if 'all_phase_repair' in r]
    need(actual==expected, 'complete all-phase balancing counts')
    need(all(not r['all_phase_repair']['unit_targets'] for r in rows
             if 'all_phase_repair' in r), 'no unit target on the controls')
    for d,phase,v,N,expected_R in [
        (5063,5,[1,1,1,1,1,4,3],80224,
         [212768,100040,42578,68930,108458,83875,128344]),
        (2617,3,[1,2,1,2,2,1,2,2,2],206780,
         [41356,33634,53068,42418,66244,26150,41842,16345,25826]),
    ]:
        r=next(r for r in rows if (r['source_forcing'],r['phase'])==(d,phase))
        hit=next(h for h in r['all_phase_repair']['actual_targets'] if list(h['v'])==v)
        need(hit['N']==N and hit['R']==expected_R, 'displayed native cyclic repair witness')
    (HERE/'shadow_completion.json').write_text(json.dumps(rows,indent=2)+'\n')
