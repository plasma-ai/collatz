"""Grouped native cuts, complete body transport and exact source-free prices.

Finite calibrations at unchanged originals. No cofinal theorem is inferred.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
from transport import state_body,compare,encode,require,Body,dot,path

from common import OUT,check

def run():
    records=[];pairs=[];grouping=[]
    for tag,p,q,s,chart in [('native',9,8,891711488,(1,5,2)),
                           ('control',3,2,1,(1,0,1))]:
        bodies={}
        for k in (3,4,5,6):
            body=state_body(f'{tag}_{3*k}',p,q,s,chart,2*k,k,18)
            body.minimum();bodies[k]=body;records.append(body.record())
            print(body.label,'min',body.opt['price'],'radial',body.radial,
                  'v',body.opt['image'][1],'facets',len(body.facets),flush=True)
        relations={}
        for i,j in ((3,4),(4,5),(5,6),(3,5),(4,6),(3,6)):
            rec=compare(bodies[i],bodies[j]);pairs.append(rec);relations[i,j]=rec
        for i,j,k in ((3,4,5),(4,5,6),(3,4,6)):
            ab=relations[i,j]['same_physical_pairs']['new_over_old'][0]
            bc=relations[j,k]['same_physical_pairs']['new_over_old'][0]
            ac=relations[i,k]['same_physical_pairs']['new_over_old'][0]
            require(ac<=ab*bc,'complete body operator submultiplicativity')
            grouping.append(dict(label=tag,cuts=[3*i,3*j,3*k],
                                 serial=ab*bc,direct=ac,overcharge=ab*bc/ac))
            print('GROUP',tag,i,j,k,'serial',float(ab*bc),'direct',float(ac),'overcharge',float(ab*bc/ac),flush=True)
    (OUT/'grouped_transport.json').write_text(json.dumps(dict(bodies=records,comparisons=pairs,groups=grouping),default=encode,indent=2)+'\n')

if __name__=='__main__':run()
