"""Exact native-growth positivity certificates, with primitive clearing retained."""
from fractions import Fraction as F
from math import gcd, lcm, factorial
from flint import fmpz_mat, fmpq_mat, fmpq

from difference_checks import linear_program
from monotone_words import greedy, fast_original
from window_checks import value, product_word
from slab_checks import kernel, convolution, R, delta, words, replay, need
from hankel_paid import native


def native_cone(e,h,K,p,q):
    M=[[p*e[i+j]-q*e[i+j+1] for j in range(K)] for i in range(h)]
    y=e[:h]
    if not any(y):
        b=[0]*K
        C=1
    else:
        result=linear_program([1]*K,A_eq=M,b_eq=y,bounds=(0,None))
        if not result.success:
            # Exact Farkas obstruction to this finite positive construction.
            A=[[M[i][j] for i in range(h)] for j in range(K)]
            out=linear_program([0]*h,A_ub=A,b_ub=[0]*K,
                               A_eq=[y],b_eq=[1],bounds=(None,None))
            need(out.success,'native cone has exact dual candidate')
            # Reconstruct an exact vertex from its active integral equations;
            # separate floating rationalization can destroy zero inequalities.
            active=[y]
            rhs=[1]
            rank=1
            for row in A:
                residual=sum(a*x for a,x in zip(row,out.x))
                if abs(residual)>1e-7*(1+sum(abs(a*x) for a,x in zip(row,out.x))):
                    continue
                nrank=fmpz_mat(active+[row]).rank()
                if nrank>rank:
                    active.append(row)
                    rhs.append(0)
                    rank=nrank
                if rank==h:
                    break
            # A dual face may have lineality. Fix its free coordinates at the
            # proposed binary floating values, then solve the active equations.
            for j in sorted(range(h),key=lambda j:abs(out.x[j])):
                if rank==h:
                    break
                row=[int(i==j) for i in range(h)]
                nrank=fmpz_mat(active+[row]).rank()
                if nrank>rank:
                    active.append(row)
                    rhs.append(F(float(out.x[j])))
                    rank=nrank
            need(rank==h,'full exact active dual system')
            sol=fmpq_mat(active).solve(fmpq_mat([[fmpq(str(a))] for a in rhs]))
            w=[F(str(sol[i,0])) for i in range(h)]
            clear=lcm(*(x.denominator for x in w))
            w=[int(clear*x) for x in w]
            g=gcd(*w)
            w=[x//g for x in w]
            need(sum(a*b for a,b in zip(w,y))>0,'positive starting dual score')
            need(all(sum(w[i]*M[i][j] for i in range(h))<=0 for j in range(K)),
                 'literal native dual inequalities')
            return dict(kind='dual',w=w)
        support=[j for j,x in enumerate(result.x) if x>1e-9]
        basis=kernel([[row[j] for j in support]+[-y[i]] for i,row in enumerate(M)])
        if len(basis)!=1:
            # The five-control has coefficients below floating support
            # tolerance. Obtain a rational proposal and verify it literally.
            from sympy.solvers.simplex import linprog as exact_lp
            _,sol=exact_lp([1]*K,A=[[0]*K],b=[0],A_eq=M,b_eq=y)
            sol=[F(str(a)) for a in sol]
            need(min(sol)>=0 and all(sum(F(a)*x for a,x in zip(row,sol))==y[i]
                                    for i,row in enumerate(M)),
                 'literal rational fallback certificate')
            C=lcm(*(a.denominator for a in sol))
            b=[int(C*a) for a in sol]
        else:
            z=basis[0]
            if z[-1]<0:
                z=[-x for x in z]
            need(z[-1]>0 and min(z[:-1])>=0,'positive rational cone solution')
            C=z[-1]
            b=[0]*K
            for j,x in zip(support,z[:-1]):
                b[j]=x
    common=gcd(C,*b)
    C//=common
    b=[x//common for x in b]
    raw=convolution([-p,q],b)
    raw[0]+=C
    g=gcd(*raw)
    c=[a//g for a in raw]
    need(gcd(C,g)==1 and q**K%g==0,'primitive clearing is entirely q-primary')
    need(all(R(c,e,i)==0 for i in range(h)),'complete native-positive annihilation')
    need(value(c,p,q)==F(C,g)>0,'primitive rational evaluation, full clearing')
    need(g>0 and min(b)>=0,'nonnegative native boundary coefficients')
    return dict(kind='positive',b=b,C=C,primitive_divisor=g,c=c,
                delta=delta(c),phi_num=F(C,g).numerator,phi_den=F(C,g).denominator)


def check_source(row,e,h,p,q,r,v):
    V=replay(v,e,p,q,r)
    Z=[(p-q)*x+r for x in V]
    if row['kind']=='dual':
        return
    c,b,C,g=row['c'],row['b'],row['C'],row['primitive_divisor']
    S=sum(c[j]*Z[j] for j in range(len(c)))
    need(g*S==C*Z[0]+(p-q)*sum(b[j]*e[j] for j in range(len(b))),
         'literal unchanged-source positivity decomposition')
    need(S>0 and S%q**h==0,'native positive nonzero integral state sum')
    phi=F(C,g)
    upper=F(Z[0]+1)*phi+delta(c)*F(q,p)**h
    need(upper>=S>=q**h,'paid source and full tail bound')
    endpoint=sum(b[j]*e[h+j] for j in range(len(b)))
    xi_h=F(q,p)**h*Z[h]
    need(F(S)==phi*xi_h+F(p-q,g)*F(q,p)**h*endpoint,
         'exact nonnegative endpoint decomposition')
    endpoint_upper=F(Z[0]+1)*phi+F(p-q,g)*F(q,p)**h*endpoint
    need(endpoint_upper>=S,'source bound with actual paid endpoint')
    cap=(F(q**h)-delta(c)*F(q,p)**h)/phi
    endpoint_cap=(F(q**h)-F(p-q,g)*F(q,p)**h*endpoint)/phi
    row.update(source_bits=v.bit_length(),state_sum_bits=S.bit_length(),
               cap_num=cap.numerator,cap_den=cap.denominator,
               endpoint=endpoint,endpoint_cap_num=endpoint_cap.numerator,
               endpoint_cap_den=endpoint_cap.denominator)


def tests():
    out=[]
    tapes=words(320)
    for name in ('thue_morse','sqrt_two_fractional_bits','lcg_high_bit'):
        e=tapes[name]
        v=fast_original(e,9,8,0)
        native(v,e,9,8,0)
        for h in (4,8,12,16,24,32):
            for multiple in (2,4):
                K=multiple*h-1
                row=native_cone(e,h,K,9,8)
                row.update(tape=name,h=h,K=K,p=9,q=8)
                check_source(row,e,h,9,8,0,v)
                out.append(row)
    # Clip the initial all-zero window from the strict-difference obstruction.
    for h in (6,16,32):
        full=list(map(int,greedy(h)['word']))
        e=full[h:]
        K=len(e)-h
        for p,q,r in ((9,8,0),(2187,2048,0),(243,128,106),(25,8,12)):
            row=native_cone(e,h,K,p,q)
            row.update(tape='trimmed_monotone_score',h=h,K=K,p=p,q=q)
            v=fast_original(e,p,q,r)
            native(v,e,p,q,r)
            check_source(row,e,h,p,q,r,v)
            out.append(row)
    return out


def periodic_membership():
    out=[]
    for periods,ell in (([3],13),([7,11,13],17)):
        D=len(periods)*(1+sum(P-1 for P in periods))*ell
        e,c=product_word(periods,ell,2*D-1)
        for p,q,r in ((9,8,0),(2187,2048,0),(243,128,106),(25,8,12)):
            # q^D c = C+(qx-p)B; compute B by backward polynomial division.
            raw=[q**D*a for a in c]
            b=[0]*D
            b[-1]=raw[-1]//q
            for j in range(D-1,0,-1):
                need((raw[j]+p*b[j])%q==0,'integer native positive division')
                b[j-1]=(raw[j]+p*b[j])//q
            C=raw[0]+p*b[0]
            need(C>0 and min(b)>=0,'periodic certificate is in the repaired native cone')
            rec=convolution([-p,q],b)
            rec[0]+=C
            need(rec==raw,'complete native representation')
            out.append(dict(periods=periods,ell=ell,D=D,p=p,q=q,
                            C_bits=C.bit_length(),primitive_divisor_exponent=D))
    return out


def guaranteed_width_tests():
    out=[]
    for p,q,r in ((9,8,0),(2187,2048,0),(243,128,106),(25,8,12)):
        for h in (2,4,6):
            B=h*factorial(h-1)*p**(h-1)
            K=1
            while p**K<=B*q**K:
                K+=1
            short=list(map(int,greedy(h)['word']))[h:]
            extra=words(h+K)['lcg_high_bit']
            e=(short+extra)[:h+K]
            v=fast_original(e,p,q,r)
            native(v,e,p,q,r)
            row=native_cone(e,h,K,p,q)
            need(row['kind']=='positive','proved finite-width existence bound')
            check_source(row,e,h,p,q,r,v)
            need(row['C']<=factorial(h)*p**h and max(row['b'])<=factorial(h)*p**(h-1),
                 'literal Cramer bounds on selected basic cone solution')
            row.update(h=h,K=K,p=p,q=q,B=B)
            if (p,q,h)==(2187,2048,6):
                small=native_cone(e,h,8,p,q)
                need(small['kind']=='dual','same admitted original retains short-width obstruction')
                row['same_source_short_dual']=small['w']
                row['same_source_short_K']=8
            out.append(row)
    return out


def sign_and_alphabet_controls():
    p,q=9,8
    e=[]
    Z=[1]
    for _ in range(200):
        a=(-p*Z[-1])%q
        e.append(a)
        Z.append((p*Z[-1]+a)//q)
    out=[]
    E=q-1
    for h in (4,8,16):
        K=2*h-1
        row=native_cone(e,h,K,p,q)
        if row['kind']=='positive':
            c=row['c']
            S=sum(a*z for a,z in zip(c,Z))
            upper=F(Z[0]+E)*value(c,p,q)+E*delta(c)*F(q,p)**h
            need(S>0 and S%q**h==0 and upper>=S>=q**h,
                 'unchanged full-alphabet positive integer control pays both terms')
        row.update(h=h,K=K,source=1,alphabet_max=E)
        out.append(row)
    # Literal native negative fixed point: q*(-1)=p*(-1)+1.
    need(q*(-1)==p*(-1)+1,'negative integer native control')
    c=[-1,1]
    b=[1]
    C=p-q
    raw=convolution([-p,q],b)
    raw[0]+=C
    need(raw==[q*a for a in c] and C*(-1)+(p-q)==0,
         'positive C and b do not imply positive state sum on a negative original')
    return dict(full_alphabet=out,negative=dict(Z0=-1,e=1,C=C,b=b,c=c))
