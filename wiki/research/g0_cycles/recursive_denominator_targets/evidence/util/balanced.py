"""First tests for balanced forcing fibers and complete resonant-group maps."""
from collections import Counter
from math import gcd,lcm
from .literal import N,D,F,cell,decode,require,rank


def src(runs): return sum(((1,1)+(2,)*n for n in runs),())
def comps(n):
    for k in range(1,n+1):yield from cell(k,n)
def denpart(q):
    for p in (2,3):
        while q%p==0:q//=p
    return q
def adm(al,be,p=5):
    gam=lcm(al.denominator,be.denominator)
    aa,bb=int(gam*al),int(gam*be)
    if gam%p:return 'full'
    if aa%p:return (-bb*pow(aa,-1,p))%p
    return 'none' if bb%p else 'undetermined'

def cores():
    zs=[(1,3),(1,3,2),(1,2,3,2)]
    rows=[]
    for z in zs:
        dz=D(z);nz=N(z);lam=F(nz+dz,2*dz);mu=lam-1
        for rs in ((1,),(2,),(3,),(1,2,3),(3,1,4,2)):
            for ms in ((1,)*len(rs),tuple(range(1,len(rs)+1))):
                w=sum(((1,)*r+(2,)*(len(z)*m) for r,m in zip(rs,ms)),())
                t=sum(((1,)*r+z*m for r,m in zip(rs,ms)),())
                require(N(t)==lam*N(w)+mu*D(w),'whole balanced substitution')
                require((len(t),sum(t))==(len(w),sum(w)),'same original cell')
                require(rank(t)<rank(w),'strict source primitive rank')
        q=F(nz,dz).denominator;start=int(q*F(nz,dz));states=[];x=start
        for e in z:
            states.append(x);num=3*x+q
            require(num%(2**e)==0 and (num//2**e)%2==1,'native exact valuations')
            x=num//2**e
        require(x==start,'balanced cycle closed')
        rows.append(dict(core=z,forcing=q,states=states,alpha=str(lam),beta=str(mu),admission5=adm(lam,mu)))
    return rows

def all_group_maps():
    u1,u2=src((4,)),src((1,3));n1,d1,n2,d2=N(u1),D(u1),N(u2),D(u2)
    det=n1*d2-n2*d1
    groups4=[(runs,src(runs)) for runs in comps(4)]
    groups8=[(runs,src(runs)) for runs in comps(8)]
    rows=[];seen=set();first_fail=Counter()
    for t1 in cell(len(u1),sum(u1)):
      nn1=N(t1)
      for t2 in cell(len(u2),sum(u2)):
        nn2=N(t2);al=F(nn1*d2-nn2*d1,det);be=F(n1*nn2-n2*nn1,det)
        if not al or (al,be) in seen:continue
        seen.add((al,be));imgs=[]
        for runs,u in groups4:
            t=decode(al*N(u)+be*D(u),len(u),sum(u))
            if t is None:
                first_fail[str(runs)]+=1;break
            imgs.append(t)
        else:
            fails8=None
            for runs,u in groups8:
                if decode(al*N(u)+be*D(u),len(u),sum(u)) is None:
                    fails8=runs;break
            rows.append(dict(alpha=str(al),beta=str(be),denominator=denpart(lcm(al.denominator,be.denominator)),admission5=adm(al,be),strict4=any(max(t)>2 for t in imgs),fails8=fails8,images4=imgs))
    return dict(seed_pairs=len(seen),determinant=det,first_fail=first_fail,survivors=rows)

def tail_compiler():
    """Exact finite prefix/suffix search around the 25-balanced cycle.

    Source 11 2^(4m+h); target R Z^m Q, |RQ|=h+2, sum(RQ)=2h+2.
    The two exponential coefficients prove each identity for all m>=0.
    """
    zs=[(1,2,3,2)[i:]+(1,2,3,2)[:i] for i in range(4)]
    rows=[];seen=set();counts=Counter()
    for h in (0,4):
      for rq in cell(h+2,2*h+2):
       for split in range(len(rq)+1):
        r,q=rq[:split],rq[split:]
        for z in zs:
            y=F(N(z),D(z));cp=2**sum(r)*(3**len(q)*y+N(q))
            cn=3**len(q)*(N(r)-2**sum(r)*y)
            lim=cp/(4*4**h);al=(9*lim+cn/3**h)/10;be=lim-al
            if not al or (al,be) in seen:continue
            seen.add((al,be))
            gam=lcm(al.denominator,be.denominator);dp=denpart(gam);ad=adm(al,be)
            counts[str((dp,ad))]+=1
            if ad in (0,2,3,4):
                for m in (0,1,2,5,13):
                    w=(1,1)+(2,)*(4*m+h);t=r+z*m+q
                    require(N(t)==al*N(w)+be*D(w),'compiled exact family')
                    if m:require(max(t)>2 and (len(t),sum(t))==(len(w),sum(w)),'literal strict family')
                rows.append(dict(h=h,R=r,Z=z,Q=q,alpha=str(al),beta=str(be),denominator=dp,admission5=ad,limit=str(lim)))
    chosen={}
    for row in rows:chosen.setdefault(str(row['admission5']),row)
    return dict(counts=counts,wrong_class_families=len(rows),examples=chosen,all_wrong_class=rows)

def probe_tail_families(families):
    """Re-run phase and full-source admission tests; no cached output is used."""
    lifts=Counter();phases=Counter();literal=admitted=0
    residual=src((1,2,3,3,4,3,4));g=gcd(N(residual),D(residual))
    for row in families:
        al,be=F(row['alpha']),F(row['beta']);gam=lcm(al.denominator,be.denominator)
        lifts[-int(gam*be)*pow(int(gam*al),-1,25)%25]+=1
        covered=[]
        for c in range(4):
            if all(decode(al*N(src((n,)))+be*D(src((n,))),n+2,2*n+2) is not None for n in range(16+c,36,4)):covered.append(c)
        phases[str(covered)]+=1
        for j in range(len(residual)):
            w=residual[j:]+residual[:j]
            t=decode(al*N(w)+be*D(w),len(w),sum(w))
            if t is not None:literal+=1;admitted+=N(t)%g==0
    require(set(lifts)=={4,9,14,19,24},'all five lifts of the wrong mod-five class')
    return dict(lifts=lifts,phases=phases,residual=residual,residual_gcd=g,literal_outputs=literal,admitted_outputs=admitted)
