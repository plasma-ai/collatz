"""Exact retained first tests; formal and ordinary domains are separate."""

from fractions import Fraction as Q
from completed_core import need, path, step, counts, depths, extend



def affine(w):
    A=0; C=0
    for t,b in enumerate(w):
        if b=='1':
            C=3*C+2**t
            A+=1
    return A,C,Q(3**A,2**len(w))


def cancelled_unbounded_tails(J=512,K=32):
    # Fixed-offset-five identities: A expands, B contracts.  Greedy scheduling
    # keeps the product within fixed factors of a quadratic block-clock target.
    blocks=(('110','110'),('11000101101101110','11111110011000010'))
    data=[]
    for u,v in blocks:
        Au,Cu,Pu=affine(u);Av,Cv,Pv=affine(v)
        need(Au==Av and len(u)==len(v) and Pu==Pv,'equal block slopes')
        need(2*Cv==Cu+5*(3**Au-2**len(u)),'fixed-offset-five identity')
        data.append((u,v,Pu,Cu,Cv))
    P=[Q(1)]; xs=[Q(27)];ys=[Q(11)];clocks=[0];which=[]
    for j in range(2*J):
        Gnext=Q((j+1+K)**2,K*K)
        idx=0 if P[j]<Gnext else 1
        u,v,p,Cu,Cv=data[idx]
        which.append(idx)
        P.append(P[j]*p)
        xs.append(p*xs[j]+Q(Cu,2**len(u)))
        ys.append(p*ys[j]+Q(Cv,2**len(v)))
        clocks.append(clocks[-1]+len(u))
        need(xs[-1]-2*ys[-1]==5,'formal affine equality')
        G=Gnext
        need(data[1][2]*G <= P[-1] <= data[0][2]*G,'quadratic invariant')
    uall=''.join(data[i][0] for i in which)
    vall=''.join(data[i][1] for i in which)
    need('1111' not in uall and '11111111' not in vall,'uniform formal depth')
    def block_deposit(w):
        p=Q(1);H=Q(0)
        for bit in w:
            if bit=='0': H+=1/p
            p*=Q(3 if bit=='1' else 1,2)
        return H
    deposits=[(block_deposit(u),block_deposit(v)) for u,v,_,_,_ in data]
    rows=[]
    for j in (32,64,128,256,512):
        Hx=sum((P[j]/P[k]*deposits[which[k]][0] for k in range(j,2*j)),Q(0))
        Hy=sum((P[j]/P[k]*deposits[which[k]][1] for k in range(j,2*j)),Q(0))
        # Exact finite identity at boundaries, with b=-2 and terminal retained.
        S=Hx/2-Hy
        terminal=-2*P[j]/P[2*j]
        need(S+terminal==-2,'signed boundary cancellation')
        # In every block there is at least one even deposit >= 4/9.
        lower=Q(4,9)*data[1][2]/(4*data[0][2])*j
        need(Hx>=lower and Hy>=lower,'linear individual-tail lower bound')
        rows.append(dict(j=j,t=clocks[j],Hx_lower=str(Hx),Hy_lower=str(Hy),
                         elementary_lower=str(lower),S=str(S),terminal=str(terminal)))
    return rows


def formal_count_drift():
    u='110';v='1110'
    Au,Cu,Pu=affine(u);Av,Cv,Pv=affine(v)
    ku=Q(Cu,3**Au-2**len(u));kv=Q(Cv,3**Av-2**len(v))
    n=Q(27);m=(n+ku)/2-kv
    need(ku==5 and kv==Q(19,11) and m==Q(157,11),'periodic completions')
    need(m>0 and m<n and m+kv==(n+ku)/2,'formal coordinate match')
    k=[sum(int(v[i%4]) for i in range(t))-sum(int(u[i%3]) for i in range(t))
       for t in range(121)]
    need(all(k[t+12]==k[t]+1 for t in range(109)),'linear count drift')
    return dict(formal_n=str(n),formal_m=str(m),kappa_n=str(ku),kappa_m=str(kv),
                k0_clocks=[t for t in range(121) if k[t]==0],k120=k[-1])


def selection_test():
    n=27
    x,cx=path(n); dn=next(t for t,z in enumerate(x) if t and z<n)
    bank=[]
    for m in range(1,n):
        y,cy=path(m)
        bank.append(dict(m=m,first_cycle_entry=cy[0],first_repeat=cy[1]))
    extinction=max(r['first_repeat'] for r in bank)
    need(extinction<dn,'finite bank extinction before source descent')
    # The source has an exact full envelope, so this is more than a truncated
    # low-depth example, but the source still converges and is not a minimum.
    D=depths(x,cx)[0]
    small=[]
    for m in (11,12,13):
        y,_=path(m); y=extend(y,3)
        On,Pn=counts(x[:4],3);Om,Pm=counts(y[:4],3)
        Delta=Q(y[3]+1)/Pm[3]-Q(x[3]+1,2)/Pn[3]
        small.append(dict(m=m,x3=x[3],y3=y[3],Delta3=str(Delta),price=n-m))
    need([r['Delta3'] for r in small]==['-16/9','16/9','16/9'],'discrete bracket')
    # Repair the raw b cone by dividing out the actual homogeneous multiplier.
    # The normalized sign cone Delta<=0 still fails before either first descent.
    cone=[]
    for n0 in (7,59718906902231428199135911):
        m0=(n0-1)//2
        xx,_=path(n0); yy,_=path(m0)
        dx=next(t for t,z in enumerate(xx) if t and z<n0)
        dy=next(t for t,z in enumerate(yy) if t and z<m0)
        ox,px=counts(xx[:4],3); oy,py=counts(yy[:4],3)
        delta=Q(yy[3]+1)/py[3]-Q(xx[3]+1,2)/px[3]
        need(delta==Q(4,9) and 3<min(dx,dy),'normalized-cone falsifier')
        cone.append(dict(n=n0,m=m0,t=3,Delta=str(delta),
                         first_descent_n=dx,first_descent_m=dy,
                         input_word=''.join(str(z&1) for z in xx[:3]),
                         output_word=''.join(str(z&1) for z in yy[:3])))
    return dict(n=n,D=D,source_first_descent=dn,bank_extinction=extinction,
                extinction_witnesses=[r for r in bank if r['first_repeat']==extinction],
                original_min_compatible_x=x[extinction],finite_sign_bracket=small,
                normalized_cone_failures=cone)


def envelope_packet_test():
    # Re-derive the run argument on the retained bounded-gap selected prefix.
    n=22290340812423163;m=(n-5)//2
    x,cx=path(n);y,cy=path(m)
    end=56
    On,_=counts(x,3);Om,_=counts(y,3)
    hits=[t for t in range(end+1) if x[t]-2*y[t] in (5,7)]
    need(hits[0]==0 and hits[-1]==end,'selected prefix endpoints')
    gaps=[b-a for a,b in zip(hits,hits[1:])]
    B=max(gaps)
    for a,b in zip(hits,hits[1:]):
        need(Om[b]-Om[a]==On[b]-On[a],'selected identity edges')
    Dx=depths(x,cx);Dy=depths(y,cy)
    # This is a whole-future envelope check at the selected clocks of a
    # convergent fixture. It supplies no all-future bounded-gap hypothesis.
    maxdiff=max(Dy[t]-Dx[t] for t in range(end+1))
    need(maxdiff<=8*B,'packet finite fixture bound')
    rows=[]
    for n,L,r in ((673539,17,7),(13302178496118787,51,26),
                  (23880117755314179,52,27)):
        m=(n-5)//2;x,cx=path(n);y,cy=path(m)
        On,_=counts(x,3);Om,_=counts(y,3)
        hs=[t for t in range(L+1) if abs(x[t]-2*y[t])<=7 and Om[t]==On[t]]
        inside=[t for t in hs if 0<=t<=r]
        covered=max((3*(b-a)-2*a for a in inside for b in inside if b>a),default=0)
        rows.append(dict(n=n,m=m,L=L,r=r,return_clocks=hs,
                         missing_run_score=3*r-covered,
                         D_n=depths(x,cx)[0],D_m=depths(y,cy)[0]))
    return dict(bounded_prefix=dict(n=22290340812423163,m=11145170406211579,
                    end=end,hits=hits,B=B,max_full_envelope_difference=maxdiff),
                long_run_coverage=rows)
