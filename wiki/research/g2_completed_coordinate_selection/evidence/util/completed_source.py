"""Exact retained first tests; formal and ordinary domains are separate."""

from fractions import Fraction as Q

from completed_core import need, path, step, counts, depths, extend, v2, SOURCES

GE = 59718906902231428199135911


def rational_step(z, q, eps):
    need(z.denominator % 2 == 1, 'odd-denominator shadow')
    return (q*z+eps)/2 if z.numerator % 2 else z/2


def shadow_window(x, y, c, q=3, eps=1, infinite_guard=12):
    need(x == 2*y+c, 'actual local half-offset')
    w = (q-2)*y+eps
    r = v2(abs(w)) if w else None
    R = r+1 if r is not None else infinite_guard
    z = Q(c)-Q(2*eps,q-2)
    xx, yy, zz, pp = [x], [y], [z], [Q(1)]
    for s in range(R):
        need((xx[-1]&1) == (zz[-1].numerator&1), 'source-shadow parity')
        if s < R-1 or r is None:
            need(yy[-1]&1, 'complete native output odd run')
        pp.append(pp[-1]*Q(q if xx[-1]&1 else 1,2))
        xx.append(step(xx[-1],q,eps))
        yy.append(step(yy[-1],q,eps))
        zz.append(rational_step(zz[-1],q,eps))
        need(Q(xx[-1]) == pp[-1]*(x-z)+zz[-1], 'exact source-shadow lift')
    if r is not None:
        need(yy[r]%2 == 0, 'first even after native odd run')
        delta=Q(x)-z
        need(delta.numerator % 2**(r+1) == 0 and delta.numerator % 2**(r+2) != 0,
             'exact source-shadow binary congruence')
    return dict(c=c,q=q,eps=eps,x=x,y=y,r=r,R=R,shadow=str(z),
                source=xx,output=yy,shadow_path=list(map(str,zz)),
                P=list(map(str,pp)))


def actual_shadow_checks():
    rows=[]
    for n in SOURCES:
        for c0 in (1,3,5):
            if n<=c0:
                continue
            m=(n-c0)//2
            xs,cx=path(n);ys,cy=path(m)
            dn=next(t for t,z in enumerate(xs) if t and z<n)
            ys=extend(ys,dn)
            for t in range(dn):
                c=xs[t]-2*ys[t]
                if c not in (1,3,5):
                    continue
                row=shadow_window(xs[t],ys[t],c)
                r=row['r'];R=row['R']
                row.update(n=n,m=m,original_c=c0,t=t,price=n-m,
                           first_source_descent=dn,
                           whole_window_above_original=(t+R<dn))
                # The window crossing a first descent is not a minimum-compatible
                # extension.  No result of that window is passed off as one.
                if t+R<dn:
                    for s,(z,p) in enumerate(zip(row['shadow_path'],row['P'])):
                        threshold=Q(row['shadow'])+(n-Q(z))/Q(p)
                        need(xs[t]>=threshold, 'paid original floor through window')
                if c==5 and r>=3:
                    need(row['source'][4]==Q(9*xs[t]+5,16), 'four-clock descent identity')
                    need(row['source'][4]<xs[t], 'strict current-source descent')
                if c==5 and r>=4:
                    j=(r-4)//2;s=5+2*j
                    p=Q(9,32)*Q(3,4)**j
                    need(Q(row['P'][s])==p and Q(row['shadow_path'][s])==1,
                         'long-run source price')
                    row['strong_floor_clock']=s
                    row['strong_floor_threshold']=str(3+(n-1)/p)
                    if t+s<dn:
                        need(xs[t]>=3+(n-1)/p, 'exponential source height payment')
                rows.append(row)
    return rows


def pullbacks():
    rows=[]
    for n in (27,GE):
        xs,cx=path(n);On,Pn=counts(xs,3);D=depths(xs,cx)
        dn=next(t for t,z in enumerate(xs) if t and z<n)
        for t in range(dn):
            if xs[t]%2==0 or D[t]!=3*v2(xs[t]+1) or D[t]>9:
                continue
            C=2**t*xs[t]-3**On[t]*n
            need(C>=0 and C.denominator==1,'exact retained input carry')
            for c in (1,3,5):
                local=(xs[t]-c)//2
                if local<=0:
                    continue
                # Pull the local target back along the *input's* past, retaining
                # its exact full numerator.  Nonintegral results are rejected.
                m=Q(2**t*local-C,3**On[t])
                need(m==Q(n,2)-Q(C+c*2**t,2*3**On[t]),'pullback formula')
                integral=m.denominator==1
                if integral:
                    need((int(m)-n)%2**t==0,'same-word parity cylinder')
                    if 0<m<n:
                        zz=int(m)
                        for s in range(t):
                            need(zz%2==xs[s]%2,'all intermediate pullback parities')
                            zz=step(zz)
                        need(zz==local,'paid literal pullback endpoint')
                if 2**t>=n:
                    need(not(integral and 0<m<n),'same-past original-price impossibility')
                rows.append(dict(n=n,t=t,x=xs[t],D=D[t],c=c,local_output=local,
                                 local_price=n-local,On=On[t],Pn=str(Pn[t]),C=C,
                                 original_pullback=str(m),integral=integral,
                                 paid=integral and 0<m<n,
                                 horizon_beyond_price=2**t>=n))
    return rows


def prefix_split_checks():
    rows=[]
    for n in (27,GE):
        for c in (1,3,5):
            m=(n-c)//2
            j=v2(n-m)
            x,y=n,m
            for t in range(j):
                need((x&1)==(y&1),'common-prefix congruence')
                x,y=step(x),step(y)
            need((x&1)!=(y&1),'first split at exact v2 original distance')
            rows.append(dict(n=n,m=m,c=c,first_parity_split=j,
                             x_at_split=x,y_at_split=y,original_price=n-m))
    return rows


def source_floor_bank():
    # Reuse the already tested 27 bank, and do not change its bound.
    n=27;xs,cx=path(n);Dx=depths(xs,cx)
    nfirst=next(t for t,z in enumerate(xs) if t and z<n)
    rows=[]
    for c in (1,3,5):
        m=(n-c)//2;ys,cy=path(m)
        row=shadow_window(n,m,c)
        need(all(x>=n for x in row['source']), 'initial source-floor admissibility')
        rows.append(dict(m=m,c=c,r=row['r'],shadow_window=row['source'],
                         complete_D=depths(ys,cy)[0],cycle=cy,
                         first_descent=next(t for t,z in enumerate(ys) if t and z<m)))
    all_bank=[(m,path(m)[1][1]) for m in range(1,n)]
    end=max(t for m,t in all_bank)
    need(end==17 and nfirst==59 and Dx[0]==9 and min(xs[:end+1])==n,
         'floor-compatible bank extinction')
    return dict(n=n,D_n=Dx[0],source_floor_horizon=end,source_state=xs[end],
                source_first_descent=nfirst,palette=rows,
                latest_bank_repeat=[(m,t) for m,t in all_bank if t==end])


def native_controls():
    rows=[]
    for q,eps,n,c in ((3,-1,5,1),(3,-1,17,3),(3,-1,7,-3),
                      (5,1,13,3),(5,1,17,1),(5,1,5,1)):
        m=(n-c)//2
        row=shadow_window(n,m,c,q,eps)
        xs,cx=path(n,q,eps);ys,cy=path(m,q,eps)
        row.update(n=n,m=m,original_price=n-m,source_cycle=cx,output_cycle=cy,
                   source_is_cycle_min=min(xs[cx[0]:cx[1]])==n)
        rows.append(row)
    # The signed-three minimum 5 and smaller fixed point 1 give c=3 and an
    # infinite odd output run.  The source shadow is exactly its minimum cycle,
    # so a false native-independent contraction law is rejected immediately.
    row=shadow_window(5,1,3,3,-1)
    need(row['r'] is None and row['source']==list(map(Q,row['shadow_path'])),
         'signed control infinite-run cycle shadow')
    need(min(row['source'])==5,'signed source cycle never below its minimum')
    row.update(n=5,m=1,original_price=4,source_cycle=path(5,3,-1)[1],
               output_cycle=path(1,3,-1)[1],source_is_cycle_min=True)
    rows.append(row)
    return rows
