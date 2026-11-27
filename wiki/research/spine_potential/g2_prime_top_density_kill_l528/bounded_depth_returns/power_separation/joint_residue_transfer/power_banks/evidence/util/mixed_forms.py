"""Selective singleton mergers, fixed eleven-adic forms, and a paid consumer.

The uniform five-bit price is an OPEN input. This checks its instrument,
coefficient payments, finite controls, and exact conditional consumer algebra.
"""

from util.checking import need
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import math

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('reduced_banks',HERE/'reduced_banks.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
a=r.a
need=r.need


def mixed(w,A,M,K0,Q=1,q=None):
    """A3^(M+O)+K0*3^O+Q*(complete-three-run pairs).

    For Z: A=7,M=N,K0=81,Q=1. For a periodic endpoint:
    A=22C,M=no,K0=88Q-22E_u. The source is never changed at a cut.
    """
    T,O,E=a.data(w)
    coords=[dict(kind='source',c=A,t=0,o=M+O)]
    if K0:
        coords.append(dict(kind='initial',c=K0,t=0,o=O))
    long_pairs=[]
    s=b=k=long=0
    for d,n in a.runs(w):
        if d==3:
            k+=1
            if n==1:
                coords.append(dict(kind='singleton',c=-792*Q,t=s,o=O-b-3))
            else:
                long+=1
                ia=len(coords)
                coords.append(dict(kind='long_A',c=-72*Q,t=s,o=O-b))
                coords.append(dict(kind='long_B',c=72*Q,t=s+4*n,o=O-b-3*n))
                long_pairs.append((ia,ia+1,n))
        s+=(d+1)*n
        b+=d*n
    need(len(coords)==1+bool(K0)+k+long,'selectively reduced arity')
    # Every new coefficient is fixed (7,81,72,792 for Z), independent of n.
    # Sum and each long-pair form retain the exact original three-power.
    bank=sum(c['c']*2**c['t']*3**c['o'] for c in coords[1:])
    need(bank==(K0-81*Q)*3**O+Q*(22*E-7*3**O+88*2**T),'exact mixed bank')
    if q is not None:
        prec=max(480,q+8)
        mod=1<<prec
        vv=(A*pow(3,M+O,mod)+bank)%mod
        need(a.v2res(vv,prec)==q,'actual same-source dyadic precision')
    J=0
    for ia,ib,n in long_pairs:
        ca,cb=coords[ia],coords[ib]
        va=ca['c']*2**ca['t']*3**ca['o']
        vb=cb['c']*2**cb['t']*3**cb['o']
        gain=r.vp(va+vb,11)-r.vp(va,11)
        need(gain==1+r.vp(n,11),'fixed eleven-adic long-run form')
        J+=gain
    # At 11: each row operation adds the later B row to its A row.
    # At 2: add all coordinate rows to the first row. Both matrices have det 1.
    need(all(ia<ib for ia,ib,n in long_pairs) and
         len({i for ia,ib,n in long_pairs for i in (ia,ib)})==2*long,
         'independent determinant-one eleven forms')
    vals={p:[r.vp(c['c'],p)+(c['t'] if p==2 else c['o'] if p==3 else 0)
             for c in coords] for p in (2,3,11)}
    gvals={p:min(v) for p,v in vals.items()}
    cores=[r.core(c['c'],(2,3,11)) for c in coords]
    gout=math.gcd(*cores)
    product=math.prod(cores)
    primitive_charge=product//gout**len(coords)
    need(product%gout**len(coords)==0,'primitive outside-S coefficient payment')
    if A==7 and K0==81 and Q==1:
        need(primitive_charge==7 and gvals[2]==0 and gvals[11]==0,'fixed-S Z charge')
        if k:
            ell=2*a.runs(w)[-1][1] if w[-1]==2 else 0
            need(gvals[3]==ell+2,'mixed projective three-normalization')
        need(7*3**20>81,'uniform source archimedean domination at N>=20')
    # The scaled normalized product is exactly:
    # H^D * product_v,i |L_vi(P)|_v/||P||_v =
    # primitive_charge * 2^(v2(A)-q) * 11^(-J).
    # Height itself is source/g when the source dominates (as on the fixtures).
    source_log=r.logq(A)+(M+O)*math.log2(3)
    logg=sum(gvals[p]*math.log2(p) for p in (2,3,11))+r.logq(gout)
    H=source_log-logg
    if M<10000:
        source=A*3**(M+O)
        need(source>0 and all(abs(c['c']*2**c['t']*3**c['o'])<source for c in coords[1:]),'actual source is archimedean maximum')
    return dict(T=T,O=O,k=k,long_runs=long,m=k+long,dimension=len(coords),
                coefficient_charge_bits=r.logq(primitive_charge),
                common_valuation=gvals,common_outside_S=str(gout),
                exact_J=J,retained_J=long,q=q,source_v2=r.vp(A,2),
                height_bits=H,
                scaled_normalized_product=dict(coefficient_bits=r.logq(primitive_charge),
                    two_exponent=(r.vp(A,2)-q if q is not None else None),eleven_exponent=-J),
                MP5_residual=(T+long*math.log2(11)-5*(k+long)-0.1*source_log-r.logq(primitive_charge)),
                caveat='The displayed residual is a finite diagnostic; no uniform constant or exceptional-space price has been proved.')


def consumer():
    # Put n2=k-1+h, n3=k+s, 0<=r<=s. T=7k+4s+3h-3,
    # O=5k+3s+2h-2. With L=log2(3), delta=5-log2(11),
    # .1 L O+5k+delta r <= rho T+3rho-.2L,
    # rho=(5+.5L)/7. The two discarded coefficients are negative.
    L=math.log2(3)
    delta=5-math.log2(11)
    rho=(5+L/2)/7
    need(3**5<2**8 and 11>8,'elementary logarithm bounds')
    need(F(3,10)*F(8,5)+2 < 4*F(5,7),'extra-three coefficient negative')
    need(F(1,5)*F(8,5)<3*F(5,7),'extra-two coefficient negative')
    need(3**29<2**46,'log2(3)<46/29')
    need(F(7,5)*F(46,29)/(4-F(46,29))==F(23,25),'lambda below 0.92')
    # Formal count configurations only check this algebra, never stand in for
    # ordinary trajectories. The preceding exact inequalities prove all counts.
    for k in range(1,10):
        for s in range(15):
            for h in range(15):
                rr=min(k,s)
                T=7*k+4*s+3*h-3
                O=5*k+3*s+2*h-2
                need(.1*L*O+5*k+delta*rr <= rho*T+3*rho-.2*L+1e-10,'consumer algebra fixture')
    return dict(epsilon='1/10',price_per_remaining_bank_coordinate=5,
                long_run_extra_cost=delta,rho=rho,
                lambda_value=(7*L)/(5*(4-L)),exact_lambda_upper_bound='23/25',
                input='T+r log2(11) <= .1 log2(7*3^(N+O))+5(k+r)+C',
                standing='conditional on the open, uniform MP5 input')


def hamming_control(N=20):
    P=3**N
    js=[j for j in range(P.bit_length()) if (P>>j)&1]
    lead=js[-1]
    lower=js[:-1]
    need(P-sum(2**j for j in lower)==2**lead,'generic price implies binary-weight bound')
    # No nonempty subsum vanishes: negatives alone have one sign, and P is
    # strictly greater than the sum of every selected lower binary power.
    need(P>sum(2**j for j in lower),'all subsums nonzero')
    return dict(N=N,power=P,binary_weight=len(js),lower_exponents=lower,
                q=lead,standing='nonliteral fixed-S comparator; repeated three-valuations violate the P5 ordering')


def main():
    out=dict(consumer=consumer(),hamming_comparator=hamming_control(),powers=[],periodic=[],nonpowers=[])
    for N in (122420,5334230,1215047510):
        dep,ys,exitd=a.word_from_res(a.zres(N,480),480)
        w=dep[:-1]
        cuts=[]
        for j in range(1,len(w)+1):
            T,O,E=a.data(w[:j])
            q=T+a.v2res(22*ys[j-1][0]+88,ys[j-1][1])
            cuts.append(mixed(w[:j],7,N,81,q=q))
        out['powers'].append(dict(N=N,word=''.join(map(str,w)),cuts=cuts))
    fixtures=[('23',58,68),('23',59,76),('223',151,268),('223',149,352),
              ('223',213,940),('233',33,2512),('233',37,2044)]
    for u,n,C in fixtures:
        guard,z0=r.cu.periodic_fixture(tuple(map(int,u)),n,C)
        w=list(map(int,guard['future_word']))
        Q,E,o=guard['Q'],guard['E_u'],guard['o']
        z=z0
        cuts=[]
        for j,d in enumerate(w,1):
            need(a.v2(z)==d,'literal fixed periodic parameter')
            z=(3**d*z+2**d)//2**(d+1)
            T,_,_=a.data(w[:j])
            q=T+r.vp(22*z+88,2)
            cuts.append(mixed(w[:j],22*C,n*o,88*Q-22*E,Q,q=q))
        out['periodic'].append(dict(period=u,n=n,C=C,guard=guard,cuts=cuts))
    for label in ('weak_fake','strong_fake'):
        row=json.loads((r.BASE/f'terminal_bank/evidence/assets/{label}.json').read_text())
        U=int(row['U_hex'],16)
        w=list(map(int,row['word'][:128]))
        z=7*(U-1)//22
        for d in w:
            need(a.v2(z)==d,'literal same nonpower source')
            z=(3**d*z+2**d)//2**(d+1)
            need(a.v2(z) in (2,3),'accepted nonpower endpoint')
        T,_,_=a.data(w)
        q=T+r.vp(22*z+88,2)
        out['nonpowers'].append(dict(label=label,scope='first 128 literal blocks',
                                      mixed=mixed(w,7*U,0,81,q=q)))
    out['native_controls']=dict(
        signed='The literal z=4 depth-two 3x-1 cycle has zero signed-centre form, as checked in reduced_banks.py.',
        quinary='The literal 332223 prefix is replayed there. Its long-run analogue uses 109, and its two-run centre also uses 17; none is silently added to S={2,3,11}. The algebraic compression alone gives no exclusion.')
    return out
