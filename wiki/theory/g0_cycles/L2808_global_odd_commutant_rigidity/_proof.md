---
name: theory/g0_cycles/L2808_global_odd_commutant_rigidity/_proof
desc: "The 2-adic singularity, expanding integer inverse chains and polynomial coefficient identities give global rigidity."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2808_global_odd_commutant_rigidity/_proof

***

## The singularity

First suppose only that f:O->O is continuous, positive integer preserving,
and globally commuting as in the statement. Put a=-1/3. If f(a) is not a,
continuity gives a neighborhood of a whose image avoids a. For arbitrary
y in O, put r_n=(2^n y-1)/3. These are odd 2-adic numbers different from a,
converge to a, and satisfy U(r_n)=y. For sufficiently large n both U at r_n
and U at f(r_n) are continuous. Approximation by positive odd integers
extends the commutation identity to r_n. Consequently

    f(y)=U(f(r_n)) -> U(f(a)).

The right side is independent of y, so f is constant. Thus every nonconstant
f fixes a. A constant positive integer commutant has value c satisfying
(2^e-3)c=1, and hence c=1 and e=2. No expression U(a) has been used.

For nonconstant 1-Lipschitz f, comparison with a gives

    e(f(n)) >= e(n),      e(n)=v_2(3n+1).                 (1)

## Integer inverse chains

Fix any positive odd integer x_0 coprime to 3. Construct indefinitely

    x_h=(2^a_h x_(h-1)-1)/3,       4<=a_h<=9,

with x_h again coprime to 3. As a runs through six consecutive exponents,
2^a x_(h-1) runs through all units modulo 9; choose residue 4 or 7. Then
x_h is a positive odd integer, U(x_h)=x_(h-1), its exact exponent is a_h,
and x_h>=5x_(h-1).

Set y_h=f(x_h), b_h=e(y_h), delta_h=b_h-a_h. Commutation and (1) give

    y_h=(2^b_h y_(h-1)-1)/3,      delta_h>=0,
    y_h>=5y_(h-1).

For R_h=y_h/x_h, dividing these two inverse equations gives

    R_h >= 2^delta_h R_(h-1) (1-1/(16y_(h-1))).

Every factor is positive. The elementary inequality product(1-t_j)>=1-sum(t_j)
for 0<=t_j<=1 and y_(h-1)>=5^(h-1) imply

    R_h >= (59/64)R_0 2^(delta_1+...+delta_h),            (2)

because sum_(h>=1)1/(16*5^(h-1))=5/64. The growth hypothesis gives R_h<=C+B.
Thus the nonnegative integer exponent sum in (2) is bounded and eventually
delta_h=0. Choose H after its last increase. For every t>=1,

    y_(H+t)-x_(H+t)
      = 2^(a_(H+1)+...+a_(H+t)) (y_H-x_H)/3^t.

Both sides are integers, so 3^t divides the fixed integer y_H-x_H for every
t. Hence y_H=x_H. Applying U^H yields f(x_0)=x_0. Positive odd integers
coprime to 3 are dense in O by the Chinese remainder theorem. Continuity
therefore gives f=id on O. Together with the constant case this proves the
first assertion.

Without the growth hypothesis, the same argument shows that a nonconstant
commutant moving x_0 has f(x_h)/x_h tending to infinity along every inverse
chain of this form. This is a necessary growth condition, not a construction.

## Finite synchronous machines

A synchronous binary Mealy map reads and emits one low-order bit per step,
and is 1-Lipschitz. For a positive input n of binary length L, its input
tail after L steps is zero. With s states, at most s transient states precede
the ensuing zero-input loop. Positive integer output requires that loop to
emit only zeros. Thus f(n)<2^(L+s)<=2^(s+1)n. The preceding theorem applies
at every finite state count. No census of bounded state counts is needed.

## Polynomial repair

Let F in Q[x] satisfy the polynomial assertion and have degree r>=1. At any
positive odd n, both e(n)=a and e(F(n))=b are finite and locally constant
in the 2-adic topology. Rational polynomial evaluation is continuous, so
there is an arithmetic progression modulo a power of two with these fixed
values. Its infinitely many positive terms give the polynomial identity

    F((3x+1)/2^a)=(3F(x)+1)/2^b.

Leading coefficients imply 3^(r-1)=2^(ar-b), so r=1 and b=a. Writing F(x)=ux+v,
the constant coefficients imply u+2^a v=3v+1. Source exponents a=1 and a=2
both occur, so v=0,u=1. Constant polynomials give the fixed point 1.
For a concrete failed nonlinear repair, F(x)=x+(3x+1)(x-1)/2 preserves
positive odd integers and fixes -1/3 and 1, but U(F(3))=5 and F(U(3))=37.

## Rank comparison and controls

For positive cycles of multiplier m and forcing d>0, write actual aligned
exponents e_i with period K and total A. Multiplying their rows gives
2^A>m^K. Iterating the backward equation gives the convergent real series

    X_i=d sum_(r>=1) m^(r-1)/2^(e_(i-1)+...+e_(i-r)).

The omitted boundary term tends to zero by 2^A>m^K. If a second positive
K-periodic literal cycle has aligned exponents e'_i>=e_i, either all
exponents agree and uniqueness gives Y_i=X_i, or at every phase at least
one series summand decreases strictly, giving Y_i<X_i. Its actual period
divides K, so a nonidentity image lowers (primitive odd period, maximum).
Nontriviality is a separate requirement. Under (1), a source exponent at
least 3 prevents collapse to 1, whose exponent is 2; no such source-exponent
coverage is assumed.

For positive 3x-1 cycles the product instead gives 2^A<3^K and the expansion is

    X_i=(1/3) sum_(r>=0) 2^(e_i+...+e_(i+r-1))/3^r.

Aligned exponent increases increase these coordinates when both cycles are
positive. Negative unit cycles fail the positivity hypothesis. The positive
forcing comparison also holds for 5x+1, but supplies neither a commutant nor
noncollapse. Thus these arguments do not exclude the control cycles.
