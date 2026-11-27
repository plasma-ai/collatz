from pathlib import Path
import json
from math import gcd
HERE = Path(__file__).resolve().parents[1] / "output"

def require(c,m):
    if not c: raise RuntimeError(m)
def v(n,p):
    require(n>0,'positive valuation')
    r=0
    while n%p==0:n//=p;r+=1
    return r

def T(n,a=3,c=1): return n//2 if n%2==0 else (a*n+c)//2

def kappa(a):
    e=v(a,3);return 2**e*(a//3**e)
def rho(n): return kappa(n//(n&-n)+1)
def trace(n,cap=20000):
    out=[n]
    for t in range(cap):
        if n==1:return out
        n=T(n);out.append(n)
    raise RuntimeError(('censored',out[0],cap))
def words(xs):return ''.join('O' if x%2 else 'E' for x in xs[:-1])
def affine(word):
    a,b,d=1,0,1
    for c in word:
        if c=='O':a*=3;b=3*b+d
        d*=2
    return a,b,d

def analyze(R,mode):
    i=v(R,2);w=R//2**i;U=3**i*w
    require(R%3!=0,'canonical')
    q=R//(2 if mode=='half' else 4)
    x=U-1;z=U//(3 if mode=='half' else 9)-1
    upper_seed=lower_seed=0
    if mode=='quarter':
        require(i>=3 and U%64==11,'quarter guard')
        ux=trace(x);lz=trace(z)
        x,z=ux[6],lz[6];upper_seed=lower_seed=6
        require(x==3*z-1,'quarter seed')
    else:require(x==3*z+2,'half seed')
    lower=trace(z);tau=len(lower)-1
    upper=[x]
    for t in range(tau):upper.append(T(upper[-1]))
    V,W=words(upper),words(lower)
    av,bv,dv=affine(V);aw,bw,dw=affine(W)
    require(dv==dw==2**tau and aw*z+bw==dw,'first hit affine')
    lam,delta=(3,2) if mode=='half' else (3,-1)
    require(dw*aw*upper[-1]==av*(lam*(dw-bw)+delta*aw)+aw*bv,'terminal identity')
    donor=trace(q-1)+[2]
    ds=set(donor)
    upper_full=trace(U-1)
    forward=next((t for t,n in enumerate(upper_full) if rho(n)<R),None)
    direct=next((t for t,n in enumerate(upper_full) if (kk:=kappa(n+1))%2==0 and kk<R),None)
    meeting=next((t for t,n in enumerate(upper_full) if n in ds),None)
    deadline=upper_seed+tau
    before=min(x for x in [forward,direct,meeting] if x is not None)
    return {'R':R,'i':i,'w':w,'mode':mode,'q':q,'seed_upper':x,'seed_lower':z,'seed_clock':upper_seed,'deadline':deadline,'tau':tau,'terminal':upper[-1],'terminal_rho':rho(upper[-1]),'forward_clock':forward,'direct_clock':direct,'companion_meeting_clock':meeting,'checked_clause_residual_at_deadline':before>deadline,'W':W,'V':V}

def main():
    rows=[]
    for i in range(2,13):
        for w in range(1,256,2):
            if w%3==0:continue
            R=2**i*w
            rows.append(analyze(R,'half'))
            if i>=3 and 3**i*w%64==11:rows.append(analyze(R,'quarter'))
    fixtures=[]
    for R in [4,32896,494130268160,834146339962880]:
        fixtures.append(analyze(R,'half'))
        i=v(R,2);U=3**i*(R//2**i)
        if i>=3 and U%64==11:fixtures.append(analyze(R,'quarter'))
    unpaid=[r for r in rows if r['checked_clause_residual_at_deadline']]
    require(T(T(10,3,-1),3,-1)==7 and T(T(4,3,-1),3,-1)==1,'minus terminal control')
    # Canonical i=1 entry, independently checked on a finite calibration.
    for w in range(1,1000,2):
        if w%3==0:continue
        R=2*w;y=T(T(R-1))
        require(y==(3*w-1)//2,'i1 entry')
        if R>2:require(rho(y)<R,'i1 payment')
    data={'rows':rows,'fixtures':fixtures,'qualification':'Residual means only forward normalization, direct odd-only source and the fixed companion have not paid. It is not an all-smaller-source exclusion.','summary':{'rows':len(rows),'checked_clause_residuals':len(unpaid),'half_residuals':sum(r['mode']=='half' for r in unpaid),'quarter_residuals':sum(r['mode']=='quarter' for r in unpaid)}}
    (HERE/'terminal_panel.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data['summary']))
    print('fixtures',json.dumps([{k:v for k,v in r.items() if k not in ('W','V')} for r in fixtures]))
    print('first unpaid',json.dumps([{k:v for k,v in r.items() if k not in ('W','V')} for r in sorted(unpaid,key=lambda r:r['R'])[:12]]))
if __name__=='__main__':main()
