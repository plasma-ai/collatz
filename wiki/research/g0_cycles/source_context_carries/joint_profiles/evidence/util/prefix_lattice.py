"""Uniform ordinary-prefix exclusion certificates from actual two-word rows."""
from fractions import Fraction as F
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json
from paired_excursions import rho,need

def certificate(alpha,beta,crossings):
    t=len(alpha);A=sum(alpha);need(len(beta)==t and sum(beta)==A,'equal prefix counts')
    need(alpha[-1]==1 and beta[-1]==2 and sum(beta[:-1])-sum(alpha[:-1])==-1,
         'terminal debt one and outgoing pair one,two')
    mod=1<<(A+1);inv=pow(3**t,-1,mod)
    qa=((1<<A)-rho(alpha))*inv%mod
    qb=((1<<A)-rho(beta))*inv%mod
    residue=(qb-qa)%mod
    need(qa%2==qb%2==1 and residue%2==0,'ordinary phase parities')
    # Check each complete cylinder on its canonical positive representative.
    for w,x0 in [(alpha,qa),(beta,qb)]:
        x=x0
        for e in w:
            need((3*x+1)%(1<<e)==0,'cylinder exact division');x=(3*x+1)>>e
            need(x>0 and x%2==1,'cylinder exact native valuation')
    intervals=[]
    for j in crossings:
        bj=sum(beta[:j]);B=rho(beta[:j])-rho(alpha[:j])
        lo=F((1<<bj)-B,3**j)
        hi=F(rho(alpha[:j+1])-rho(beta[:j+1]),3**(j+1))
        end=t-1;Bend=sum(beta[:end])
        hi2=F(rho(alpha[:end])-rho(beta[:end])-5*(1<<Bend),3**end)
        first=residue+mod*((lo-residue)/mod).__ceil__()
        need(first>=lo and first-mod<lo,'first exact admitted carry')
        intervals.append(dict(crossing=j,lo=str(lo),hi_strict=str(hi),
                              hi_inclusive=str(hi2),first_admitted=str(first),
                              feasible=first<hi and first<=hi2))
    return dict(prefix_mass=A,residue=str(residue),modulus=str(mod),intervals=intervals)

def main():
    here=OUTPUT
    data=json.loads((here/'paired_excursions.json').read_text());out=[]
    for rec in data['records']:
        for c in rec['candidates']:
            t=c['length'];alpha=c['alpha'][:t];beta=c['beta'][:t]
            out.append(dict(K=rec['K'],A=rec['A'],labels=rec['labels'],
                            start=c['start'],length=t,source_minimum=rec['minimum'],
                            native_L0=c['initial_carry'],native_M=c['M'],
                            alpha=alpha,beta=beta,**certificate(alpha,beta,c['crossings'])))
    need(len(out)==5,'declared five prefix witnesses')
    expected=json.loads((Path(__file__).resolve().parent.parent/'assets/prefix_pairs.json').read_text())
    actual=[dict(name='pair'+str(i+1),alpha=r['alpha'],beta=r['beta'],
                 crossings=[v['crossing'] for v in r['intervals']],
                 labels=r['labels'],start=r['start']) for i,r in enumerate(out)]
    need(actual==expected,'retained explicit five prefix inputs')
    need(all(not v['feasible'] for r in out for v in r['intervals']),
         'every actual seeded prefix has empty ordinary carry interval')
    (here/'prefix_lattice.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Five exact ordinary-prefix intervals excluded, uniformly in their completing tails.')

if __name__=='__main__':main()
