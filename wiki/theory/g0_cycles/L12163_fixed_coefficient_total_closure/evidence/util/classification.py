"""Denominator-free finite-state classification: exact carry checks.

The constant-four positive integer anchor graph is the retained input.
This driver verifies the bounds and all carry paths, not a sample of
representative paths and not a bounded list of source cycles.
"""
from fractions import Fraction as F
from functools import lru_cache

G=1004872583
M=3**21
ANCHORS=(27781,29287)


from support import need


def v2(x):
    x=F(x)
    need(x!=0,'valuation of zero')
    a=abs(x.numerator); d=x.denominator
    return (a&-a).bit_length()-(d&-d).bit_length()


def rho(w):
    result=clock=0
    for e in w:
        result=3*result+2**clock
        clock+=e
    return result


def C(E):
    return F(2**(E+1)+1,3)


def forced_prefix(a,v):
    x=F(a,251); clock=0; w=[]
    while True:
        z=3*x+1; k=v2(z)
        if clock+k>=v+4:
            return w
        w.append(k); clock+=k; x=z/2**k


def permitted_excess(v):
    prefixes=[forced_prefix(a,v) for a in ANCHORS]
    es=[]
    for E in range(15):
        n=22+E-v
        if n<1 or 37-v<n+1:
            continue
        uppers=[]
        for a,p in zip(ANCHORS,prefixes):
            o=len(p); c=sum(p); ep=c-o
            if E<ep:
                break
            magnitude=(2**c*C(E-ep)+rho(p))/3**o
            uppers.append((a+251*magnitude)/16)
        else:
            lower=F(2**(v-1)*(2*3**(n-1)-2**(n+1)),G)
            if lower<min(uppers):
                es.append(E)
    return es


def next_states(state,E,prefix):
    a,b,r,phase=state
    if r%2:
        return
    kas=[prefix[phase]] if phase<len(prefix) else range(E-a+1)
    for ka in kas:
        if ka>E-a:
            continue
        for kb in range(E-b+1):
            if phase==len(prefix) and r==0 and ka==kb==0:
                continue
            ap,bp=a+ka,b+kb
            c=(2**ap-2**a)-(2**bp-2**b)
            rp=3*r//2-c
            if 3*rp>2*(2**E-2**ap) or -3*rp>2*(2**E-2**bp):
                continue
            yield (ap,bp,rp,min(phase+1,len(prefix))), (ka,kb)


def carry_paths(E,prefix=(),start=(0,0,6),nonempty=False):
    """Count ALL first-zero paths. The only excluded loop is empty delay
    at a zero carry; nonempty zero-carry continuations are tested separately.
    """
    root=(*start,0)
    active=set()
    @lru_cache(None)
    def count(st):
        if st[2]==0 and st[3]==len(prefix) and (st!=root or not nonempty):
            return 1,0
        need(st not in active,'Unexpected carry cycle')
        active.add(st)
        total=0; depth=-1
        for child,edge in next_states(st,E,prefix):
            n,d=count(child)
            total+=n
            if n:
                depth=max(depth,1+d)
        active.remove(st)
        return total,depth
    n,depth=count(root)
    witness=[]
    if n==1:
        st=root
        while not (st[2]==0 and st[3]==len(prefix) and (st!=root or not nonempty)):
            live=[(ch,e) for ch,e in next_states(st,E,prefix) if count(ch)[0]]
            need(len(live)==1,'Unique path reconstruction')
            st,edge=live[0]; witness.append(edge)
    return dict(cap=E,prefix=list(prefix),start=start,nonempty=nonempty,
                states=count.cache_info().currsize,paths=n,max_depth=depth,witness=witness)


def from_steps(steps,which):
    total=F(0); e=0
    for i,ks in enumerate(steps,1):
        k=ks[which]
        total+=(2**(e+k)-2**e)*F(2,3)**i
        e+=k
    return -1-total


def first_hit(delta,limit):
    x=delta; w=[]
    while x!=-1:
        if x>=0 or v2(x)!=0:
            return None
        t=3*x+1
        if not t:
            return None
        k=v2(t); w.append(k)
        if sum(w)-len(w)>limit:
            return None
        x=t/2**k
    return w


def finite_crosscheck():
    checks=[]
    for E in range(1,6):
        for L in (2,4,6):
            values=set()
            def words(left,remaining,word):
                if not left:
                    values.add(-F(2**sum(word)+rho(word),3**L))
                    return
                for k in range(remaining+1):
                    words(left-1,remaining-k,word+[k+1])
            words(L,E,[])
            expected={x for x in values if x+6 in values}
            got=set()
            def visit(st,steps):
                if st[2]==0:
                    got.add(from_steps(steps,0))
                    # Further balanced nonzero tails can give other pairs.
                if len(steps)==L or st[2]%2:
                    return
                # Here zero-delay is retained, since length is bounded.
                a,b,r,_=st
                for ka in range(E-a+1):
                    for kb in range(E-b+1):
                        ap,bp=a+ka,b+kb
                        rp=3*r//2-(2**ap-2**a)+(2**bp-2**b)
                        if 3*rp>2*(2**E-2**ap) or -3*rp>2*(2**E-2**bp):
                            continue
                        visit((ap,bp,rp,0),steps+[(ka,kb)])
            visit((0,0,6,0),[])
            need(got==expected,f'Independent finite inverse tree E={E},L={L}')
            checks.append(dict(cap=E,length=L,pairs=len(got)))
    return checks


def unbounded_denominator_control():
    """Actual paired shadows beyond denominator depth 21.
    They fail the large-label inequality, not the paired-type test.
    """
    a=F(-3949097,59049); b=a+6
    ga=(27781-251*a)/16
    need(ga==F(164478976,59049) and v2(ga)==14,'Family base slope')
    need(sum(first_hit(a,13))-len(first_hit(a,13))==13,'Family base A type')
    need(sum(first_hit(b,13))-len(first_hit(b,13))==13,'Family base B type')
    threshold=F(2**13*(2*3**21-2**23),G)
    need(ga+128512*F(2,3)**14<threshold,'Uniform large-label failure')
    rows=[]
    for k in (22,40,100):
        da=a-8192*F(2,3)**k; db=b-8192*F(2,3)**k
        gamma=ga+128512*F(2,3)**k
        need(da.denominator==db.denominator==gamma.denominator==3**k,'Unbounded reduced depth')
        need(db-da==6 and v2(gamma)==14,'Same anchors and slope valuation')
        pa,pb=first_hit(da,14),first_hit(db,14)
        need(pa is not None and pb is not None,'Both deep shadows reach minus one')
        need(len(pa)==len(pb)==k and sum(pa)-k==sum(pb)-k==14,'Deep shadow excess')
        rows.append(dict(depth=k,gamma=str(gamma),first_hit=k,excess=14))
    return dict(base=[str(a),str(b)],base_gamma=str(ga),threshold=str(threshold),checks=rows)


def core_control(gamma,da,db):
    # A backwards local identity with denominators above the coefficient's
    # depth checks the sharp 21-step decrease. It is not a closed source.
    p=[4,2,1,3,1,1,1,1,1,1,3,2,2]
    q=[1,1,3,2,1,1,1,3]
    word=p+q
    need(len(word)==21 and sum(word)==36,'Physical zero word')
    end=da+F(2,3**40)
    begin=(2**36*end-rho(word)+gamma*G)/3**21
    need(begin.denominator==3**61 and end.denominator==3**40,'Exact denominator drop')
    need(v2(begin)==v2(end)==0,'Odd local corrections')
    bound=int((C(14)-1)*3**13/2)+1
    need(bound==8706597904,'Universal finite core bound')
    R=1398020
    J=1+2*G*((max(bound+1,2*R)+2*G-1)//(2*G))
    need(J%2==1 and J-1>=bound and J>=2*R,'Long four-run parameters')
    need(2**81>3**51 and 2**40>3**25,'Symbolic positive counterorder')
    for p0 in (11,13,191,36791):
        D=(pow(2,40*J+R,p0*p0)-pow(3,25*J+R,p0*p0))%(p0*p0)
        need(D%p0==0 and D!=0 and J%p0!=0,'Counterorder conductor-unit calibration')
    # The power-three integrality argument is multiplier-specific.
    need((5*F(1,3)+1)/8==F(1,3),'Multiplier-five rational control')
    return dict(core_bound=bound,counterorder_blocks=J,long_label=4+R,
                denominator_drop=[61,40],ordinary_source_constructed=False)


def run():
    need(251*G==2**40-3**25,'Conductor normalization')
    table={v:permitted_excess(v) for v in range(5,37)}
    for vs,cap in ((range(5,15),9),(range(15,17),10),(range(17,20),11),(range(20,22),12)):
        for v in vs:
            need(table[v] and max(table[v])<=cap,'Sharp excess grouping')
    p7=[0]*6+[1]
    p10=p7+[4,2,0]
    p11=p10+[2]
    p12=p11+[2]
    cases=[carry_paths(9,p7),carry_paths(10,p10),carry_paths(11,p11),carry_paths(12,p12),
           carry_paths(14,(),(12,10,0),True)]
    need([r['paths'] for r in cases]==[0,0,0,1,0],'Complete carry classification')
    need([r['states'] for r in cases]==[335,721,1547,4716,943],'Complete carry state domains')
    w=cases[3]['witness']; da=from_steps(w,0); db=from_steps(w,1)
    gamma=(27781-251*da)/16
    need(db-da==6 and gamma==F(53*2**26,3**13),'Unique rational slope')
    need(v2(gamma)==26,'Unique slope valuation')
    need(first_hit(da,14)==[1,1,1,1,1,1,2,5,3,1,3,3,2],'Physical A prefix')
    need(first_hit(db,14)==[4,2,1,3,1,1,1,1,1,1,3,2,2],'Physical B prefix')
    # Every v>=22 forces both displayed prefixes. The zero-tail case
    # then rules out every further pair of extra-halving tails.
    for v in range(22,37):
        for a,p in zip(ANCHORS,(first_hit(da,14),first_hit(db,14))):
            need(forced_prefix(a,v)[:13]==p,'High valuation prefix containment')
    # v>=37 uses excess 15, so explicitly retain its overflow case.
    high_p=forced_prefix(27781,37)
    need(len(high_p)==25 and sum(high_p)==40,'High-valuation forcing prefix')
    high_da=-F(2**40+rho(high_p),3**25)
    high_gamma=(27781-251*high_da)/16
    x=high_da+6; high_word=[]
    for _ in range(25):
        t=3*x+1; k=v2(t); high_word.append(k); x=t/2**k
    need(x==-7 and first_hit(high_da+6,15) is None,'High-slope companion dies')
    need(high_gamma==F(547*2**37,3**22),'High-slope candidate')
    # Low v=1..4: anchor initial ones and the magnitude bound.
    low=[]
    for v,r,cap in ((1,4,5),(2,5,5),(3,7,6),(4,6,6)):
        need(1+6*F(3,2)**r>C(cap),'Low-valuation contradiction')
        for E in range(cap+1,15):
            n=22+E-v
            lower=F(2**(v-1)*(2*3**(n-1)-2**(n+1)),G)
            need(lower>F(27781,16)+251*C(E)/16,'Low-valuation excess cap')
        low.append(dict(v=v,ones=r,cap=cap))
    report=dict(excess_table=table,cases=cases,low=low,gamma=str(gamma),
                deltas=[str(da),str(db)],high_delta=str(high_da),high_gamma=str(high_gamma),
                high_companion_word=high_word,finite_crosscheck=finite_crosscheck(),
                unbounded_denominator_control=unbounded_denominator_control(),
                core_control=core_control(gamma,da,db))
    return report
