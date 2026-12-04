"""Exact first tests of the single-upper-edge repair and its hypotheses."""
from itertools import product
from pathlib import Path
import json
from transport_checks import Source,Q,Z,need,height,gi,intercept,literals,tail,check_bod
from mixed_polynomial_checks import polynomial

HERE=Path(__file__).resolve().parents[1] / 'output'
ASSETS=HERE.parent / 'assets'
HERE.mkdir(exist_ok=True)

def v2(q):
    q=Q(q)
    need(q!=0,'finite binary valuation')
    return int(abs(q.numerator).bit_scan1())-int(q.denominator.bit_scan1())

def valuations(x,n):
    w=[]
    for _ in range(n):
        e=v2(3*x+1);w.append(e);x=(3*x+1)/Q(2)**e
    return w

def main():
    row=json.loads((ASSETS/'mixed_identity_input.json').read_text())
    src=Source(row['word']);check_bod(src)
    a,b,c=20,86,87;A,B,C=3,1,89
    lo=[A,B,a];hi=[b,c,C]
    W=min(height(src,i) for i in hi)-min(height(src,i) for i in lo)
    H=polynomial(src,(a,b,c),lo,hi,W);L=polynomial(src,(B,A,C),lo,hi,W)
    x=lambda i:Q(src.nums[i],src.D)
    qH=Q(2)**(height(src,c)-height(src,a))
    qL=Q(2)**(height(src,C)-height(src,B))
    D=Q(2)**(height(src,B)-height(src,A))
    gL=L['div'];UH=H['u'];UL=L['u']/gL
    M=(D*src.mu(0,B)-src.mu(0,A))/(D-1)
    BB=(D*intercept(src,B)-intercept(src,A))/(D-1)
    PC=src.mu(b,C)
    need(BB==Q(1,32) and M==Q(69,32),'full lower barycenter coefficients')
    need(UH*qH/2==UL*qL*(D-1)*PC,'actual leading equality')
    need([str(H['u']),str(L['u'])]==['1/24','1/162'], 'actual mixed normalizers')
    need([(H['s'],H['t']),(L['s'],L['t'])]==[(3,1),(1,4)], 'actual mixed contents')
    gam,w0=gi(src,H,L,lo)
    coeff={i:H['polyA'].get(i,0)-L['polyA'].get(i,0) for i in set(lo+hi)}
    tt=min(hi)
    tilde=lambda i:tail(src,i)-src.mu(0,i)/src.mu(0,tt)*tail(src,tt)
    K1=sum((v*(intercept(src,i) if i in lo else -tilde(i)) for i,v in coeff.items()),Q(0))
    need(K1==0, 'bare actual nonvanishing claim fails exactly')
    gap=H['value']-L['value']
    need(abs(gap)>2,'mixed counterexample is not close')
    exact=UH*(qH*M*x(0)/(2*PC)+x(a)-2*x(b)-1)-UL*(x(B)-x(A))
    need(gap==exact,'complete repaired gap identity')
    need(gap < -UH*x(b)/2,'quantitative negative gap bound')
    need(H['s']<=4 and L['s']>=1,'actual valuation bounds')
    # Exact algebraic word obstruction. This is a component certificate,
    # not a search through original canonical comparisons.
    forced=0
    for r in range(1,21):
        # A positive odd b following 1^r,3 is obtained by fixing the residue
        # of k in b+1=2^(r+1)*k: 3^(r+1)*k == 5 (mod 8).
        k=(5*pow(3**(r+1),-1,8))%8
        b0=Q(2)**(r+1)*k-1
        need(valuations(b0,r+1)==[1]*r+[3],'actual upper first defect')
        target=2*b0+1
        need(valuations(target,r+2)==[1]*(r+1)+[2],'forced forbidden exponent')
        forced+=1
    # The -1/4 exception exists if its actual height condition is dropped.
    z1,z2=Q(1,2),Q(5,4)
    need((Q(1,2)*z2-z1)/(Q(1,2)-1)==Q(-1,4),'height relaxation negative control')
    need(Q(3,2)>1,'the 1 edge cannot have a negative actual height increment')
    out=dict(witness_labels=row['labels'],primitive_divisors=[str(H['div']),str(L['div'])],
             actual_units=[str(UH),str(L['u'])],actual_contents=row['contents'],
             barycenter_constant=str(BB),barycenter_slope=str(M),
             K1=str(K1),gap_negative=True,gap_bound_passed=True,forbidden_word_checks=forced,
             height_hypothesis_negative_control=True)
    (HERE/'mixed_single_edge_checks_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)

if __name__=='__main__':main()
