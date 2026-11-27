"""Exact parameter-bearing inverse paths, followed by joint ordinary lifts.

Finite levels and ordinary lifts are not source-closure certificates.
"""
from fractions import Fraction as F
from math import lcm
import json
from closed_source_tests import OUT, require, GO, component
from past_closure_repair import rho
from interface import condition, actual_word

H = (73, 101, 143, 103)
R = (2, 3, 4, 1)
C = (1, 2, 44, 1)
BACK = {}
for (p, a), q in GO.items():
    BACK.setdefault(q, []).append((p, a))


def vp(x, p):
    if not x:
        raise ArithmeticError('zero valuation')
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n


def ternary_class(a, b, precision):
    """Solve a*2**(24*m+3)+b == 0 mod 3**precision, exactly."""
    while precision > 0 and a % 3 == b % 3 == 0:
        a //= 3
        b //= 3
        precision -= 1
    if precision <= 0:
        return (0, 1)
    if a % 3 == 0:
        return None
    if (8*a+b) % 3**min(2, precision):
        return None
    m, period = 0, 1
    for k in range(3, precision+1):
        modulus = 3**k
        hits = [m+period*j for j in range(3)
                if (a*pow(2, 24*(m+period*j)+3, modulus)+b) % modulus == 0]
        require(len(hits) == 1, 'unique ternary lift')
        m, period = hits[0], period*3
    return m, period


def intersect(x, y):
    if x is None or y is None:
        return None
    if x[1] > y[1]:
        x, y = y, x
    return y if y[0] % x[1] == x[0] else None


def phase_class(state):
    delta, alpha, beta, p, q = state
    a = H[p]*F(2)**delta - 17*alpha
    b = -H[q] - 17*beta
    den = lcm(a.denominator, b.denominator)
    return ternary_class(int(a*den), int(b*den), vp(den, 3)+min(R[p],R[q]))


def predecessors(state, mc):
    delta, alpha, beta, p, q = state
    for pp, a in BACK[p]:
        for qq, b in BACK[q]:
            dd = delta-a+b
            al = (2**b*alpha+F(2)**dd)/3
            be = (2**b*beta-1)/3
            # For e+dd >= 3 and e exceeding the dyadic denominator of al,
            # the right native exponent is determined by be modulo eight.
            be8 = be.numerator*pow(be.denominator, -1, 8) % 8
            if (3*be8+1) % (2**(b+1)) != 2**b:
                continue
            old = (dd, al, be, pp, qq)
            cc = intersect(mc, phase_class(old))
            if cc is not None:
                yield old, cc, a, b


def levels(depth):
    root = (0, F(3,17), F(-143,17), 0, 0)
    nodes = [(root, (2,9), ())]
    summaries=[]
    all_levels=[nodes]
    for n in range(depth):
        new=[]
        for s, mc, path in nodes:
            for old, cc, a, b in predecessors(s,mc):
                new.append((old,cc,path+((a,b,old[3],old[4]),)))
        nodes=new
        all_levels.append(nodes)
        summaries.append(dict(depth=n+1,paths=len(nodes),
                              min_delta=min(s[0] for s,mc,path in nodes),
                              max_delta=max(s[0] for s,mc,path in nodes)))
    return summaries,all_levels


def dyadic_selected(mc):
    """t=1, n=3+32*b with b odd: m == 70 mod128."""
    a,mod=mc
    m=a+mod*((70-a)*pow(mod,-1,128)%128)
    return m if m > 0 else m+128*mod


def actual_lift(node):
    s,mc,path=node
    m=dyadic_selected(mc)
    e=24*m+3
    if e > 100000:
        return dict(m=m,e=e,skipped='ordinary replay too large for this test')
    Q=2**e
    L=(3*Q-143)//17
    co=condition(1,m//2)
    require(co['prefix_viable'],'selected forward class')
    # From the oldest past state through the crossing to the negative entry.
    wl=tuple(x[0] for x in path[::-1])+(2,)
    wr=tuple(x[1] for x in path[::-1])+(2,)
    k=len(wl)
    M=(2*Q+103)//17
    residues=[]
    for word,coef,const,p in ((wl,128,1,s[3]),(wr,128*Q,Q-M,s[4])):
        mod=3**(k+R[p])
        cc=pow(2,sum(word),mod)
        target=(3**k*C[p]+rho(word)-cc*const)%mod
        residues.append((target*pow(cc*coef,-1,mod)%mod,mod))
    vc=intersect(*residues)
    require(vc is not None,'the same v supports both pasts')
    v=vc[0]+vc[1]*((co['right_v_mod128']-vc[0])*pow(vc[1],-1,128)%128)
    while v<=0:
        v+=vc[1]*128
    X=1+128*v
    Y=Q*X-M
    oldx=F(2**sum(wl)*X-rho(wl),3**k)
    oldy=F(2**sum(wr)*Y-rho(wr),3**k)
    require(oldx.denominator==oldy.denominator==1,'ordinary oldest pair')
    oldx,oldy=int(oldx),int(oldy)
    require(oldx>0 and oldy>0,'positive oldest pair')
    require(oldx%3**R[s[3]]==C[s[3]],'left phase residue')
    require(oldy%3**R[s[4]]==C[s[4]],'right phase residue')
    require(actual_word(oldx,wl)[0] and actual_word(oldy,wr)[0],'native full past')
    require(actual_word(oldx,wl)[2]==X and actual_word(oldy,wr)[2]==Y,'same entry')
    left=(2,)*3+(1,1,2,2)
    right=(2,)+(1,1,2,2)*(4*m)+(2,)*4+(1,1,2,2)
    require(actual_word(X,left)[0] and actual_word(Y,right)[0],'both forward cuts')
    comp,_=component((e,L,0,0),True)
    require(comp['complete'] and not comp['boundaries'],'finite full inverse component')
    return dict(m=m,e=e,v=str(v),v3=vp(v,3),v_mod128=v%128,
                past_rows_to_seed=len(path),past_debt=e+s[0],
                past_phases=s[3:],left_cut=len(left),right_cut=len(right),
                right_Q=sum(right)-e-6,past_left=''.join(map(str,wl)),
                past_right=''.join(map(str,wr)),component=comp,
                same_actual_pair=True,ordinary_closed_source=False)


def main():
    summaries,ll=levels(10)
    selected=[]
    for depth in (3,4,5,6):
        for node in ll[depth]:
            s,mc,path=node
            selected.append(dict(depth=depth,delta=s[0],p=s[3],q=s[4],
                                 alpha=str(s[1]),beta=str(s[2]),
                                 m_residue=mc[0],m_modulus=mc[1],
                                 backward_pairs=[list(z[:2]) for z in path]))
    # Cheapest genuine simultaneous lift on each mixed orientation.
    candidates=sorted(ll[4],key=lambda node:dyadic_selected(node[1]))
    lifts=[actual_lift(node) for node in candidates[:4]]
    result=dict(levels=summaries,exact_rows=selected,joint_lifts=lifts)
    (OUT/'mixed_ancestry.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
