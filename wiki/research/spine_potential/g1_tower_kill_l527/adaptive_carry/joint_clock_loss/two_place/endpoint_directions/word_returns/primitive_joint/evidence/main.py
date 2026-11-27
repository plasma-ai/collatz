"""Exact complete-word, primitive-partition and joint-center controls.

Default: all six histories, all stated partition/transport domains, both joint
continued-fraction families and sixteen shifted axes. Quick mode retains the
word/transport checks and named witnesses but omits the large center scans,
partition census and critical-clock search. Integers/Fractions decide every
mathematical obligation; floating logarithms label finite data only.
"""
from pathlib import Path
import itertools
import json
import math
import runpy
import sys
import time
import traceback
from fractions import Fraction as F
from tools import Checker, evidence_parser


def main():
    args=evidence_parser(__doc__).parse_args()
    here=Path(__file__).resolve().parent
    sys.path.insert(0,str(here/'util'))
    import local_checks as ck
    import partitions as ch
    ex=ch.ex
    verdict=Checker(quiet=True)
    try:
        histories={name:(x,E) for name,x,E in ch.histories()}
        verdict.check('six declared integer sources',set(histories)=={
            'ramp','burst','phase4_K6','phase4_K8','fixed_2pow25_minus1','interleaving_L1460_theta4'})
        # Check the general raw-cover statement with three groups as well.
        tested=0
        for name,(x,E) in histories.items():
            ms,N,S=ex.hist(E);j=min(5,len(E))
            source=3**S[j]*ms[0]
            ts=[3**(S[j]-S[i+1])*(1<<N[i])*E[i]['C'] for i in range(j)]
            for labels in itertools.product(range(3),repeat=j):
                if 1 not in labels or 2 not in labels:continue
                ys=[source+sum(t for t,c in zip(ts,labels) if c==0)]+[
                    sum(t for t,c in zip(ts,labels) if c==k) for k in (1,2)]
                g=math.gcd(*ys);beta=ex.v(g,2);alpha=ex.v(ys[0],3)
                raw=(1<<beta)*math.prod(ex.out(y) for y in ys)
                primitive=(1<<beta)*math.prod(ex.out(y//g) for y in ys)
                ck.require(sum(ys)==ms[j]<<N[j],'three-group full identity')
                ck.require(primitive*ms[j]*3**alpha>=source,'source-position budget')
                ck.require(raw*3**(2*max(e['D'] for e in E[:j]))>=source,'three-group covering bound')
                ck.require(raw==primitive*ex.out(g)**3,'three-group full primitive correction')
                tested+=1
        verdict.check('nonempty general-partition coverage',tested==5*(3**5-2*2**5+1)+(3**3-2*2**3+1))
        witnesses=json.loads((here/'assets/joint_witnesses.json').read_text())
        verdict.check('three named exact witnesses',len(witnesses)==3)
        for row in witnesses:
            M,m,N,S=map(int,(row['source'],row['endpoint'],row['N'],row['S']))
            q0,qj=F(row['q0']),F(row['qj'])
            if row['history']!='seed_seven':
                x,E=histories[row['history']];ms,ns,ss=ex.hist(E);e,f=row['window']
                ck.require(x==int(row['source_x']) and (M,m,N,S)==(ms[e],ms[f],ns[f]-ns[e],ss[f]-ss[e]),'witness unchanged original history')
            else:
                ck.require(4*7==27+1 and 128==9*7+65,'seed-seven actual bank equations')
            den=math.lcm(q0.denominator,qj.denominator)
            A=int(den*(M+q0));B=int(den*(m+qj))
            g=math.gcd(3**S*A,B<<N);Q=((B<<N)-3**S*A)//g
            ray=F(m+qj,M+q0);r=ray.denominator;b0=ray.numerator
            eroot=math.gcd(r,q0.numerator+M*q0.denominator)
            ck.require(A>0 and B>0 and Q!=0,'witness positive banks and nonzero residual')
            ck.require(g==int(row['full_gcd']) and Q==int(row['Q']),'witness full gcd and signed residual')
            ck.require(eroot==int(row['source_root_divisor']),'witness actual reduced source-root divisor')
            ck.require(ex.price(M,m,N,S,q0,qj)==int(row['W']),'witness both heights and outside residual')
        for mult,offset,start,expected in [(3,-1,5,[5,7,10,5]),(5,1,1,[1,3,8,4,2,1])]:
            xs=[start]
            for _ in expected[1:]:
                n=xs[-1];xs.append((mult*n+offset)//2 if n%2 else n//2)
            ck.require(xs==expected,'signed and multiplier-five cyclic controls')
        modules=['transport','content_transport','return_fourier','smooth_controls']
        if not args.quick:modules+=['partitions','critical_filter','joint_rays','shifted_rays']
        for module in modules:
            before=ck.checks_performed;start=time.monotonic()
            print('running '+module,flush=True)
            runpy.run_path(str(here/'util'/(module+'.py')),run_name='__main__')
            verdict.check(module+' executed exact obligations',ck.checks_performed>before)
            print(module+' elapsed seconds '+str(round(time.monotonic()-start,2)),flush=True)
        tr=json.loads((ck.OUT/'transport.json').read_text())
        verdict.check('whole-block, recoloring and packing coverage',
            tuple(sum(r[k] for r in tr) for k in ('actual_blocks','recoloring_pairs','packing_checks'))==(2181,355531,14460))
        sm=json.loads((ck.OUT/'smooth_controls.json').read_text())
        verdict.check('smooth controls and staircase failures',
            [r['count'] for r in sm['smooth']]==[7,12,23,37,58,104] and
            all(r['repeated_binary_valuations'] and not r['valid_staircase_sources'] for r in sm['smooth']))
        if not args.quick:
            cr=json.loads((ck.OUT/'critical_filter.json').read_text())
            verdict.check('critical-clock phase and word distinction',
                [(r['scanned'],r['arithmetic_floor_edges'],r['phase_feasible_edges'],r['word_member_edges']) for r in cr['rows']]==[(1337171,44,1,0),(40656,3,0,0)])
            jr=json.loads((ck.OUT/'joint_rays.json').read_text())
            sr=json.loads((ck.OUT/'shifted_rays.json').read_text())
            verdict.check('unshifted joint-center coverage',sum(r['constructed_centers'] for h in jr for r in h['windows'])==1249443)
            verdict.check('sixteen shifted axes and joint-center coverage',len(sr)==16 and sum(h['result']['constructed_centers'] for h in sr)==1660435)
        verdict.check('all exact guards passed',ck.checker.passed)
    except Exception:
        traceback.print_exc()
        verdict.check('finite evidence execution',False)
    return verdict.finish()

if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
