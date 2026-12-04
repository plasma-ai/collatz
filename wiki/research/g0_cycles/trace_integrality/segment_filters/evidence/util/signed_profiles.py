"""Source-relative prefix moves, tested in the full 5-primary quotient."""
from balance_limits import F, Y, need, rho, states, period, polynomial, prefixes, HERE
from math import gcd, lcm
from itertools import product
import json
import sympy as sp

def main():
    original=sum(([1,1]+[2]*t for t in (2,3,4,5,6)),[])
    rotation=3
    e=original[rotation:]+original[:rotation]
    K,A=len(e),sum(e);D=2**A-3**K
    b=D//gcd(D,rho(e));xs=states(e,b)
    need(D==920008774747975 and b==36800350989919,'retained source parameters')
    need(all(x>0 and x.denominator==1 and x.numerator%2 for x in xs),'actual positive odd source')
    need(all(3*xs[i]+b==2**e[i]*xs[(i+1)%K] for i in range(K)),'all original source rows')
    z={i for i in range(K) if e[i-1]==e[i]==1}
    h=[int(i in z) for i in range(K)]
    f=[e[i]+h[(i+1)%K]-h[i] for i in range(K)]
    W=[F(2**s) for s in prefixes(e)]
    C=[w*x for w,x in zip(W,xs)]
    U0=[w*2**t for w,t in zip(W,h)]
    J0=[u*((3*x-b)/5 if i in z else (6*x-b)/5) for i,(u,x) in enumerate(zip(U0,xs))]
    def shift(a):return a[1:]+[2**A*a[0]]
    need([a+2*c for a,c in zip(shift(U0),U0)]==[6*w for w in W],'virtual forcing source identity')
    need([a+2*c for a,c in zip(shift(J0),J0)]==[6*c for c in C],'virtual cofactor source identity')
    need([a-3*c for a,c in zip(shift(J0),J0)]==[b*u for u in U0],'virtual exact forcing')
    need(all((5*j).denominator==1 for j in J0),'entire actual virtual cofactor integral after five')
    G=sp.Poly(Y**K-2**A,Y,domain=sp.QQ)
    inv=sp.invert(polynomial(f),G)
    L=lcm(*(int(c.q) for c in inv.all_coeffs()))
    small=L
    for p in sp.factorint(D):
        while small%p==0:small//=p
    bad=L//small
    need(bad==25,'full inverse bad denominator exactly 25')
    roots=[a for a in range(25) if a%5==3 and int(polynomial(f).eval(a))%25==0]
    need(len(roots)==1,'unique simple source root modulo 25')
    beta=roots[0]
    need(int(G.eval(beta))%25==0,'period polynomial vanishes at lifted source root')
    need(int(polynomial(f).diff().eval(beta))%5!=0,'simple source root')
    quotient,remainder=sp.div(polynomial(f),sp.Poly(Y-beta,Y,domain=sp.QQ))
    need(int(remainder.nth(0))%25==0,'factor source modulo 25')
    need(sp.gcd(sp.Poly(quotient,Y,modulus=5),sp.Poly(G,Y,modulus=5)).degree()==0,
         'remaining source factor is a unit modulo 25')
    need(int(G.diff().eval(3))%5==0,'period-dividing-prime derivative condition')
    need(sp.rem(polynomial(e)*inv,G)==sp.Poly((Y+2)/6,Y,domain=sp.QQ),'source baseline filter')
    N=[int(inv.nth(i)*L) for i in range(K)]
    # Each integer forcing polynomial is tested before rational reconstruction.
    mod=5*bad
    def roll(v):
        return [(2**A*v[-1])%mod]+v[:-1]
    powers=[N]
    for i in range(1,K):powers.append(roll(powers[-1]))
    def signature(co):
        return tuple(c%bad for c in co)+(sum(c*pow(-2,i,mod) for i,c in enumerate(co))%mod,)
    def add(a,b):return tuple((x+y)%(bad if i<K else mod) for i,(x,y) in enumerate(zip(a,b)))
    s=prefixes(e)
    # At every boundary 12 or 21, swapping the letters changes one prefix.
    moves=[]
    for j in range(1,K):
        if (e[j-1],e[j])==(1,2):d=1
        elif (e[j-1],e[j])==(2,1):d=-1
        else:continue
        delta=2**s[j] if d==1 else -2**(s[j]-1)
        sig=signature([delta*c for c in powers[K-1-j]])
        scalar=(delta*pow(beta,K-1-j,25)%25,
                delta*(K-1-j)*pow(3,K-2-j,5)%5 if j<K-1 else 0)
        moves.append((j,d,sig,scalar))
    need(len(moves)==10,'ten independent boundary swaps')
    hits=[];safe=0;strict=0;safe_rows=[]
    for bits in product((0,1),repeat=len(moves)):
        sig=(0,)*(K+1);hh=[0]*K
        sc=[0,0]
        for t,(j,d,sg,scalar) in zip(bits,moves):
            if t:hh[j]=d;sig=add(sig,sg)
            if t:sc=[(sc[0]+scalar[0])%25,(sc[1]+scalar[1])%5]
        need((not any(sig))==(not any(sc)),'two scalar conditions reproduce complete vector signature')
        if any(sig):continue
        safe+=1
        v=[e[i]+hh[(i+1)%K]-hh[i] for i in range(K)]
        need(set(v)<={1,2},'simultaneous swaps remain binary')
        ys=states(v,b)
        need(all(y.denominator==1 for y in ys),'safe target integral')
        Q=sp.rem(polynomial(v)*inv,G)
        coeff=[F(Q.nth(i)) for i in range(K)]
        q5=sum(c*(-2)**i for i,c in enumerate(coeff))/5
        den=lcm(*(c.denominator for c in coeff),q5.denominator)
        need(gcd(D,den)==1,'full-D certificate')
        is_strict=period(v)>1 and (period(v),max(ys))<(K,max(xs))
        safe_rows.append(dict(heights=hh,word=v,period=period(v),maximum=str(max(ys)),strict=is_strict))
        if not is_strict:continue
        strict+=1
        # Replay all forcing and state coordinates, including closure.
        U=list(U0);J=list(J0)
        V=[F(0)]*K;H=[F(0)]*K
        for c in coeff:
            V=[a+c*u for a,u in zip(V,U)];H=[a+c*j for a,j in zip(H,J)]
            U=U[1:]+[2**A*U[0]];J=J[1:]+[2**A*J[0]]
        need(V==[2**a for a in prefixes(v)],'full literal forcing')
        need(H==[a*y for a,y in zip(V,ys)],'full cofactor')
        need(all(3*ys[i]+b==2**v[i]*ys[(i+1)%K] for i in range(K)),'all target rows')
        ones={i for i,a in enumerate(v) if a==1}
        contained=[j for j in range(K) if {(i-j)%K for i in z}<=ones]
        covered=set().union(*({(i-j)%K for i in z} for j in contained)) if contained else set()
        outside=covered!=ones
        need(outside,'strict witnesses escape every zero union, including rotations')
        hits.append(dict(word=v,heights=hh,period=period(v),maximum=str(max(ys)),
                         coefficients=list(map(str,coeff)),negative=sum(c<0 for c in coeff),
                         support=sum(c!=0 for c in coeff),states=list(map(str,ys)),
                         coefficient_denominator=str(lcm(*(c.denominator for c in coeff))),
                         at_minus_two_over_five=str(q5),contained_shifts=contained,outside_all_zero_unions=outside))
    out=dict(source_original=original,source=e,rotation=rotation,K=K,A=A,D=D,b=b,E=25,
             source_maximum=str(max(xs)),bad_inverse_denominator=bad,
             coefficient_modulus=bad,at_minus_two_modulus=mod,
             modulo_five_source_gcd=str(sp.gcd(sp.Poly(polynomial(f),Y,modulus=5),sp.Poly(G,Y,modulus=5)).as_expr()),
             beta=beta,
             moves=[dict(position=j,height=d,signature=sig,scalar_charge=scalar) for j,d,sig,scalar in moves],
             count=2**len(moves),full_safe=safe,strict=strict,hits=hits,safe_rows=safe_rows)
    pair=next(r for r in hits if sum(t!=0 for t in r['heights'])==2)
    need(pair['heights'][6]==-1 and pair['heights'][21]==1,'two-height witness')
    delta=polynomial(pair['word'])-polynomial(e)
    need(delta==sp.Poly(512*Y**8*(2**25-Y**15),Y,domain=sp.QQ),'sparse exact repair identity')
    need(period(e)==30 and pair['period']==30,'original primitive periods')
    out['minimal_pair']=dict(positions=[6,21],heights=[-1,1],
                             prefix_source=[s[6],s[21]],delta=str(delta.as_expr()),
                             target_maximum=pair['maximum'],target_word=pair['word'],
                             source_maximum_position=xs.index(max(xs)),
                             target_maximum_position=states(pair['word'],b).index(max(states(pair['word'],b))))
    (HERE/'signed_profiles.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k not in ('hits','moves','source','source_original','safe_rows')},flush=True)
    print('scalar charges',[(j,d,scalar) for j,d,sig,scalar in moves],flush=True)
    for h in hits:print({k:h[k] for k in ('heights','word','period','maximum','negative','contained_shifts')},flush=True)

if __name__=='__main__':main()
