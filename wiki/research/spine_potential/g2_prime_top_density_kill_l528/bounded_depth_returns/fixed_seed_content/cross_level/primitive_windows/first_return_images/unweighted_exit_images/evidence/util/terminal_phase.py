"""Literal terminal-phase comparison on the actual ECCE exit family.

No completion conjecture is assumed: every terminal path is constructed.
The original x and shifted z=x+1 norms are both retained.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys

from first_return import val2, pairs, form
from second_zero import exceptional_row


def valuation(n,p):
    if n==0:
        return 10**9
    n=abs(n); v=0
    while n%p==0:
        v+=1; n//=p
    return v


def original(n,steps=None):
    z=n; a=1; C=0; o=0
    out=[dict(x=z,a=a,C=C,o=o)]
    for j in range(2000 if steps is None else steps):
        if z%2:
            a*=3; C=3*C+2**j; o+=1; z=(3*z+1)//2
        else:
            z//=2
        out.append(dict(x=z,a=a,C=C,o=o))
        if steps is None and z==1:
            return out
    if steps is None:
        raise AssertionError('Unresolved finite path; do not assume completion')
    return out


def clear(center):
    z=center; word=[]
    for _ in range(2000):
        if z.denominator==1:
            return int(z),word
        odd=z.numerator%2
        word.append(odd)
        z=(3*z+1)/2 if odd else z/2
    raise AssertionError('Unresolved literal clearing')


def panel(n):
    op=original(n)
    hp=original((n-1)//2,len(op))
    ds=[val2(x['x']+1) for x in op]
    pd=[all(3*ds[j]-2*(j-i)<=3*ds[i] for j in range(i,len(ds)))
        for i in range(len(ds))]
    bank=[]
    for t in range(len(op)-1):
        N=t+1
        X,Y=op[N]['x'],hp[t]['x']
        s,r=op[N]['o'],hp[t]['o']
        a=s-r
        if a<=0:
            continue
        center=Y-Q(X,3**a)
        if center<=0:
            continue
        if not (center.denominator == 3 ** a):
            raise AssertionError('Failed obligation: center.denominator == 3 ** a')
        M,word=clear(center)
        if not (sum(word) == a):
            raise AssertionError('Failed obligation: sum(word) == a')
        tail=original(M)
        phase_r=len(tail)-1
        phase_b=tail[-1]['o']
        bank.append(dict(t=t,N=N,X=X,Y=Y,s=s,C=op[N]['C'],a=a,
                         center=str(center),k=len(word),M=M,word=word,
                         terminal_path=[x['x'] for x in tail],
                         phase_r=phase_r,phase_b=phase_b,
                         tau=phase_r-2*phase_b,pd=pd[N],depth=ds[N],
                         floor=min(x['x'] for x in op[:N+1])>=n))
    return bank,op


def comparison(n,i,j,balanced):
    if not balanced and i['M']!=j['M']:
        return None
    ki=i['k']+(i['tau'] if balanced else 0)
    kj=j['k']+(j['tau'] if balanced else 0)
    Ki,Kj=i['t']+ki,j['t']+kj
    d=Kj-Ki; dp,dm=max(d,0),max(-d,0)
    O=j['s']-i['s']; L=j['N']-i['N']
    C=(j['C']-3**O*i['C'])//2**i['N']
    if not (j['C'] == 3 ** O * i['C'] + 2 ** i['N'] * C):
        raise AssertionError("Failed obligation: j['C'] == 3 ** O * i['C'] + 2 ** i['N'] * C")
    Delta=2**dp-2**dm*3**O
    A=3**i['s']*Delta
    B=Delta*i['C']-2**(i['N']+dm)*C
    E=A*n+B
    if not (E == 2 ** (i['N'] + dp) * i['X'] - 2 ** (j['N'] + dm) * j['X']):
        raise AssertionError("Failed obligation: E == 2 ** (i['N'] + dp) * i['X'] - 2 ** (j['N'] + dm) * j['X']")
    if not A and not B:
        return None
    if not (O > 0 and E):
        raise AssertionError('Failed obligation: O > 0 and E')
    rho=min(i['s'],valuation(B,3))
    gamma=gcd(abs(Delta),C)
    gamma//=2**valuation(gamma,2)
    g=gcd(A,B)
    if not (g == 3 ** rho * gcd(abs(Delta), 2 ** (i['N'] + dm) * C)):
        raise AssertionError("Failed obligation: g == 3 ** rho * gcd(abs(Delta), 2 ** (i['N'] + dm) * C)")
    if not (g // 2 ** valuation(g, 2) == 3 ** rho * gamma):
        raise AssertionError('Failed obligation: g // 2 ** valuation(g, 2) == 3 ** rho * gamma')
    ap,bp=A//g,B//g
    N=val2(E)-valuation(g,2)
    if ap<0:
        ap,bp=-ap,-bp
    out=dict(t=[i['t'],j['t']],M=[i['M'],j['M']],k=[i['k'],j['k']],
             kappa=[ki,kj],O=O,deposit=C,Delta=Delta,rho=rho,gamma=gamma,
             full_gcd=g,primitive_x=[ap,bp],precision=N,
             Qx=Q(2**N,abs(ap)+abs(bp)),
             primitive_z=[ap,bp-ap],Qz=Q(2**N,abs(ap)+abs(bp-ap)),
             pair_price=2**dp+2**dm,
             pd_shallow=i['pd'] and j['pd'] and max(i['depth'],j['depth'])<=3,
             floor=i['floor'] and j['floor'])
    if balanced:
        target=max(i['phase_b'],j['phase_b'])
        ri=i['phase_r']+2*(target-i['phase_b'])
        rj=j['phase_r']+2*(target-j['phase_b'])
        if not (j['t'] + j['k'] + rj - (i['t'] + i['k'] + ri) == d):
            raise AssertionError("Failed obligation: j['t'] + j['k'] + rj - (i['t'] + i['k'] + ri) == d")
        out['balanced_phase']=dict(lengths=[ri,rj],odd_counts=[target,target],
                                    K=[i['t']+i['k']+ri,j['t']+j['k']+rj])
    return out


def serial(row):
    if row is None:
        return None
    return {k:str(v) if isinstance(v,Q) else v for k,v in row.items()}


def main(path):
    # Check the specified comparison before testing the family.
    bank,_=panel(27)
    by={x['t']:x for x in bank}
    control=comparison(27,by[10],by[14],True)
    if not (control['primitive_x'] == [1215, -37]):
        raise AssertionError("Failed obligation: control['primitive_x'] == [1215, -37]")
    if not (control['Qx'] == Q(8192, 313)):
        raise AssertionError("Failed obligation: control['Qx'] == Q(8192, 313)")
    results=[]
    total_pairs=0
    total_lifts=0
    anchors=[]
    for K,w in ((3,2),(3,20),(9,2),(9,20),(9,722)):
        y=(2**(K+4)*(w-1)-2)//9
        anchors.append((K,w,y-1,0))
    for n in (11,17,4591,6811):
        op=original(n)
        for T,x in enumerate(op):
            y=x['x']+1
            if y%2 or val2(9*y+2)<7:
                continue
            k=val2(9*y+2)
            anchors.append((k-4,1+(9*y+2)//2**k,n,T))
            break
    for K,w,n,T in anchors:
        k=K+4
        y=(2**k*(w-1)-2)//9
        z=n+1
        aT,ET,landing=pairs(z,T)[-1]
        if not (landing == y and 9 * y == 2 ** k * (w - 1) - 2):
            raise AssertionError('Failed obligation: landing == y and 9 * y == 2 ** k * (w - 1) - 2')
        m,C0,D=9*aT,9*ET+2**(T+1),2**(T+k)
        if not (m * z + C0 == D * (w - 1)):
            raise AssertionError('Failed obligation: m * z + C0 == D * (w - 1)')
        bank,op=panel(n)
        raw=[]; phase=[]; lifted=[]
        for i,j in combinations(bank,2):
            rr=comparison(n,i,j,False)
            pp=comparison(n,i,j,True)
            if rr:
                raw.append(rr)
            if not pp:
                continue
            phase.append(pp)
            total_pairs+=1
            A,Bz=pp['primitive_z']
            if A%2==0 or pp['precision']<T+k:
                continue
            scalar=m//gcd(m,A)
            u=scalar*A//m
            v=scalar*(A*z+Bz)//D-(w-1)*u
            cc=exceptional_row(K,w,u,v)
            pr=pairs(y,k+2)
            if not (form(cc, pr) == (9, -9 * y)):
                raise AssertionError('Failed obligation: form(cc, pr) == (9, -9 * y)')
            aa,bb=form(cc,pr,1)
            full=(aa*aT,aa*ET+2**T*bb)
            if not (full == (scalar * A, scalar * Bz)):
                raise AssertionError('Failed obligation: full == (scalar * A, scalar * Bz)')
            if not (gcd(*full) == scalar):
                raise AssertionError('Failed obligation: gcd(*full) == scalar')
            Bprice=sum(map(abs,cc))
            lifted.append(dict(t=pp['t'],M=pp['M'],kappa=pp['kappa'],
                               scalar=scalar,price=Bprice,coefficients=cc,
                               primitive_x=pp['primitive_x'],primitive_z=[A,Bz],
                               precision=pp['precision'],Qx=str(pp['Qx']),Qz=str(pp['Qz']),
                               rho=pp['rho'],gamma=pp['gamma'],pair_price=pp['pair_price'],
                               pd_shallow=pp['pd_shallow'],floor=pp['floor']))
            total_lifts+=1
        def best(rows,predicate):
            eligible=[x for x in rows if predicate(x)]
            return serial(max(eligible,key=lambda x:x['Qx'])) if eligible else None
        chosen_lifts=sorted(lifted,key=lambda x:Q(x['Qx']),reverse=True)[:2]
        eligible_lifts=[x for x in lifted if x['pd_shallow'] and x['floor']]
        best_pd_floor_lift=max(eligible_lifts,key=lambda x:Q(x['Qx'])) if eligible_lifts else None
        results.append(dict(K=K,w=w,z=z,n=n,anchor=y,T=T,
                            input_path=[x['x'] for x in op],bank=bank,
                            counts=dict(centers=len(bank),same_landing=len(raw),balanced=len(phase),
                                        balanced_shallow_pd=sum(x['pd_shallow'] for x in phase),
                                        balanced_floor=sum(x['floor'] for x in phase),
                                        balanced_pd_floor=sum(x['pd_shallow'] and x['floor'] for x in phase),
                                        shifted_odd_lifts=len(lifted),
                                        shifted_odd_pd_floor_lifts=len(eligible_lifts)),
                            same_landing_best=best(raw,lambda _:True),
                            balanced_best=best(phase,lambda _:True),
                            same_landing_pd_best=best(raw,lambda x:x['pd_shallow']),
                            balanced_pd_best=best(phase,lambda x:x['pd_shallow']),
                            same_landing_pd_floor_best=best(raw,lambda x:x['pd_shallow'] and x['floor']),
                            balanced_pd_floor_best=best(phase,lambda x:x['pd_shallow'] and x['floor']),
                            best_pd_floor_lift=best_pd_floor_lift,
                            floor_best=best(phase,lambda x:x['floor']),
                            lifted_rows=chosen_lifts))
    Path(path).write_text(json.dumps(dict(reference_control=serial(control),
                                         balanced_pairs=total_pairs,lifts=total_lifts,
                                         exit_family=results),indent=2)+'\n')
    print(f'PASS: {total_pairs} balanced exit-family pairs, {total_lifts} exact paid same-row lifts.')
    for x in results:
        print(json.dumps(dict(n=x['n'],**x['counts'],
                              best_pd_Q=None if x['balanced_pd_best'] is None else x['balanced_pd_best']['Qx'],
                              best_floor=x['floor_best'])))


if __name__=='__main__':
    main(sys.argv[1])
