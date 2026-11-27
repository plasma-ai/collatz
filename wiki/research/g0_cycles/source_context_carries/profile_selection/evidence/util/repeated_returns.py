"""Native positive integer returns below the exact same-count minimum.

Every odd possible minimum is checked for a first return in at most four
source laps. Crossing below the candidate minimum is an exact rejection.
The successful repeated-source profile pays the entire new determinant.
This finite native test is not an ordinary nonbase return selector.
"""
from pathlib import Path
from time import monotonic
from triple_spans import source, charge, require
import json

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def certificate(word,x,c,target,fw):
    k=len(word); n=len(target)//k
    require(len(target)==n*k and sum(fw)==n*sum(word),'equal average clocks')
    ew=word*n; xx=x*n; k=len(ew)
    h=[0]
    for e,f in zip(ew,fw): h.append(h[-1]+f-e)
    require(h.pop()==0,'height seam')
    low=min(h); h=[v-low for v in h]
    require(max(h)<=sum(ew)-k,'uniform normalized height bound')
    u=[(yy<<hh)-z for yy,hh,z in zip(target,h,xx)]
    require(min(u)>=0 and charge(ew,u,3)==[c*((1<<v)-1) for v in h],'integer potential')
    require(charge(fw,target,3)==[c]*k,'literal native return')
    require(h[0]>0 and u[0]<((1<<h[0])-1)*x[0],'strict minimum inequality')
    d=(1<<sum(ew))-3**k
    require(d%c==0,'repeated native modulus')
    rho=0; a=0
    for e,v in zip(ew,h):
        rho=3*rho+(1<<a)*((1<<v)-1); a+=e
    require(c*rho%d==0 and c*rho//d==u[0],'entire repeated determinant paid')
    return {'source_laps':n,'source_word':ew,'height':h,'carry':u,
            'D':d,'G':d//c,'weighted_charge':rho,'target_word':fw,
            'target_states':target,'minimum':min(target),'maximum':max(target),
            'height_at_source_minimum':h[0],'maximum_height':max(h)}


def main():
    word0=json.loads((HERE/'minplus_profiles.json').read_text())[0]['best']['target_word']
    word,x,c,d=source(word0)
    require(c==14303 and x[0]==385057,'complete same-count native minimum fixture')
    k=len(word); a=sum(word); cap=4*k
    matches=[]; cycles=[]; starts=0; steps=0; began=monotonic()
    for start in range(1,x[0],2):
        starts+=1; y=start; es=[]; ys=[]
        for t in range(1,cap+1):
            ys.append(y); q=3*y+c; ee=(q&-q).bit_length()-1; y=q>>ee
            es.append(ee); steps+=1
            if y<start: break
            if y==start:
                entry={'minimum':start,'K':t,'A':sum(es),'maximum':max(ys)}
                cycles.append(entry)
                if t%k==0 and sum(es)*k==t*a:
                    entry={**entry,**certificate(word,x,c,ys,es)}
                    matches.append(entry)
                    print(json.dumps({q:entry[q] for q in
                       ('minimum','K','A','maximum','source_laps','maximum_height','height_at_source_minimum')}),flush=True)
                break
    require(not any(r['K']==k for r in matches),'independent same-count minimum confirmation')
    report={'source_word':word,'source_states':x,'forcing':c,'source_minimum':x[0],
            'odd_minima_checked':starts,'maximum_first_return':cap,'steps':steps,
            'seconds':monotonic()-began,'all_cycle_summaries':cycles,'same_average_returns':matches}
    (HERE/'repeated_returns.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({q:report[q] for q in ('odd_minima_checked','maximum_first_return','steps','seconds')}),flush=True)


if __name__=='__main__':main()
