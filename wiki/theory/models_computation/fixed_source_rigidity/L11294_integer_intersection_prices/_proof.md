---
name: theory/models_computation/fixed_source_rigidity/L11294_integer_intersection_prices/_proof
title: "Exact integer-intersection coordinates with the original source retained"
desc: "Complete CRT and backward identities, the signed survivor symmetry, and Newton differences with their binomial price."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# Exact integer-intersection coordinates with the original source retained

[[theory/models_computation/fixed_source_rigidity/L11294_integer_intersection_prices/_index|L11294]]

***

This is an author-recorded proof. Fix q>=2 a power of two, p>q odd,
c=p-q, beta=q/p and r=p/q. All finite path statements use the recurrence

    q y_(j+1)=p y_j+c e_j, e_j in {0,1}.

The CRT and backward arguments also work for any coprime integers p>q>=2.

## Signed survivors and native classes

In Z_2 the convergent series define the compact set

    C_beta={-(c/p)sum_(j>=0)e_j beta^j : e_j in {0,1}}.

An ordinary integer y belongs to C_beta exactly when its binary recurrence
has an infinite integral path. Indeed, after j steps the finite identity is

    q^j y_j=p^j y+c sum_(i<j)e_i p^(j-1-i)q^i.

If the path is integral, dividing by the odd p^j and letting j tend to
infinity in Q_2 gives the asserted series for y. Conversely a series
representation makes the displayed numerator divisible by q^j in Z_2.
Since that numerator is an ordinary integer, it is divisible in Z, giving
the integral endpoints. Consecutive identities give the recurrence.

Complementing every digit and using (c/p)sum beta^j=1 gives
C_beta=-1-C_beta. Directly, y'_j=-1-y_j satisfies the same recurrence
with e'_j=1-e_j. The constant words retain the signed fixed points 0,-1.
Every other integer is either positive or reflected to a positive integer,
so C_beta intersect Z={0,-1} is equivalent to the absence of positive
ordinary survivors in the all-y domain.

The native sources are smaller domains: y0=c u0+c0 with u0>0 and
(p,q,c0)=(9,8,0),(243,128,106),(2187,2048,0). As gcd(q,c)=1,
the recurrence preserves y_j=c0 modulo c. Reflection sends this class
to -1-c0 modulo c. Thus it exchanges 106 and 8 modulo 115, and 0 and
138 modulo 139; it need not retain the chosen native class. An all-y
exclusion therefore asks for additional residue classes at those ratios.
No converse from a single native exclusion to all-y exclusion is asserted.

## Two-sided cylinders are one complete forward cylinder

Let a past word f_0,...,f_(m-1) and a future word g_0,...,g_(n-1) have
carry banks

    F=sum_(i<m)f_i p^(m-1-i)q^i,
    G=sum_(i<n)g_i p^(n-1-i)q^i.

The full past endpoint identity and the future integrality condition give

    Y=c F q^(-m) mod p^m,
    Y=-c G p^(-n) mod q^n.                         (1)

Take the unique CRT representative R in [0,p^m q^n), and put

    x=(q^m R-c F)/p^m.                            (2)

The first congruence makes x integral. Binary digits give
0<=c F<=p^m-q^m<p^m. Therefore -1<x<q^(m+n), and integrality gives
0<=x<q^(m+n). Substituting (2) into the second congruence yields

    x=-c(p^n F+q^m G)p^(-(m+n)) mod q^(m+n).       (3)

The bank p^n F+q^m G is exactly the bank of the concatenated word.
Thus (3) is its original forward cylinder, with x its least representative.
Replacing R by R+p^m q^n replaces x by x+q^(m+n). This proves a bijection
between the complete congruence classes, including their scales.

For completeness, the full forward congruence implies all intermediate
integrality conditions: reducing it modulo q^j leaves p^(m+n-j) times
the j-prefix numerator, and p is invertible modulo q^j. Hence the
coordinate correspondence does not discard any prefix guard.

For a native class choose u0=(x-c0)c^(-1) modulo q^(m+n) and then a
positive representative. This gives precisely the same native forward
cylinder, since gcd(c,q)=1. Along any positive original its midpoint obeys

    r^m y0<=y_m<r^m(y0+1).                        (4)

This follows from the exact bank and its maximum p^m-q^m. A useful new
intersection estimate must concern these coupled residues inside the
source-determined interval (4). Treating past and future as independent
additional restrictions on y0 would count the same cylinder twice.
The equality itself establishes neither such a distribution bound nor
its impossibility.

## The entire backward history is paid

A positive predecessor of Y must be

    J_e(Y)=(qY-c e)/p.

Its integrality requires Y=0 modulo p for e=0, or Y=-1 modulo p for
e=1. These classes are distinct, so there is at most one branch. A
positive predecessor is at most (q/p)Y<Y. If b(Y) counts positive
backward steps until the first failure, then b(Y) is finite and

    b(Y)<=log_r Y.

Indeed, after b(Y) steps the positive integer endpoint is at least 1
and at most Y/r^b(Y). Along an actual m-step positive path, uniqueness
forces the first m backward steps from y_m to be that path in reverse.
The remaining steps are exactly those from y0. Consequently

    b(y_m)=m+b(y0).                               (5)

Neither the contraction nor this equality supplies an independent
arithmetic restriction on the original forward history.

## Newton carries retain the binomial coefficient price

Now assume p=q+1 and define Delta f_j=f_(j+1)-f_j. The recurrence gives

    e_j=q Delta y_j-y_j,
    Delta^M e0=q Delta^(M+1)y0-Delta^M y0.

It follows by induction that t0=y0 and

    t_(M+1)=(t_M+Delta^M e0)/q

give exactly t_M=Delta^M y0, as long as the finite prefix supplies the
needed digits. For y0>0, the elementary estimate |Delta^M e0|<=2^M gives

    |t_M|<=y0/q^M+sum_(j=0)^(M-1)2^j/q^(M-j)
          =y0/q^M+(2^M-q^(-M))/(2q-1).            (6)

This is an exponentially growing bound, not an integer-vanishing estimate.
Nor does positivity of the original orbit imply positivity of its
differences. At p/q=9/8 take

    y0=891711488, N=2y0-5=1783422971,
    e0...e15=0000100010010101.

The recurrence gives sixteen integral positive steps at this unchanged
physical original, while Delta^10 y0=-15. The evidence reconstructs every
endpoint and the difference directly from these exact inputs. The Newton
recursion introduces no second independent ordinary source; any stronger
estimate on these differences would need an additional argument.

## Controls and scope

All three identities retain the genuine infinite positive 3/2 control.
For that ratio, every positive integer has exactly one binary integral
next step. Hence a positive-survivor exclusion cannot follow from these
identities alone. The signed points 0,-1 also remain. The 3x-1 cycles at
5 and 17 have native ratios but the opposite carry sign and positive
chart; the 5x+1 cycles at 13 and 17 have multiplier 125/128<1, outside
p>q. These are the existing full-cycle controls, not new exceptions.

The finite evidence enumerates moving-source cylinders only as algebraic
tests. The unresolved estimate must apply to every relevant prefix and
endpoint of one unchanged positive native original.
