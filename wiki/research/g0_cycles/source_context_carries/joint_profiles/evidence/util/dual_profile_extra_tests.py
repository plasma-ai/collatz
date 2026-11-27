"""Reproduce the bounded class scan and fixed-forcing descent first tests."""
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json
from math import gcd

from joint_dual_profile_probe import solve
from profile_residue_solver import solve_box
from dual_profile_probe import source, target, numerator, need

HERE=OUTPUT


def class_scan():
    out=[]
    for data in json.loads((HERE/'joint_dual_profile_results.json').read_text()):
        w=data['word'];G=data['G'];base=data['class_residues'];c,xs,D,_=source(w)
        attempts=[];found=[]
        for bound in [1,2,3]:
            for t in range(1,65):
                if gcd(t,G)!=1:continue
                residues=[(t*z)%G for z in base]
                for orientation in [1,-1]:
                    r=solve(w,G,residues,bound,orientation)
                    attempts.append([bound,t,orientation,r['success'],r['final_states']])
                    if r['success']:
                        cert=target(w,tuple(r['profile']),c,D,G,xs)
                        need(cert['admitted'] and cert['lower_min'],'actual coupled target')
                        found.append(dict(multiplier=t,**r,target=cert))
                if found:break
            if found:break
        out.append(dict(label=data['label'],attempts=attempts,found=found))
        print(data['label'],'class tests',len(attempts),'first successes',
              [(x['bound'],x['multiplier'],x['orientation']) for x in found],flush=True)
    (HERE/'joint_class_scan_results.json').write_text(json.dumps(out,indent=2)+'\n')


def fixed_descent():
    # Exact old failed-diagonal source, kept inline to make this new test portable.
    w=[2,1,2,1,2,2,2,2,2,2,1,2,2,1,1,1,1]
    c,xs,D,G=source(w);trail=[]
    need(c==14303 and G==355,'declared forcing and full divisor')
    for _ in range(100):
        at=xs.index(min(xs));w=w[at:]+w[:at];xs=xs[at:]+xs[:at]
        need(numerator(w)==G*xs[0],'fixed forcing at rotated seam')
        tries=[];found=None
        for h in range(1,sum(w)-len(w)+1):
            r=solve_box(w,G,h)
            tries.append({k:v for k,v in r.items() if k!='profile'})
            if r['success']:
                found=target(w,tuple(r['profile']),c,D,G,xs);break
        trail.append(dict(word=w,minimum=min(xs),maximum=max(xs),tries=tries,target=found))
        if found is None:break
        need(found['start']<min(xs),'strict decrease without normalizing forcing')
        w=found['word'];xs=found['states']
    else:raise RuntimeError('Unresolved descent cutoff; no exclusion')
    need([s['minimum'] for s in trail]==[931457,779617,609697,558497,460321,386593],
         'complete fixed-forcing path')
    record=dict(c=c,G=G,D=D,steps=trail)
    (HERE/'profile_fixed_forcing_descent.json').write_text(json.dumps(record,indent=2)+'\n')
    print('Fixed forcing',c,'strict steps',len(trail)-1,'terminal',trail[-1]['minimum'],flush=True)


if __name__=='__main__':
    class_scan()
    fixed_descent()
