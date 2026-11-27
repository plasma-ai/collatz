"""Complete finite remainder for the two-disagreement exclusion.

Proof reduces K>=2048 by L328 and the rational tail below. For smaller K,
all exponent sums K<E<2K are compared exactly. All compositions are then
checked in the surviving cells, without a mu or primitive-word filter.
"""
from math import comb
import time


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def cell_count(k,e):
    d=2**e-3**k
    # Accumulate sum_l 3^(K-1-l)2^S_l. Only proper partial sums matter.
    # S_0=0, 0<S_1<...<S_(K-1)<E.
    powers3=[3**i for i in range(k)]
    powers2=[2**i for i in range(e)]
    terms=[[p*q for q in powers2] for p in powers3]
    count=0; hits=[]
    def visit(l, previous, numerator, sums):
        nonlocal count
        if l==k-1:
            for s in range(previous+1,e):
                n=numerator+powers2[s]
                count+=1
                if n%d==0:
                    hits.append(dict(source=n//d,partial_sums=sums+[s]))
            return
        for s in range(previous+1,e-(k-1-l)):
            visit(l+1,s,numerator+terms[k-1-l][s],sums+[s])
    visit(1,0,powers3[k-1],[0])
    check(count==comb(e-1,k-1),'complete composition count')
    return dict(K=k,E=e,D=d,count=count,integral_hits=hits)


def run():
    start=time.monotonic()
    # For K>=2048, eta_K=2*(7/8)^K < 1/2, and
    # -log_2(1-eta_K)<4 eta_K=8*(7/8)^K.
    # This is below 1/(360 K^(133/10)) since K^(133/10)<K^14.
    check(2*7**2048*2<8**2048,'eta < 1/2')
    check(2880*2048**14*7**2048<8**2048,'effective measure tail base')
    # Ratio K->K+1: (7/8)*(1+1/K)^14 <=(7/8)/(1-14/K)<1.
    check(7*2048<8*(2048-14),'monotone tail')
    cells=[]; compared=0
    for k in range(3,2048):
        e0=(3**k).bit_length()
        # E<2K since every nontrivial ordinary odd cycle has y_i>1.
        # The LHS (2^E-3^K)/2^E increases with E: stop at first failure.
        for e in range(e0,2*k):
            compared+=1
            d=2**e-3**k
            if d >= 2**(e-k)*(3**(k//2)+2**(k//2)):
                break
            cells.append([k,e])
    rows=[]
    for k,e in cells:
        row=cell_count(k,e)
        rows.append(row)
        pass
        check(not row['integral_hits'],'no ordinary integer numerator in remainder')
    result=dict(tail_start=2048,compared_cells=compared,remaining_cells=cells,
                exact_rows=rows,total_compositions=sum(r['count'] for r in rows),
                elapsed_seconds=time.monotonic()-start)
    pass
    pass

    check(cells==[[3,5],[4,7],[5,8],[6,10],[8,13],[10,16],[17,27]],'exact residual cells')
    check(result['total_compositions']==5317719,'complete residual composition domain')
    check(360*128**14<2**126 and 128<2*(128-14),'one-site tail base and monotonicity')
    for k in range(2,128):
        e=(3**k).bit_length()
        check(2**e-3**k>2**(e-k),'one-site finite remainder')

    return result
