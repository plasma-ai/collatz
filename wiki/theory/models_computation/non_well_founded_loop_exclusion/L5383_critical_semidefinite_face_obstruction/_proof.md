---
name: theory/models_computation/non_well_founded_loop_exclusion/L5383_critical_semidefinite_face_obstruction/_proof
desc: "Carry identities remove strict even descent; a variance bound and explicit integer segments remove strict odd descent."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5383_critical_semidefinite_face_obstruction/_proof

All orders in this proof are positive-semidefinite orders. Write a letter as

    U(x,y,z)=(a_U x+2b_U y+c_U z, d_U y+e_U z, g_U z).

A map of this form is positive precisely when

    G_U=((a_U,b_U,d_U),(b_U,c_U,e_U),(d_U,e_U,g_U)) >=0.       (1)

For g_U>0, apply the output determinant condition to x=y^2/z
and use the Schur complement of g_U in G_U. Increasing x preserves
positivity because a_U>=0. For g_U=0, positivity forces d_U=e_U=0,
and the remaining requirement is positivity of ((a_U,b_U),(b_U,c_U)).
This proves (1), including the singular case.

## 1. Each carry can have only one scalar slack

A positive map of this triangular form has nonnegative a and g.
Sum the six carry differences. The sum is

    (A+B+C)(F+T)-(F+T)(A+B+C).

Its a and g coefficients are zero, since the corresponding scalar
diagonal products commute. Hence every individual carry difference
has a=g=0. By (1), a positive map with a=g=0 has b=d=e=0
and c>=0. Thus all carries are exact in a,b,d,e,g; only c may
have slack. In particular there are common ternary coefficients

    a_A=a_B=a_C=alpha,  g_A=g_B=g_C=gamma.             (2)

The even output functional has matrix ((0,b_F),(b_F,c_F)).
Its positivity gives b_F=0 and c_F>=0. Put

    p=d_F, q=d_T, b=b_T, e=e_F.

Positivity of F gives |p|<=1. If p=1, (1) also gives e=0.
The b coefficient in AF=FA gives

    b_A(p-1)=0,

so b_A e=0 in every case. The c coefficient in AF-FA is therefore

    c_F(alpha-gamma)>=0.                            (3)

Positivity of the odd output functional gives alpha<=1.
The z coordinate of any leading-unit boundary comparison, evaluated
at X_* with z_*>0, gives gamma>=1.

## 2. Strict even descent is impossible

Suppose c_F>0. Equations (2)--(3) force alpha=gamma=1.
The odd output functional now has zero upper diagonal, so

    b_C=b,  c_C<=c_T.                               (4)

Write u=d_A, v=d_B, w=d_C. If b=0, or if p=1 and hence e=0,
the x coordinate of C(X_*)-TF(X_*) is at most -c_F z_*<0.
This contradicts its positivity. It remains to consider b!=0 and p!=1.

The exact b coefficients of AF, CF, BF, AT, BT and CT, in that order,
give

    b_A=0, b_B=bp, u=p^2, v=1-p, bpq=0, w=q.        (5)

If p!=0, then q=0. The exact d coefficient of BF=TA gives
vp=qu=0, hence v=0 and p=1, a contradiction. Therefore p=0.
Now u=0 and v=1. The exact d coefficient of AT=TB gives
uq=qv, so q=0 and w=0.

Consequently B has a_B=g_B=d_B=1 and b_B=0. By (1), e_B=0.
The exact e coefficient of BF=TA then gives e_T=e.
The bottom diagonal of B(X_*)-F^2(X_*) is zero. A positive-semidefinite
matrix with a zero diagonal has zero off-diagonal, so this boundary gives

    y_*=e z_*.                                     (6)

In general, using (4), the x coordinate of C(X_*)-TF(X_*) is at most

    -c_F z_*+2b[(1-p)y_*-e z_*].

With p=0 and (6), this is -c_F z_*<0, the final contradiction.
Thus c_F=0. Together with b_F=0, this says R(F-I)=0.

This part uses only z_*>0, not positive definiteness of X_*.

## 3. A positive variance is preserved on canonical states

For either binary letter, a=g=1. When z>0 define

    h(x,y,z)=x-y^2/z.

Equation (1), by a Schur complement, gives

    ((1-d^2,b-de),(b-de,c-e^2)) >=0.

It follows directly that

    h(U(X))-h(X)
      =(1-d^2)y^2/z+2(b-de)y+(c-e^2)z >=0.          (7)

All binary canonical states have z=z_* and h>=h_*>0,
where h_*=h(X_*). In particular they are positive definite.

Let D(X)=a x+2b y+c z be any fixed nonzero positive functional on K.
If a>0, completing the square gives, on these states,

    D(X)=a h+(a/z_*)(y+(b/a)z_*)^2+(c-b^2/a)z_*
          >= a h_*>0.

If a=0, positivity gives b=0 and c>0, so D(X)=c z_*>0.
Every such D therefore has a uniform positive lower bound on the
canonical states, even if their smallest eigenvalues tend to zero.

## 4. Strict odd descent contradicts explicit integer segments

The carry and boundary comparisons imply

    X(2n)=F X(n), X(2n+1)=T X(n),
    X(3n+d)<=N_d X(n), n>=1, d=0,1,2,

where X(1)=X_* and N_0=A,N_1=B,N_2=C. This follows by pushing each
ternary digit left through the finite binary numeral and then applying
its leading-unit rule. Each context is a positive map. Thus H(n)=R X(n)
is weakly decreasing under the shortcut Collatz map on n>1, and

    H(2m+1)-H(3m+2)>=R(T-C)X(m).                    (8)

Suppose the odd functional in (8) is nonzero. Section 3 supplies a
uniform delta>0 for every positive integer m.

Since c_F=b_F=0, positivity of F also forces e_F=0. Hence

    F^k(X_*)=(x_*,p^k y_*,z_*),  |p|<=1.

For n_j=2^(2j)+1, j>=1, its finite canonical numeral gives

    H(n_j)=R T F^(2j-1)(X_*)
           <=x_*+2|b_T y_*|+c_T z_*=:K_0.           (9)

There is an actual positive-integer trajectory with j consecutive
odd-even pairs:

    3^s 2^(2(j-s))+1  ->  3^(s+1)2^(2(j-s)-1)+2
       -> 3^(s+1)2^(2(j-s-1))+1,   0<=s<j.

Every displayed first value is odd and at least 5; every middle value
is even. The endpoint is 3^j+1. No step passes through 1.
Equations (8)--(9) yield

    K_0>=H(n_j)>=H(3^j+1)+j delta>=j delta,

which is impossible for unbounded j. Thus R(T-C)=0 as well.

## Scope and controls

The proof concerns positive maps on the full semidefinite cone,
positive-definite initial X_*, the specified output, and unit binary
a and g coefficients. It makes no claim about all cone orders.
The integer trajectory in Section 4 uses the +1 map and exact ordinary
integer size; its starting binary length grows while its interpreted
value remains bounded. It is not a 2-adic or rational-cycle argument.
The native 3x-1 and 5x+1 rewrite loops cannot have a sound strict
interpretation either; this obstruction supplies no certificate for
them or for the target system.
