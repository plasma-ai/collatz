"""Exact source-cost enclosures for native_cost.cpp's bounded census.

The max cost is sum_s N_s max F_s. The quadratic cost is
sum_s sqrt(N_s sum_{x in s} F(x)^2), an independently normalized
majorant. No sampled multiplicity or fitted transition is used.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

OUT=Path(__file__).resolve().parents[1]/'output'
from source_norm import EPS, model, need, root

def check(path):
    for p in range(81):
        need((((EPS+1)**2*3**p)//EPS**2).bit_length()==(3**p).bit_length(),
             'epsilon does not change a tested power threshold')
    q=[F(0),F(0)];c=[F(0),F(0)];ref=[F(0),F(0)]
    for line in path.read_text().splitlines():
        v=line.split('\t');tag=v[0];z=list(map(int,v[1:]))
        if tag=='meta':
            h,ell,m,N,n0,n1,cells,pcells=z
        elif tag in ('native','max'):
            p,a,n=z;l,u=root(F(3**p,2**a));acc=q if tag=='native' else c
            acc[0]+=n*l;acc[1]+=n*u
        elif tag=='reference':
            t,A,H,n=z;l,u=model(t,A,H,3)
            ref[0]+=n*l;ref[1]+=n*u
        elif tag=='quadratic':
            l,u,den=z;c2=[F(l,den),F(u,den)]
        else:
            raise ValueError(tag)
    need(N==n0+n1 and 0<=pcells<=cells<=N,'complete census population bookkeeping')
    budget=F(6,5)*(1<<(h-1))*F(29,30)**(2*h)
    def residual(acc):
        return dict(lower=str((acc[0]-ref[1])/budget),upper=str((acc[1]-ref[0])/budget),
                    display=[float((acc[0]-ref[1])/budget),float((acc[1]-ref[0])/budget)])
    need(q[0]<=c2[1] and c2[0]<=c[1],'both majorants ordered within enclosures')
    out=dict(h=h,ell=ell,m=m,admitted=N,families=[n0,n1],cells=cells,positive_cells=pcells,
             native_bounds=list(map(str,q)),max_bounds=list(map(str,c)),quadratic_bounds=list(map(str,c2)),
             reference_bounds=list(map(str,ref)),budget=str(budget),
             native=residual(q),maximum=residual(c),quadratic=residual(c2))
    if h==22 and ell==4 and m==8:
        previous=json.loads((OUT/'source_norm_boundary.json').read_text())[0]
        need(N==previous['admitted'],'independent census admitted population')
        need(cells==previous['partitions'][1]['states'],'independent native partition count')
        need(q==list(map(F,[previous['native_lower'],previous['native_upper']])),'native radical histograms')
        need(ref==list(map(F,[previous['reference_lower'],previous['reference_upper']])),'conditional reference')
        need(c[1]==F(previous['partitions'][1]['upper_cost']),'maximum source cost')
    if h==28 and ell==4 and m==8:
        need((N,n0,n1,cells,pcells)==(10281171,3353206,6927965,3828442,1137854),
             'complete h28 finer-partition population')
        need(c[0]-ref[1]>F(101,100)*budget,'exact finer maximum-cost failure')
        need(c[0]-ref[1]>F('1.0106230731107887')*budget,'displayed strict maximum-cost excess')
        need(c[0]==F(559627344037229456645463627,18446744073709551616),
             'retained exact lower maximum cost')
        need(q[1]-ref[0]<F(134,1000000)*budget,'native cost is not the failed majorant')
        need(c2[1]-ref[0]<F(193,1000)*budget,'quadratic finite repair')
    if ell==4 and m==8 and h in (20,22,24,26,28):
        limits={20:('-0.001491',None,'-0.018796'),
                22:('0.062879','0.020432','-0.002573'),
                24:('0.228019','0.066887','-0.001926'),
                26:('0.337527','0.089121','-0.000360'),
                28:(None,'0.192233','0.000134')}
        for acc,limit in zip((c,c2,q),limits[h]):
            if limit is not None:
                need(acc[1]-ref[0]<F(limit)*budget,'displayed exact finite cost bound')
    path.with_suffix('.json').write_text(json.dumps(out,indent=2))
    print(json.dumps({k:out[k] for k in ['h','admitted','cells','positive_cells']}
        |{k:out[k]['display'] for k in ['native','maximum','quadratic']}))
    return out

if __name__=='__main__':
    for arg in sys.argv[1:]:
        check(Path(arg))
