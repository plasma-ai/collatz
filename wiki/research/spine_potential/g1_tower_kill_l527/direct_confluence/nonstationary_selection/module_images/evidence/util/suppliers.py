"""Prefix-only positive images and independent checks of retained coefficients."""
import math, time
from flint import fmpq, fmpq_poly, fmpz_mat
from core import S, H, A
from modules import weighted, module_contacts
import json
def build(cs,n,N,m=3):
    started=time.monotonic();F=fmpq_poly(cs);w=fmpq(2,m)
    pairs=H.contacts(F,n,N)
    weights=[(1<<(n+j))*m**(n-j) for j in range(n+1)];weights+=weights[:-1]
    def image(U):
        values=[m**n*p(w) for p in U]
        S.require(all(v.denominator==1 for v in values),'all original odd denominators cleared')
        return tuple(int(v) for v in values)
    def embedding(U):
        return [x*wt for x,wt in zip(H.rows([U],n)[0],weights)]+[m**n*x for x in image(U)]
    bs=fmpz_mat([embedding(U) for U in pairs]).lll()
    nz=[(k,A.valuation(c,2)) for k,c in enumerate(cs) if c]
    S.require(all(nz[i+1][1]>nz[i][1] for i in range(len(nz)-1)), 'literal binary source orders increase')
    def kap(p):return next(k+e for k,e in nz if k>=p)
    candidates=[];all_images=[]
    for i in range(bs.nrows()):
        row=[int(bs[i,j]) for j in range(bs.ncols())]
        S.require(all(x%wt==0 for x,wt in zip(row[:-2],weights)),'all weighted coefficients decode integrally')
        co=[x//wt for x,wt in zip(row[:-2],weights)];U=H.pair(co,n);H.contact(U,F,n,N)
        aa,bb=image(U);S.require(row[-2:]==[m**n*aa,m**n*bb],'entire original image retained')
        all_images.append([aa,bb]);g=math.gcd(aa,bb)
        if not g or aa*bb<0:continue
        a,b=aa//g,bb//g
        if a+b<0:a,b=-a,-b
        S.require(a>=0 and b>=0 and a+b>0 and math.gcd(a,b)==1,'primitive positive affine image')
        t=min(j+A.valuation(co[j],2)+kap(N-j) for j in range(n+1) if co[j])
        guaranteed=t-A.valuation(g,2)-(a+b).bit_length()
        candidates.append(dict(row=i,coefficients=co,primitive_image=[a,b],
                               complete_image_content=g,raw_value_lower=t,
                               guaranteed_margin=guaranteed))
    best=max(candidates,key=lambda x:x['guaranteed_margin']) if candidates else None
    return dict(n=n,N=N,m=m,rank=len(pairs),positive_candidates=len(candidates),
                best=best,all_images=all_images,seconds=time.monotonic()-started)
def measured_rows(name,cs,root,bits,n,N,module=False):
    started=time.monotonic();F=fmpq_poly(cs)
    pairs=module_contacts(F,n,N,verify_direct=False) if module else H.contacts(F,n,N)
    full=fmpz_mat([weighted(U,n) for U in pairs]).lll()
    weights=[(1<<(n+j))*3**(n-j) for j in range(n+1)];weights+=weights[:-1]
    records=[];winners=[]
    for i in range(full.nrows()):
        row=[int(full[i,j]) for j in range(full.ncols())]
        S.require(all(x%wt==0 for x,wt in zip(row[:-2],weights)),'full original weighted coefficients')
        co=[x//wt for x,wt in zip(row[:-2],weights)];U=H.pair(co,n)
        H.contact(U,F,n,N);aa,bb=H.image(U,n)
        S.require(row[-2:]==[3**n*aa,3**n*bb],'full original image')
        g=math.gcd(aa,bb)
        if not g:
            records.append(dict(row=i,image_zero=True));continue
        a,b=aa//g,bb//g
        positive=a*b>=0
        if a+b<0:a,b=-a,-b
        v=(a*root+b)%(1<<bits)
        vv=A.valuation(v,2) if v else None
        margin=vv-(abs(a)+abs(b)).bit_length() if vv is not None else None
        record=dict(row=i,positive=positive,primitive_value_v2=vv,margin=margin,
                    primitive_height_bits=(abs(a)+abs(b)).bit_length(),
                    image_content_bits=g.bit_length(),image_content_v2=A.valuation(g,2),
                    weighted_norm_bits=H.floor_log2(fmpq(H.dot(row,row),9**n))//2)
        if positive and vv is not None:
            winners.append((margin,record,co,[a,b]))
        records.append(record)
    best=max(winners,key=lambda x:x[0]) if winners else None
    out=dict(name=name,n=n,N=N,rank=len(pairs),rows=records,
             best_positive_margin=best[0] if best else None,
             best_positive_row=best[1]['row'] if best else None,
             best_coefficients=best[2] if best else None,
             best_primitive_image=best[3] if best else None,seconds=time.monotonic()-started)
    if name=='C28' and best:S.require(best[0]<=4,'positive ordinary integer consumer')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','best_coefficients','best_primitive_image')}),flush=True)
    return out
