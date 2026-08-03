#!/usr/bin/env python3
"""Finite exact joined forward+inverse anchor-zone battery.

Domain: the eight pre-registered witnesses, five fixed rungs, beta<K and
|delta|<=rho. Forward Q inventories and mediant translates are reconstructed
verbatim from zone_ii_statement; no dlogs or unbounded search.
"""
from __future__ import annotations
import argparse,json,math
from pathlib import Path
SPINE=[(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94)]
W=[((19,12),25),((19,12),47),((19,12),73),((19,12),75),
   ((46,29),7),((65,41),7),((84,53),7),((149,94),11)]
def D(pair): a,k=pair; return abs(2**a-3**k)
def q_inventory(idx):
 ans={1}; ans.update(D(SPINE[i]) for i in range(1,idx) if D(SPINE[i])>1)
 for i in range(1,idx+1):
  a,k=SPINE[i]; ap,kp=SPINE[i-1]; e=abs(2**(a-ap)-3**(k-kp))
  if e>1: ans.add(e)
 return sorted(ans)
def ceil_log2(n): return (n-1).bit_length()
def build(pair):
 idx=SPINE.index(pair); a,k=pair; d=D(pair); dp=D(SPINE[idx-1]); assert math.gcd(d,dp)==1
 rho=ceil_log2(d*dp); assert (1<<(rho-1))<d*dp<=(1<<rho)
 Q=q_inventory(idx); Qu=[q for q in Q if math.gcd(q,d)==1]
 anchors=set()
 for q in Qu:
  for eps in (1,-1):
   for beta in range(k): anchors.add(eps*q*pow(3,beta,d)%d)
 step=(a-SPINE[idx-1][0],k-SPINE[idx-1][1]); translated=step in SPINE[:idx]
 if translated:
  shift=pow(pow(2,SPINE[idx-1][0],d),-1,d)
  anchors|={x*shift%d for x in list(anchors)}
 inverse_anchors={eps*pow(3,beta,d)*pow(dp,-1,d)%d for eps in (1,-1) for beta in range(k)}
 def cover(origins):
  out=set(); inv2=pow(2,-1,d)
  for x in origins:
   y=x
   for delta in range(rho+1): out.add(y); y=2*y%d
   y=x
   for delta in range(rho+1): out.add(y); y=y*inv2%d
  return out
 return {'idx':idx,'D':d,'Dprev':dp,'rho':rho,'Q':Q,'Qunit':Qu,'translated':translated,
         'forward_anchors':anchors,'inverse_anchors':inverse_anchors,
         'forward_cover':cover(anchors),'inverse_cover':cover(inverse_anchors)}
def inverse_matches(y,p):
 d,dp,rho=p['D'],p['Dprev'],p['rho']; k=SPINE[p['idx']][1]; out=[]
 for delta in range(-rho,rho+1):
  z=y*pow(2,delta,d)%d if delta>=0 else y*pow(pow(2,-1,d),-delta,d)%d
  for eps in (1,-1):
   for beta in range(k):
    rhs=eps*pow(3,beta,d)*pow(dp,-1,d)%d
    if z==rhs:
     # Exact equation cross-check in the survey's multiplied form.
     assert y*dp*pow(2,delta,d)%d == eps*pow(3,beta,d)%d
     out.append({'delta':delta,'epsilon':eps,'beta':beta,'residue':z})
 return out
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,required=True); ap.add_argument('--random-scan-max',type=int,default=10000); args=ap.parse_args()
 assert args.random_scan_max==10000
 pdata={pair:build(pair) for pair,_ in W}
 rows=[]
 for pair,y in W:
  p=pdata[pair]; im=inverse_matches(y,p); f=y%p['D'] in p['forward_cover']; i=y%p['D'] in p['inverse_cover']; assert i==bool(im)
  rows.append({'rung':list(pair),'witness':y,'D':p['D'],'Dprev':p['Dprev'],'rho':p['rho'],
               'forward_zone_I':f,'inverse_zone_I':i,'joined_zone_I':f or i,
               'joined_status':'Zone-I' if f or i else 'Zone-II','inverse_matches':im})
 # Existing record says all eight are forward Zone II.
 assert all(not r['forward_zone_I'] for r in rows)
 controls=[]
 for pair,p in pdata.items():
  planted=pow(p['Dprev'],-1,p['D'])
  pm=inverse_matches(planted,p); assert any(x['delta']==0 and x['epsilon']==1 and x['beta']==0 for x in pm)
  outside=None
  for y in range(1,args.random_scan_max+1,2):
   if math.gcd(y,p['D'])==1 and y not in p['forward_cover'] and y not in p['inverse_cover']:
    outside=y; break
  # A saturated joined zone would itself be recorded rather than silently weakening the control.
  controls.append({'rung':list(pair),'planted_inverse_anchor':planted,'planted_distance_zero':True,
                   'outside_scan_bound':args.random_scan_max,'outside_joined_unit':outside,
                   'outside_found':outside is not None})
 out={'status':'PASS','arithmetic':'exact Python integers','finite_domain':{'witnesses':8,'rungs':5,'random_scan_max':args.random_scan_max},
      'rungs':{str(pair):{'rho':p['rho'],'forward_anchor_count':len(p['forward_anchors']),
                          'inverse_anchor_count':len(p['inverse_anchors']),
                          'forward_cover_count':len(p['forward_cover']),'inverse_cover_count':len(p['inverse_cover']),
                          'mediant_translate':p['translated']} for pair,p in pdata.items()},
      'witnesses':rows,'controls':controls,
      'summary':{'joined_zone_I':sum(r['joined_zone_I'] for r in rows),'joined_zone_II':sum(not r['joined_zone_I'] for r in rows)}}
 args.output.write_text(json.dumps(out,indent=2)+'\n')
 print('JOINED-ZONE PROBE PASS')
 for r in rows: print(tuple(r['rung']),r['witness'],r['joined_status'],'inverse_matches',len(r['inverse_matches']))
 print('summary',out['summary'],'controls outside_found',[c['outside_found'] for c in controls])
 print('wrote',args.output)
if __name__=='__main__': main()
