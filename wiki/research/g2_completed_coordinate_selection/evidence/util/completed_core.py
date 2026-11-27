"""Exact ordinary paths, native controls, and finite paired-tail identities."""

from fractions import Fraction as Q
import json

SOURCES = (27, 59718906902231428199135911, 7, 263259, 247131,
           10459, 77671, 94959, 673539, 13302178496118787,
           23880117755314179, 22290340812423163, 43687)


def need(p, msg):
    if not p:
        raise RuntimeError(msg)


def step(x, q=3, eps=1):
    return (q*x+eps)//2 if x % 2 else x//2


def path(n, q=3, eps=1, limit=20000):
    xs = [n]
    seen = {n: 0}
    for t in range(1, limit+1):
        x = step(xs[-1], q, eps)
        xs.append(x)
        if x in seen:
            return xs, (seen[x], t)
        seen[x] = t
    raise RuntimeError(f"no repeat inside finite guard: {(n,q,eps)}")


def extend(xs, T, q=3, eps=1):
    xs = xs.copy()
    while len(xs) <= T:
        xs.append(step(xs[-1], q, eps))
    return xs


def v2(x):
    need(x > 0, 'positive v2 input')
    return (x & -x).bit_length()-1


def depths(xs, cycle):
    # Full future, using two copies of the first observed cycle.  Every later
    # occurrence of a cycle state has a strictly smaller penalized score.
    a, b = cycle
    n = b + (b-a)
    z = extend(xs, n)
    D = []
    for t in range(b):
        D.append(max(3*v2(z[s]+1)-2*(s-t) for s in range(t, n+1)))
    return D


def counts(xs, q):
    O = [0]
    for x in xs[:-1]:
        O.append(O[-1]+(x & 1))
    P = [Q(q**o, 2**t) for t, o in enumerate(O)]
    return O, P


def record(n, c, d=0, q=3, eps=1, outdir=None):
    m = (n-c)//2
    need(n-c == 2*m and 0 < m < n, 'original payment')
    x, cx = path(n, q, eps)
    y, cy = path(m, q, eps)
    dn = next((t for t,z in enumerate(x) if t and z<n), None)
    dm = next((t for t,z in enumerate(y) if t and z<m), None)
    T = max(cx[1], cy[1])
    x, y = extend(x,T,q,eps), extend(y,T,q,eps)
    On,Pn = counts(x,q)
    Om,Pm = counts(y,q)
    phi = Q(-eps,q-2)
    a0 = Q(1,2*q**d) if d>=0 else Q(q**(-d),2)
    Ln = [(z-phi)/p for z,p in zip(x,Pn)]
    Lm = [(z-phi)/p for z,p in zip(y,Pm)]
    b = [Pm[t]*(Lm[t]-a0*Ln[t]) for t in range(T+1)]
    signed = [Q(0)]
    for t in range(T):
        ex, ey = int(x[t]%2==0), int(y[t]%2==0)
        need(Ln[t+1]-Ln[t] == -phi*ex/Pn[t], 'input increment')
        need(Lm[t+1]-Lm[t] == -phi*ey/Pm[t], 'output increment')
        signed.append(signed[-1]+phi*(ey/Pm[t]-a0*ex/Pn[t]))
    stop = min(z for z in (dn,dm,cx[1],cy[1]) if z is not None)
    horizons = sorted({stop, cx[1],cy[1], T} | {z for z in (dn,dm) if z})
    rows=[]
    for h in horizons:
        for t in range(h+1):
            S = Pm[t]*(signed[h]-signed[t])
            terminal = Pm[t]/Pm[h]*b[h]
            need(S+terminal == b[t], 'finite identity including terminal')
            if t==0:
                rows.append(dict(T=h,S=str(S),terminal=str(terminal),
                                 amplification=str(1/Pm[h]),b0=str(b[0]),
                                 x=x[h],y=y[h],k=Om[h]-On[h]))
    if outdir is not None:
        outdir.mkdir(parents=True, exist_ok=True)
        with (outdir / f'pair_{n}_{c}_{q}_{eps}.jsonl').open('w') as f:
            for t in range(T+1):
                f.write(json.dumps(dict(q=q,eps=eps,t=t,x=x[t],y=y[t],parity_x=x[t]&1,
                    parity_y=y[t]&1,On=On[t],Om=Om[t],Pn=str(Pn[t]),Pm=str(Pm[t]),
                    Ln=str(Ln[t]),Lm=str(Lm[t]),b=str(b[t]),c=x[t]-2*y[t],
                    price=n-m,original_min_compatible=(dn is None or t<dn),
                    before_both_descents=t<stop))+ '\n')
    # The repaired small-charge test is stopped BEFORE an output contraction
    # can be iterated.  Actual positive cancellation, not a triangle inequality.
    Tsmall = max(0,stop-1)
    charge = signed[Tsmall]
    Hx=sum((1/Pn[s] for s in range(Tsmall) if x[s]%2==0),Q(0))
    Hy=sum((1/Pm[s] for s in range(Tsmall) if y[s]%2==0),Q(0))
    out=dict(q=q,eps=eps,n=n,m=m,c=c,d=d,dn=dn,dm=dm,cycle_x=cx,cycle_y=cy,
             survival_end=stop,small_T=Tsmall,small_charge=str(charge),
             Hx=str(Hx),Hy=str(Hy),horizons=rows)
    if q==3 and eps==1:
        out['D_n']=depths(x,cx)[0]
        out['D_m']=depths(y,cy)[0]
    return out


def finite_cone_repair():
    """A first-entrance cone: before either original descends, is the signed
    sum at d=0 return clocks still in [b0-1,b0+1]?  This would provide a
    candidate-preserving local induction.  It is tested, not assumed.
    """
    failures=[]
    for n in SOURCES:
        for c in (1,3,5):
            if n<=c: continue
            m=(n-c)//2
            x,cx=path(n);y,cy=path(m)
            dn=next(t for t,z in enumerate(x) if t and z<n)
            dm=next((t for t,z in enumerate(y) if t and z<m),cy[1])
            T=min(dn,dm)
            x=extend(x,T);y=extend(y,T)
            On,Pn=counts(x,3);Om,Pm=counts(y,3)
            S=Q(0); b0=Q(1-c,2)
            for t in range(T):
                if t and Om[t]==On[t]:
                    b=Q(y[t]+1)-Q(x[t]+1,2)
                    if abs(b-b0)>1:
                        failures.append(dict(n=n,c=c,m=m,t=t,x=x[t],y=y[t],
                            On=On[t],Om=Om[t],b0=str(b0),b=str(b),
                            S=str(S),terminal=str(b/Pm[t]),dn=dn,dm=dm,
                            word_x=''.join(str(z&1) for z in x[:t]),
                            word_y=''.join(str(z&1) for z in y[:t])))
                        break
                S += (Q(1,2)/Pn[t] if x[t]%2==0 else 0) - (1/Pm[t] if y[t]%2==0 else 0)
    need(bool(failures),'first-entrance cone must have retained falsifiers')
    return failures


def polynomial_tape_test(T=768, K=16):
    # A_t is the least a with K^2*3^a >= 2^t*(t+K)^2, so
    # (1+t/K)^2 <= P_t < 3(1+t/K)^2, and each increment is a bit.
    A=[];a=0
    for t in range(2*T+1):
        while K*K*3**a < 2**t*(t+K)**2: a+=1
        A.append(a)
    bits=[A[t+1]-A[t] for t in range(2*T)]
    need(set(bits)<={0,1},'literal formal bits')
    text=''.join(map(str,bits))
    need('00' not in text and '111111' not in text,'formal run bounds')
    P=[Q(3**a,2**t) for t,a in enumerate(A)]
    results=[]
    for t in (24,48,96,192,384,768):
        lower=sum((P[t]/P[s] for s in range(t,2*t) if not bits[s]),Q(0))
        # One zero in every six positions and P_t/P_s >= 1/12 on [t,2t).
        need(lower >= Q(t//6,12), 'formal scaled-tail lower bound')
        results.append(dict(t=t,even_count=sum(1 for s in range(t,2*t) if not bits[s]),
                            H_lower=str(lower),b_upper=str(-lower/2),
                            elementary_lower=str(Q(t//6,12))))
    return results
