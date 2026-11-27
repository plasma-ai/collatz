"""Complete coupled-cycle cancellation and exact original-source controls."""
from fractions import Fraction as Q
from math import gcd, lcm, log2
from pathlib import Path
import json
import sys

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
import reset_cores as core
from reset_cores import R, need, source, residue, interval_core, v2, primitive
from reset_cycles import actual_source


def common_odd_content(values):
    den = lcm(*(x.denominator for x in values))
    g = gcd(*(int(x * den) for x in values))
    while g and g % 2 == 0:
        g //= 2
    while g and g % 3 == 0:
        g //= 3
    return g


def coupled(b):
    h, L = b + 3, b + 7
    I, J = [0, R(b+2), R(b+4)], [0, L, 2*L]
    blocks = [(1,k+2) for k in range(b+150)]
    cs, _ = source(blocks, max(I)+max(J))
    y,S,V,u,ab,prim = interval_core(cs,I,J)
    z = lambda k: Q(2**k)*Q(2,3)**R(k)
    a,bb,c,d = (z(h+j) for j in range(4))
    P,QQ = S[L]-1, S[2*L]-S[L]
    need(V == [[P,QQ],[a,bb],[c,d]], 'every interval contains exactly its stated full deposits')
    uu = [a*d-bb*c, QQ*c-P*d, P*bb-QQ*a]
    need(u == uu, 'all three complete cofactors agree')
    need(u[0] == -Q(5,9)*bb*c, 'fixed curvature factor is exact')
    k = max(j for j in range(b+100) if R(j)<=L)
    ell = max(j for j in range(b+100) if R(j)<=2*L)
    Z = lambda m: (3*(m//2)+2*(m%2)) % 5
    t5 = 2 if h%2 == 0 else 3
    predicted_g = 5 if (Z(ell)-(1+t5)*Z(k))%5 == 0 else 1
    cofactor_g = common_odd_content(u)
    need(cofactor_g == predicted_g, 'entire cofactor content away from two and three is one or five')

    H = R(h)+R(h+3)+3
    e2 = R(h+1)+h+1+3
    A0,B0 = (q*3**H/2**e2 for q in ab)
    need(A0.denominator == B0.denominator == 1, 'all coefficient denominators are cleared')
    A0,B0 = int(A0),int(B0)
    need(A0%2 and B0%2, 'the full binary coefficient content is paid exactly')
    g = gcd(A0,B0)
    need(primitive(Q(A0),Q(B0)) == prim, 'the full final coefficient content is retained')
    e = R(b+5)+3*b+20
    bits = e+e2+50
    rho = residue(blocks,bits)
    value = (prim[0]*rho+prim[1])%(1<<bits)
    need(value != 0 and v2(value)==e, 'literal full source confirms the exact primitive valuation')
    need((1<<e)<abs(prim[0])+abs(prim[1]), 'the tested complete gain is negative by an exact integer comparison')

    # Independent residual formula, evaluated with the complete modular tail.
    mod=1<<bits
    modq=lambda x: x.numerator*pow(x.denominator,-1,mod)%mod
    total=(-rho)%mod
    tail_R=(total-modq(S[2*L]))%mod
    tail_E=(total-modq(S[R(h+3)]))%mod
    res=(modq((d*P-c*QQ)*(c+d))
         +modq((d-bb)*P+(a-c)*QQ)*tail_E
         +modq(bb*c-a*d)*tail_R)%mod
    val_ab=(modq(ab[0])*rho+modq(ab[1]))%mod
    need(res==val_ab, 'complete early-tail cancellation agrees with the original cofactor pencil')
    need(res!=0 and v2(res)==e+e2, 'the uncancelled residual has its predicted exact binary order')
    need(v2(ab[0])==v2(ab[1])==e2, 'both raw coefficients have the claimed exact binary order')
    if b>=70:
        need(P<2 and QQ>2*(bb/a)*P, 'uniform real bounds behind sign coherence hold')
        need(ab[0]<0 and ab[1]<0, 'all late primitive coefficients have the same positive orientation')
        need(a*QQ/3 <= abs(ab[0])+abs(ab[1]) <= 11*a*QQ,
             'complete real coefficient norm has the proved two-sided scale')
    if prim[0]>0 and prim[1]>0:
        for C in [1,8,9,63,2943]:
            need(prim[0]+prim[1] <= prim[0]*C+prim[1] <= C*(prim[0]+prim[1]),
                 'conditioning on a positive original integer supplies no norm saving')
    return dict(b=b,I=I,J=J,H=H,binary_content=e2,cofactor_odd_content=cofactor_g,
                final_odd_content=str(g),exact_v=e,positive_coefficients=all(q>0 for q in prim),
                norm_bits=(abs(prim[0])+abs(prim[1])).bit_length(),
                gain=e-log2(abs(prim[0])+abs(prim[1])),
                primitive_a=str(prim[0]),primitive_b=str(prim[1]))


def recorded_source(start,N,p=3,eta=1):
    cs=[]; states=[]; E=0; x=start
    for k in range(N+1):
        c=0
        while x%2 == 0:
            c+=1<<E; E+=1; x//=2
        cs.append(c); states.append((E,x))
        x=(p*x+eta)//2
    need(cs == actual_source(start,N,p,eta), 'complete-block source recording agrees independently')
    return cs,states


def original_controls():
    rows=[]; cycle_roots=[]
    grids=[([0,1],[0,1]),([0,2],[0,3]),([0,3,7],[0,4,9]),
           ([0,5,17,30],[0,7,14,21])]
    for p,eta,start in [(3,1,7),(3,1,62),(3,1,2942),(3,-1,10),(5,1,8)]:
        C=(p-2)*start+eta
        cs,states=recorded_source(start,100,p,eta)
        pairs=[]
        for I,J in grids:
            y,S,V,u,ab,prim=interval_core(cs,I,J,p,eta)
            for j in J:
                val=Q(0)
                for w,i in zip(u,I):
                    E,x=states[i+j]
                    actual=Q(2**(i+j+E)*((p-2)*x+eta),p**(i+j))
                    need(C+S[i+j]==actual, 'complete original-prefix identity uses the same C at every row')
                    val+=w*actual
                need(val==ab[0]*C+ab[1], 'every column shift yields the same original value')
            if prim!=(0,0) and prim[0]*C+prim[1]!=0:
                pairs.append((prim,I,J))
            elif prim!=(0,0):
                cycle_roots.append(dict(p=p,eta=eta,start=start,C=C,I=I,J=J,primitive=list(prim)))
        # Exact repair test: root-aware recombination can recover the original root.
        for j,(pair,I,J) in enumerate(pairs):
            for other,II,JJ in pairs[j+1:]:
                det=pair[0]*other[1]-other[0]*pair[1]
                if not det:
                    continue
                v,w=pair[0]*C+pair[1],other[0]*C+other[1]
                g=gcd(v,w)
                comb=((w*pair[0]-v*other[0])//g,(w*pair[1]-v*other[1])//g)
                need(comb==(det//g,-C*det//g),'source-conditioned root syzygy retains its full integer multiplier')
                need(primitive(Q(comb[0]),Q(comb[1]))==(1,-C),
                     'primitive reduction of the root syzygy is exactly the original root')
                rows.append(dict(p=p,eta=eta,start=start,C=C,pair=[list(pair),list(other)],
                                 grids=[[I,J],[II,JJ]],
                                 values=[v,w],value_gcd=g,root_multiplier=det//g,
                                 primitive=[1,-C]))
                break
            else:
                continue
            break
    need(any(r['start']==62 for r in rows),'a single ordinary original exit realizes the nonroot-pair root-capture test')
    need(any(r['p']==3 and r['eta']==-1 and r['primitive']==[1,-9] for r in cycle_roots),
         'the complete signed-three control retains its original root')
    need(any(r['p']==5 and r['primitive']==[1,-25] for r in cycle_roots),
         'the complete quinary control retains its original root')
    return rows,cycle_roots


def main():
    rows=[coupled(b) for b in list(range(2,41))+[50,60,69,70,80,100]]
    controls,cycle_roots=original_controls()
    data=dict(checks=core.CHECKS,rows=rows,root_capture_controls=controls,cycle_roots=cycle_roots)
    (HERE/'coupled_values.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(dict(checks=core.CHECKS,rows=len(rows),root_capture_controls=len(controls))),flush=True)
    for r in rows:
        if r['b'] in [2,8,20,40,70,100] or int(r['final_odd_content'])>135:
            print(json.dumps({k:v for k,v in r.items() if k not in ['primitive_a','primitive_b']}),flush=True)
    print(json.dumps(controls),flush=True)


if __name__=='__main__':
    main()
