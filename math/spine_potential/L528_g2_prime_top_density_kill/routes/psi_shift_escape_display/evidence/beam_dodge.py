#!/usr/bin/env python3
"""Bounded exact beam for an H2_2/nonzero-shift intersection dodge."""
import argparse, json, math, pathlib, time
from dataclasses import dataclass

@dataclass(frozen=True)
class State:
    D:int; N:int; c:int; last_g:int; blocks:tuple
    h2mask:int; nonh2_nonzero:int; maxd:int; records:int

def advance(st,d,g):
    c=3**d*st.c+(1<<st.N)*(3**d-2**d)
    rec=st.records+int(d>st.maxd)
    return State(st.D+d,st.N+d+g,c,g,st.blocks+((d,g),),st.h2mask,
                 st.nonh2_nonzero,max(st.maxd,d),rec)

def rho(st): return st.D*math.log2(3)-st.N

def shift_residue(st,maxd):
    M=1<<st.N; q=3**st.D
    n=(-st.c*pow(q,-1,M))%M or M
    endpoint=(q*n+st.c)//M
    return (-(endpoint+1)*pow(q,-1,1<<maxd))%(1<<maxd)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--horizon',type=int,default=30);ap.add_argument('--max-d',type=int,default=16)
    ap.add_argument('--max-g',type=int,default=4);ap.add_argument('--per-stratum',type=int,default=120)
    ap.add_argument('--max-seconds',type=float,default=300)
    a=ap.parse_args();assert (a.horizon,a.max_d,a.max_g,a.per_stratum)==(30,16,4,120)
    # Seed by the filed C block.
    seed=State(0,0,0,2,(),0,0,0,0);seed=advance(seed,4,2)
    beam=[seed];start=time.monotonic();census=[]
    for step in range(a.horizon):
        strata={}
        for st in beam:
            U=shift_residue(st,a.max_d)
            for d in range(1,a.max_d+1):
                t=U&((1<<d)-1);h2=3*d<=2*st.last_g+10
                if h2 and t!=0: continue
                for g in range(1,a.max_g+1):
                    ns=advance(st,d,g)
                    mask=((st.h2mask<<1)|int(h2))&((1<<a.horizon)-1)
                    ns=State(ns.D,ns.N,ns.c,ns.last_g,ns.blocks,mask,
                             st.nonh2_nonzero+int((not h2) and t!=0),ns.maxd,ns.records)
                    hc=mask.bit_count();strata.setdefault(hc,[]).append(ns)
        beam=[]
        for hc,vals in strata.items():
            vals.sort(key=lambda s:(rho(s),s.nonh2_nonzero,s.records,s.maxd,-s.N),reverse=True)
            # Deduplicate exact cylinder states inside a stratum.
            seen=set()
            for s in vals:
                key=(s.D,s.N,s.c,s.last_g,s.h2mask,s.maxd,s.records)
                if key in seen:continue
                seen.add(key);beam.append(s)
                if len(seen)>=a.per_stratum:break
        census.append({'step':step+1,'beam':len(beam),'strata':len(strata),
                       'max_h2':max((s.h2mask.bit_count() for s in beam),default=0),
                       'max_rho':max((rho(s) for s in beam),default=float('-inf'))})
        if time.monotonic()-start>a.max_seconds:raise TimeoutError('internal bound reached')
    candidates=[]
    for s in beam:
        hc=s.h2mask.bit_count();last10=(s.h2mask&((1<<10)-1)).bit_count()
        if hc>=10 and last10>=3 and s.nonh2_nonzero>=1 and rho(s)>10 and s.maxd>=12 and s.records>=3:
            candidates.append(s)
    candidates.sort(key=lambda s:(s.h2mask.bit_count(),rho(s),s.nonh2_nonzero),reverse=True)
    witness=None
    if candidates:
        s=candidates[0];witness={'blocks':s.blocks,'h2_count':s.h2mask.bit_count(),
            'h2_last10':(s.h2mask&((1<<10)-1)).bit_count(),'rho':rho(s),
            'D':s.D,'N':s.N,'nonh2_nonzero':s.nonh2_nonzero,'max_depth':s.maxd,
            'depth_records':s.records}
    out={'driver_assertions':'PASS','outcome':'falsified-as-probed' if witness else 'survived-probe',
         'witness':witness,'census':census,'elapsed_seconds':time.monotonic()-start,
         'scope':'Finite beam negative control only; not a Psi2 or corner-word counterexample.'}
    here=pathlib.Path(__file__).resolve().parent;(here/'beam_verdict.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
