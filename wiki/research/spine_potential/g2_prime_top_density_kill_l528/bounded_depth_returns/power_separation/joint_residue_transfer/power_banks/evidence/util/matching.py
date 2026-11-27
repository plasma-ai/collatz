"""Both singleton types: a fixed-place matched bank and its exact consumer.

The group-price inputs G5 and W6 are OPEN. All grouping, source identities,
valuation assertions, coefficient payments and consumer algebra are checked.
Formal run patterns below test only the matching lemma, never orbit existence.
"""

from util.checking import need
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import itertools
import json
import math

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('red_matching',HERE/'reduced_banks.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
a=r.a
need=r.need


def match_runs(w):
    rr=a.runs(w)
    # Vertex j is the switch after run j+1. Adjacent switches enclose run j+2.
    v=len(rr)-1
    eligible={j for j in range(max(0,v-1)) if rr[j+1][1]==1}
    groups=[]
    j=0
    while j<v:
        if j in eligible:
            groups.append([j,j+1])
            j+=2
        else:
            groups.append([j])
            j+=1
    # Independent path DP verifies maximality of the greedy matching.
    dp=[0]*(v+1)
    for j in range(1,v+1):
        dp[j]=dp[j-1]
        if j>=2 and j-2 in eligible:
            dp[j]=max(dp[j],1+dp[j-2])
    M=sum(len(g)==2 for g in groups)
    need(M==dp[v],'maximum-cardinality singleton matching')
    n2=w.count(2)
    n3=w.count(3)
    g=len(groups)
    need(g==v-M and g<=n2 and g<=n3,'g <= min(n2,n3)')
    need(g>=sum(d==3 for d,n in rr)-1,'old five-bit-per-three-run input implies G5 up to a constant')
    return rr,groups,dict(runs=len(rr),switches=v,matching=M,g=g,n2=n2,n3=n3)


def weighted_groups(w):
    rr,baseline,counts=match_runs(w)
    v=len(rr)-1
    dp=[(1,[])]
    for j in range(1,v+1):
        candidates=[(64*dp[j-1][0],dp[j-1][1]+[[j-1]])]
        if j>=2:
            d,n=rr[j-1]
            K=r.core(3**(d*n)-2**((d+1)*n),(2,3,11))
            candidates.append((64*K*dp[j-2][0],dp[j-2][1]+[[j-2,j-1]]))
        dp.append(min(candidates))
    score,groups=dp[-1]
    need(score<=64**len(baseline)<=64**min(counts['n2'],counts['n3']),'exact paid matching budget')
    ks=[]
    for gg in groups:
        if len(gg)==2:
            d,n=rr[gg[0]+1]
            K=r.core(3**(d*n)-2**((d+1)*n),(2,3,11))
            need(K in (1,17,43),'only lengths one and two can improve the six-bit fee')
            ks.append(K)
        else:
            ks.append(1)
    need(score==64**len(groups)*math.prod(ks),'exact weighted partition objective')
    return groups,score


def matched(w,A,M,B,Q=1,q=None,weighted=False):
    """Source Q*Y0=A*3^M+B; all parameters fixed throughout the word."""
    rr,groups,counts=match_runs(w)
    if weighted:
        groups,score=weighted_groups(w)
        counts.update(matching=counts['switches']-len(groups),g=len(groups),
                      exact_fee_exponential=str(score),fee_bits=math.log2(score))
    T,O,E=a.data(w)
    c0=a.CENTRE[rr[0][0]]
    cl=a.CENTRE[rr[-1][0]]
    K0=B+Q*c0
    ts=[]
    t=o=0
    for i,(d,n) in enumerate(rr[:-1]):
        t+=(d+1)*n
        o+=d*n
        cc=Q*(a.CENTRE[rr[i+1][0]]-a.CENTRE[d])
        ts.append(cc*2**t*3**(O-o))
    vals=[sum(ts[j] for j in g) for g in groups]
    normalized=[]
    for group,x in zip(groups,vals):
        u,v=r.vp(x,2),r.vp(x,3)
        c=x//(2**u*3**v)
        expected_K=1
        if len(group)==2:
            d,n=rr[group[0]+1]
            expected_K=r.core(3**(d*n)-2**((d+1)*n),(2,3,11))
        need(r.core(c,(2,3,11))==r.core(Q,(2,3,11))*expected_K,'every matched outside-S coefficient is charged')
        if Q==1:
            need(abs(c) in ((1,11,17,473) if weighted else (1,11)),'fixed matched coefficient alphabet')
            if len(group)==2:
                d,n=rr[group[0]+1]
                need(abs(c)==3**(d*n)-2**((d+1)*n),'both types of merger are paid')
        normalized.append(dict(switch_vertices=group,core=str(c),v2=u,v3=v))
    bank=K0*3**O+sum(vals)
    need(bank==B*3**O+Q*(22*E-7*3**O+(7+cl)*2**T),'same-source matched bank identity')
    if q is not None:
        prec=max(480,q+8)
        mod=1<<prec
        need(a.v2res((A*pow(3,M+O,mod)+bank)%mod,prec)==q,'actual endpoint precision of the same power')
    if A==7 and B==0 and Q==1:
        vint=[c0*3**O]+vals
        twos=[r.vp(x,2) for x in vint]
        threes=[r.vp(x,3) for x in vint]
        need(all(x<y for x,y in zip(twos,twos[1:])),'matched bank two-order')
        need(all(x>y for x,y in zip(threes,threes[1:])),'matched bank three-order')
        need(M+O>threes[0] and twos[0]==0,'source three-gap and dyadic normalization')
        need(all(r.vp(abs(x),11)>=0 for x in vint),'integral fixed eleven place')
    outside=[r.core(A,(2,3,11))]
    if K0:
        outside.append(r.core(K0,(2,3,11)))
    outside += [r.core(x,(2,3,11)) for x in vals]
    D=len(outside)
    og=math.gcd(*outside)
    charge=math.prod(outside)//og**D
    if A==7 and B==0 and Q==1:
        expected_charge=7*(score//64**len(groups) if weighted else 1)
        need(charge==expected_charge and D==counts['g']+2,'dimension and exact outside-S charge')
    counts.update(T=T,O=O,dimension=D,terminal_centre=cl,
                  initial_coefficient=str(K0),normalized_groups=normalized,
                  primitive_coefficient_charge_bits=r.logq(charge),q=q,
                  source_v2=r.vp(A,2))
    return counts


def matching_first_test():
    total=0
    for R in range(1,11):
        for start in (2,3):
            for lengths in itertools.product((1,2),repeat=R):
                w=[]
                for i,n in enumerate(lengths):
                    d=start if i%2==0 else 5-start
                    w += [d]*n
                match_runs(w)
                weighted_groups(w)
                total+=1
    # Larger lengths affect neither the eligible matching nor its bound.
    for start in (2,3):
        w=[]
        for i,n in enumerate((8,1,1,17,2,1,6,1,1,1,11)):
            w += [start if i%2==0 else 5-start]*n
        match_runs(w)
        weighted_groups(w)
        total+=1
    return dict(patterns=total,scope='formal alternating run patterns for the proved matching lemma; no new sources or orbit census')


def consumer():
    L=math.log2(3)
    rho=(5+L/2)/7
    need(3**5<2**8 and 3**29<2**46,'exact logarithm bounds')
    need(F(8,25)<3*F(5,7) and F(12,25)<4*F(5,7),'surplus two/three blocks reduce the slope')
    need(F(7,5)*F(46,29)/(4-F(46,29))==F(23,25),'strict 0.92 consumer bound')
    for n2 in range(31):
        for n3 in range(31):
            g=min(n2,n3)
            T=3*n2+4*n3
            O=2*n2+3*n3
            need(5*g+.1*L*O<=rho*T+1e-10,'consumer finite count check')
    # For the paid six-bit fee Phi, Phi<=6min(n2,n3). Halving epsilon
    # halves the remaining slack: the same lambda follows exactly.
    rho6=(6+L/4)/7
    need(abs((L/20)/(1-rho6)-7*L/(5*(4-L)))<1e-12,'paid six-bit consumer agrees')
    need(9**10-8**10==11*((9**10-8**10)//11) and r.vp(9**10-8**10,11)==1,'two-run eleven LTE base')
    need(all(pow(9*pow(8,-1,11)%11,k,11)!=1 for k in range(1,10)),'two-run order at eleven')
    need(F(10*(9**3-8**3),11*3)>64 and F(27**3-16**3,11*3)>64,'longer pair cores exceed sixty-four')
    return dict(input='G5: T <= (1/10) log2(7*3^(N+O)) + 5g(w) + C',
                standing='OPEN supplier; conditional consumer proved',rho=rho,
                paid_input='W6: T <= (1/20) log2(7*3^(N+O)) + Phi_6(w) + C; Phi_6<=6min(n2,n3)',
                paid_rho=rho6,
                lambda_exact='7 log2(3) / (5(4-log2(3)))',
                lambda_value=7*L/(5*(4-L)),lambda_upper_bound='23/25')


def main():
    out=dict(matching_test=matching_first_test(),consumer=consumer(),powers=[],periodic=[],nonpowers=[])
    for N in (122420,5334230,1215047510):
        dep,ys,ex=a.word_from_res(a.zres(N,480),480)
        w=dep[:-1]
        cuts=[]
        for j in range(1,len(w)+1):
            ww=w[:j]
            T,_,_=a.data(ww)
            c=a.CENTRE[ww[-1]]
            q=T+a.v2res(22*ys[j-1][0]+7+c,ys[j-1][1])
            rec=matched(ww,7,N,0,q=q)
            rec['paid']=matched(ww,7,N,0,q=q,weighted=True)
            cuts.append(rec)
        out['powers'].append(dict(N=N,word=''.join(map(str,w)),cuts=cuts))
    fixtures=[('23',58,68),('23',59,76),('223',151,268),('223',149,352),
              ('223',213,940),('233',33,2512),('233',37,2044)]
    for u,n,C in fixtures:
        guard,z=r.cu.periodic_fixture(tuple(map(int,u)),n,C)
        w=list(map(int,guard['future_word']))
        Q,E,o=guard['Q'],guard['E_u'],guard['o']
        cuts=[]
        for j,d in enumerate(w,1):
            need(a.v2(z)==d,'literal periodic guard')
            z=(3**d*z+2**d)//2**(d+1)
            T,_,_=a.data(w[:j])
            q=T+r.vp(22*z+7+a.CENTRE[d],2)
            rec=matched(w[:j],22*C,n*o,7*Q-22*E,Q,q=q)
            rec['paid']=matched(w[:j],22*C,n*o,7*Q-22*E,Q,q=q,weighted=True)
            cuts.append(rec)
        out['periodic'].append(dict(period=u,n=n,C=C,guard=guard,cuts=cuts))
    for label in ('weak_fake','strong_fake'):
        row=json.loads((r.BASE/f'terminal_bank/evidence/assets/{label}.json').read_text())
        U=int(row['U_hex'],16)
        w=list(map(int,row['word'][:128]))
        z=7*(U-1)//22
        for d in w:
            need(a.v2(z)==d,'same ordinary nonpower source')
            z=(3**d*z+2**d)//2**(d+1)
            need(a.v2(z) in (2,3),'accepted nonpower cut')
        T,_,_=a.data(w)
        q=T+r.vp(22*z+7+a.CENTRE[w[-1]],2)
        out['nonpowers'].append(dict(label=label,scope='first 128 literal blocks',matched=matched(w,7*U,0,0,q=q),paid=matched(w,7*U,0,0,q=q,weighted=True)))
    # Local exceptional elimination is still costly in this smaller bank.
    D2=27**2-16**2
    need(D2==11*43 and 43>2**5 and 43<2**6,'six-bit fee repairs the first literal long-run exception')
    out['remaining_exception_test']=dict(n=2,D=D2,outside_2_3_11_core=43,
        five_bit_deficit=math.log2(43)-5,six_bit_credit=6-math.log2(43),
        next_core=371,next_six_bit_deficit=math.log2(371)-6,
        note='The fixed stress-source core 43 is fully paid. A later local merger producing 11*7*53 still raises the fee; this is not a refutation of W6. Periodic compression pays the repeated 32 case separately.')
    stress=out['powers'][-1]['cuts'][-1]['paid']
    ss=sum(int(v['core'])*2**v['v2']*3**v['v3'] for v in stress['normalized_groups'])
    sc=r.core(ss,(2,3,11))
    need(sc==8665897 and 64*sc>int(stress['exact_fee_exponential']),'same stress source refutes monotone complete-merger fee')
    out['remaining_exception_test']['same_source_complete_merger']=dict(
        N=1215047510,word='2223322223222',remaining_core=sc,
        before_fee=stress['fee_bits'],after_fee=6+math.log2(sc),
        fee_increase=6+math.log2(sc)-stress['fee_bits'])
    out['native_controls']=dict(
        signed='The actual depth-two 3x-1 fixed point has a zero signed-centre form; the original positive Z bank hypotheses are not inherited.',
        quinary='Both singleton cores would be 17 and 109. The fixed group S={2,3,11}, coefficient charge 7 and base-three consumer are not silently reused. The literal control is replayed in reduced_banks.py.')
    return out
