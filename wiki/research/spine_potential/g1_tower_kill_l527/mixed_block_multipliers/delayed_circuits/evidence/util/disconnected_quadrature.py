"""Exploratory full old-weight log price for verified disconnected circuits.

The Bessel reduction is exact; the finite quadrature and order truncation
are NOT certified. Source1934 is excluded because it has extra old relations.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from scipy.special import j0,jv,k1
from numpy.polynomial.legendre import leggauss
p=argparse.ArgumentParser();p.add_argument('--angular',type=int,default=256);p.add_argument('--radial',type=int,default=256);p.add_argument('--orders',type=int,default=96);p.add_argument('--tail',type=float,default=28);args=p.parse_args()
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import heads, depth, matrix, F
rows=[];out=[]
for n,j in [(934,12),(2386,9),(6362,9)]:
 hs=[{'t':t,'v':v,'depth':depth(v)} for t,v in heads(n,100)]
 new=j+2;end=new+1
 while hs[end]['depth']==0:end+=1
 def ranks(k):
  mat=matrix([(1,F(3,2))]+[(h['t'],F(h['v'],n+1)) for h in hs[1:k]])
  return {'rank':mat.rank(),'columns':mat.cols}
 rows.append({'n':n,'j':j,'heads':hs,'new_head':new,'new_count':end,
              'r':hs[new]['t']-hs[2]['t']-hs[j]['t'],
              'old_cut':hs[new]['t'],'new_cut':hs[end]['t'],
              'old_rank':ranks(new),'full_rank':ranks(end)})
angles=2*np.pi*(np.arange(args.angular)+0.3141592653589793)/args.angular
w=np.exp(1j*angles);orders=np.arange(1,args.orders+1)[:,None]
g,wg=leggauss(args.radial);ts=(g+1)*args.tail/2;wg=wg*args.tail/2
for row in rows:
 if row['old_rank']['rank']!=row['old_rank']['columns']:continue
 hs=row['heads'];new=row['new_head'];j=row['j'];r=row['r'];end=row['new_count']
 if row['full_rank']['rank']!=end-1:raise ValueError('unexpected old phase dependence')
 polys=[1-w**(h['depth']+1) for h in hs[:end]]
 polys[new]=w**r*polys[new]
 sizes=np.array(list(map(abs,polys)))
 phase=np.angle(polys[0]*polys[new]*np.conj(polys[2]*polys[j]))
 cs=np.cos(orders*phase[None,:]); others=[k for k in range(new) if k not in (0,2,j)]
 totals=np.zeros(3);start=time.monotonic()
 for t,weight in zip(ts,wg):
  jzeros=j0(t*sizes)
  old=np.prod(jzeros[:new],axis=0)
  extra=np.prod(jzeros[new+1:end],axis=0)
  background=np.prod(jzeros[others],axis=0)*extra
  moment=np.ones((args.orders,args.angular))
  for k in (0,2,j,new):moment*=jv(orders,t*sizes[k][None,:])
  circuit=(moment*cs).sum(axis=0)
  oldmass=np.mean(1-old)
  baseline=np.mean(old*(1-jzeros[new]*extra))
  credit=-2*np.mean(background*circuit)
  totals+=2*weight*k1(t)*np.array([oldmass,baseline,credit])
 out.append({'n':row['n'],'old_cut':row['old_cut'],'new_cut':row['new_cut'],'r':r,'new_depth':hs[new]['depth'],'old_mass':float(totals[0]),'baseline':float(totals[1]),'signed_credit':float(totals[2]),'complete_increment':float(totals[1]+totals[2]),'seconds':time.monotonic()-start})
print(json.dumps({'certified':False,**vars(args),'rows':out},indent=2))
