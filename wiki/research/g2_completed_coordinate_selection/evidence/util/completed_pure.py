"""Exact retained first tests; formal and ordinary domains are separate."""

from fractions import Fraction as Q

from completed_core import need, step, path, counts, depths, v2
from completed_repairs import affine



def pure_loop(r):
    z=3+Q(2**(r+1),3**r)
    bits=[];odds=0
    while odds<r:
        need(len(bits)<20*r+100,'finite retained loop guard')
        b=z.numerator&1
        bits.append(str(b));odds+=b
        z=(3*z+1)/2 if b else z/2
    need(z.denominator==1,'all prescribed ternary factors cleared')
    q=int(z)
    while z.denominator==1 and int(z)%2==0:
        bits.append('0');z/=2
    if z!=5:
        return dict(r=r,success=False,clearance=q,odd_part=str(z))
    u=''.join(bits);v='1'*r+'0'*(len(u)-r)
    A,Cu,P=affine(u);Av,Cv,Pv=affine(v)
    need(A==Av==r and P==Pv and 2*Cv==Cu+5*(3**r-2**len(u)),
         'complete offset-five identity')
    need(2*len(u)>=3*r,'at most two-thirds odd density per pure block')
    row=dict(r=r,success=True,clearance=q,u=u,v=v,L=len(u),
             P=str(P),Cu=Cu,Cv=Cv)
    if r>=5:
        z3=3;shadow=[]
        for t in range(r):
            shadow.append(str(z3&1));z3=step(z3)
        need(u[:r]==''.join(shadow),'all r source-shadow parities')
        p=Q(3**(r//2),2**r)
        need(affine(u[:r])[2]==p,'exact interior multiplier')
        need(P<=5*p,'source-shadow multiplier cost')
        row['P_shadow']=str(p)
    return row


def formal_two_edge_test(loops):
    # These are exactly the two specified timing edges.
    schedule=[(2,11),(26,428)]
    x,y=Q(27),Q(11);p=Q(1);t=0;rows=[]
    for i,(r,q) in enumerate(schedule):
        u=loops[r]['u']+'110'*q
        v=loops[r]['v']+'110'*q
        rnxt=(26,892)[i]
        rem=3*rnxt-2*len(u)
        need(rem==6,'retained timing remainder')
        A,Cu,g=affine(u);Av,Cv,gv=affine(v)
        need(A==Av and g==gv and g>Q(9,8),'uniform boundary expansion')
        x=g*x+Q(Cu,2**len(u));y=g*y+Q(Cv,2**len(v))
        p*=g;t+=len(u)
        need(x-2*y==5,'formal boundary relation')
        rows.append(dict(next_r=rnxt,t=t,P=str(p),input=str(x),output=str(y),
                         timing_remainder=rem))
    start_p=p;start_x=x;start_y=y;t0=t
    # This exact two-edge panel also exercises the descending-potential
    # inequality: at the end of the r26 run, the later r892 run has score58.
    # 2^(2V)=P^2*2^(3r)/3^(2r) is rational, so no floating logarithm decides it.
    pa=Q(rows[0]['P']);pb=Q(rows[1]['P'])
    va=pa*pa*Q(2**(3*26),3**(2*26))
    vb=pb*pb*Q(2**(3*892),3**(2*892))
    score=3*892-2*(rows[1]['t']-rows[0]['t']-26)
    need(score==58 and vb/va<Q(1,2),'exact later-run potential decrease')
    rows[1]['future_run_score_after_r26']=score
    rows[1]['exp2_twice_potential_drop']=str(vb/va)
    u=loops[892]['u'][:892];v='1'*892
    Pm=start_p;Pn=start_p
    Ln0=(start_x+1)/start_p;Lm0=(start_y+1)/start_p
    signed=Q(0)
    for bx,by in zip(u,v):
        ex,ey=int(bx=='0'),int(by=='0')
        signed+=Q(1,2)*ex/Pn-ey/Pm
        x=(3*x+1)/2 if bx=='1' else x/2
        y=(3*y+1)/2 if by=='1' else y/2
        Pn*=Q(3 if bx=='1' else 1,2)
        Pm*=Q(3 if by=='1' else 1,2)
        t+=1
    Ln=(x+1)/Pn;Lm=(y+1)/Pm
    bT=Pm*(Lm-Ln/2)
    S=start_p*signed
    E=start_p/Pm*bT
    need(S+E==-2,'finite paired tail with its terminal at the deep trough')
    need(Ln>=Ln0 and Lm>=Lm0,'monotone finite completed coordinates')
    need(Pn<Q(1,2**120),'finite source multiplier trough')
    need(Ln>2**121,'finite completion cost at source trough')
    rows.append(dict(kind='formal source trough',t=t,t0=t0,r=892,Pn=str(Pn),
                     Pm=str(Pm),input=str(x),output=str(y),Ln=str(Ln),Lm=str(Lm),
                     S=str(S),terminal=str(E),initial_b='-2'))
    return rows


def actual_fixtures(loops):
    rows=[]
    for n,r in ((27,2),(13302178496118787,26),(23880117755314179,27)):
        m=(n-5)//2;u,v=loops[r]['u'],loops[r]['v']
        xs,cx=path(n);ys,cy=path(m)
        need(''.join(str(z&1) for z in xs[:len(u)])==u,'actual input entire finite block')
        need(''.join(str(z&1) for z in ys[:len(v)])==v,'actual output entire finite block')
        need(xs[len(u)]-2*ys[len(v)]==5,'actual finite common-offset endpoint')
        On,Pn=counts(xs,3);Om,Pm=counts(ys,3)
        need(On[len(u)]==Om[len(v)],'actual endpoint count alignment')
        dn=next(t for t,z in enumerate(xs) if t and z<n)
        dm=next(t for t,z in enumerate(ys) if t and z<m)
        rows.append(dict(n=n,m=m,r=r,L=len(u),price=n-m,source_first_descent=dn,
                         output_first_descent=dm,source_cycle=cx,output_cycle=cy,
                         D_n=depths(xs,cx)[0],D_m=depths(ys,cy)[0],
                         source_states=xs[:len(u)+1],output_states=ys[:len(v)+1],
                         input_word=u,output_word=v,
                         next_boundary_x=xs[len(u)],next_boundary_y=ys[len(v)],
                         next_output_run=v2(ys[len(v)]+1),
                         P_input=list(map(str,Pn[:len(u)+1])),
                         P_output=list(map(str,Pm[:len(v)+1]))))
    return rows


def periodic_floor_tests(loops):
    rows=[]
    for r,data in loops.items():
        q=0;g=Q(data['P'])
        while g<=1:
            g*=Q(9,8);q+=1
        u=data['u']+'110'*q;v=data['v']+'110'*q
        p=Q(1);minp=p
        for bit in u:
            p*=Q(3 if bit=='1' else 1,2);minp=min(minp,p)
        need(p==g and g>1,'periodic boundary growth')
        # One period's positive minimum is a global floor because its net
        # multiplier exceeds one.  Compute the complete periodic output
        # envelope: every later period has the same depths and a larger
        # elapsed-clock penalty.
        w=v*3;N=len(v);run=[0]*(len(w)+1)
        for i in range(len(w)-1,-1,-1):
            run[i]=run[i+1]+1 if w[i]=='1' else 0
        # Two future copies suffice; later identical phases have lower score.
        # A backward maximum computes the same full envelope in linear time.
        best=0; full=[0]*len(w)
        for t in range(len(w)-1,-1,-1):
            best=max(3*run[t],best-2)
            full[t]=best
        D=full[:N]
        need(min(D)<=48,'complete periodic envelope consequence')
        rows.append(dict(r=r,padding=q,period=N,multiplier=str(g),
                         global_input_P_floor=str(minp),min_complete_output_D=min(D),
                         max_complete_output_D=max(D)))
    return rows


def native_guards():
    rows=[]
    for q,eps in ((3,1),(3,-1),(5,1)):
        p=Q(1);b=Q(0)
        for bit in '110':
            if bit=='1':
                p*=Q(q,2);b=(q*b+eps)/2
            else:
                p/=2;b/=2
        c=b/(p-1)
        rows.append(dict(q=q,eps=eps,P=str(p),B=str(b),
                         commuting_offset=str(c)))
    need([r['commuting_offset'] for r in rows]==['5','-5','7/17'],
         'native commuting offsets')
    need((5-Q(-5))/2==5,'no strict signed-three price at its minimum cycle')
    # 34m=17n-7 cannot hold for integral m,n: reduce modulo 17.
    need((-7)%17!=0,'positive-five native integrality guard')
    need(3**3<2**5<5**3,'native three growth separation')
    return rows
