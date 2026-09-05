#!/usr/bin/env python3
"""Exact replay and O(V)-constant calibration at beam non-H2 shift sites."""
from __future__ import annotations
import argparse,json,math,time
from fractions import Fraction
from pathlib import Path

def min_integer_C(phi:Fraction,g:int,V:int):
    C=0
    while True:
        exp=2*(g+C*V)
        if (1<<exp)*phi.denominator**3 >= phi.numerator**3:
            return C
        C+=1
        if C>100000: raise RuntimeError('constant search escaped bound')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--beam-verdict',required=True);ap.add_argument('--beam-replay',required=True)
    ap.add_argument('--V',type=int,default=2);ap.add_argument('--max-sites',type=int,default=10);ap.add_argument('--max-seconds',type=float,default=30)
    a=ap.parse_args();assert (a.V,a.max_sites)==(2,10);start=time.monotonic()
    bv=json.load(open(a.beam_verdict)); old=json.load(open(a.beam_replay)); blocks=[tuple(x) for x in bv['witness']['blocks']]
    D=N=c=0;states=[]
    for d,g in blocks:
        c=3**d*c+(1<<N)*(3**d-2**d);D+=d;N+=d+g;states.append((D,N,c,g))
    sites=[];h2_nonzero=0;nonh2_nonzero=0
    for idx,(D,N,c,gcur) in enumerate(states[:-1],start=1):
        dnext=blocks[idx][0];q=3**D;M=1<<N
        n=(-c*pow(q,-1,M))%M or M; endpoint=(q*n+c)//M
        t=(-(endpoint+1)*pow(q,-1,1<<dnext))%(1<<dnext)
        h2=3*dnext<=2*gcur+5*a.V
        h2_nonzero+=int(h2 and t!=0);nonh2_nonzero+=int((not h2) and t!=0)
        if (not h2) and t!=0:
            phi=Fraction(q*n+c,q)
            realC=(1.5*(math.log2(phi.numerator)-math.log2(phi.denominator))-gcur)/a.V
            Cint=min_integer_C(phi,gcur,a.V)
            # exact minimality teeth
            assert (1<<(2*(gcur+Cint*a.V)))*phi.denominator**3>=phi.numerator**3
            if Cint>0: assert (1<<(2*(gcur+(Cint-1)*a.V)))*phi.denominator**3<phi.numerator**3
            sites.append({'j':idx,'D':D,'N':N,'g_j':gcur,'d_next':dnext,'t_j':t,
                          'Phi_numerator':phi.numerator,'Phi_denominator':phi.denominator,
                          'log2_Phi':math.log2(phi.numerator)-math.log2(phi.denominator),
                          'implied_C_real':realC,'least_integer_C':Cint})
    failures=[]
    if h2_nonzero!=old['h2_nonzero']:failures.append({'h2_nonzero_new':h2_nonzero,'old':old['h2_nonzero']})
    if nonh2_nonzero!=old['nonh2_nonzero']:failures.append({'nonh2_nonzero_new':nonh2_nonzero,'old':old['nonh2_nonzero']})
    if len(sites)>a.max_sites:failures.append({'site_bound_exceeded':len(sites),'max':a.max_sites})
    measured=max((s['implied_C_real'] for s in sites),default=None);Cuniform=max((s['least_integer_C'] for s in sites),default=0)
    holds=not failures and all((1<<(2*(s['g_j']+Cuniform*a.V)))*s['Phi_denominator']**3>=s['Phi_numerator']**3 for s in sites)
    result={'inequality_holds_at_witness':holds,'measured_constant':measured,
            'least_uniform_integer_constant':Cuniform,'V':a.V,'sites':sites,
            'replay_counts':{'h2_nonzero':h2_nonzero,'nonh2_nonzero':nonh2_nonzero},
            'failures':failures,
            'memo':'A common finite constant prices all three bounded non-H2 dodge sites. This is tautologically finite-horizon and outside the H2/t=0 hypothesis of the route gap bill; it neither verifies nor refutes the infinite dodge-budget target.',
            'elapsed_seconds':time.monotonic()-start}
    here=Path(__file__).resolve().parent;(here/'verdict.json').write_text(json.dumps(result,indent=2)+'\n')
    with (here/'site_table.txt').open('w') as f:
        f.write('j D N g dnext t log2Phi C_real C_integer\n')
        for s in sites:f.write(f"{s['j']} {s['D']} {s['N']} {s['g_j']} {s['d_next']} {s['t_j']} {s['log2_Phi']:.12f} {s['implied_C_real']:.12f} {s['least_integer_C']}\n")
    print(json.dumps({k:result[k] for k in ['inequality_holds_at_witness','measured_constant','least_uniform_integer_constant','replay_counts','failures','memo','elapsed_seconds']},indent=2))
if __name__=='__main__':main()
