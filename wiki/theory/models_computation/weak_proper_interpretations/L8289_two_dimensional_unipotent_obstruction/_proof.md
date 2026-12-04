---
name: theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_proof
desc: "Periodic spectral transfer and scalar drift tails exclude every two-dimensional unipotent odd map."
tags: []
sources: []
created: 2026-10-27T21:25:00Z
updated: 2026-10-27T21:25:00Z
---

# theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_proof

Suppose W(n)=L(n)+Q(z(n)) is weak on all shortcut edges n>=2, where
L(n)=floor(log2 n) and Q is positive definite. If rank(A)<=1,
[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|L8288]]
already contradicts this. If J=I and A is invertible,
[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|L8283]]
does so. We may therefore assume A invertible and, after a real linear
change of coordinates preserving positive definiteness of the readout,

    J=[[1,1],[0,1]],   G1(x,y)=(x+y+u,y+gamma).

Write the rows of A as (a,c) and (b,d), and c0=(p,q). A bounded odd orbit at any actual
prefix is impossible: the finite segment
(m+1)2^k-1 ->^k (m+1)3^k-1 contradicts W>=L. In particular when
gamma=0, beta=y(s)+u is nonzero.

## 1. Mixing the two Jordan directions is impossible

Assume b!=0. In each residue class modulo three the actual prefix
states have affine span R^2. If gamma!=0, states at 2^N-1 of either
fixed parity trace a quadratic parabola whose linear and quadratic
directions are independent. These give residues 0 and 1. Applying G0,
which is invertible, to the residue-1 family gives residue 2.

If gamma=0, the same initial ones states instead have nonzero linear
direction e1. Start with odd N, hence residue 1, append a zero and
then r ones. The resulting prefixes have residue 2 and leading state
direction J^r A e1. The choices r=0,1 are independent because
det(Ae1,J Ae1)=-b^2. Appending a zero gives residue 1 and independent
directions A J^r A e1; appending a further one gives residue 0 and
directions J A J^r A e1. Thus the asserted affine spans hold in this
case too. Only actual integer prefixes were used.

We can now transfer block spectral radii. For odd t>=3 set D=2^t-1.
For 0<v<D let M_v be the linear digit product of its t-bit word.
If v'=3v mod D, write j=floor(3v/D). The exact initialized-carry
construction in L8288 gives native edges with source periodic block v
and output block v', output prefix 3m+j, and fixed input/output suffixes.
Both digit maps here are invertible, so those suffixes cannot remove
an exponential growth rate.

More explicitly, if rho(M_v')>1, three affinely independent actual
prefix states in the required residue class cannot all have smaller
rates under the affine output block map. Otherwise their differences
would span R^2 but all grow at a rate below rho(M_v'). At least one
prefix therefore has limsup growth rate rho(M_v'). The input block
rate is at most max(1,rho(M_v)), up to a polynomial factor. Weakness
and positivity of Q give

    max(1,rho(M_v')) <= max(1,rho(M_v)).                          (1)

Multiplication by three permutes the nonzero residues modulo D, so
(1) is equality around every finite cycle.

Let tau=trace(A), delta=det(A)!=0. For every positive even r, the
blocks 1^r0 and 1^(r-1)00 are such a transition. Their matrices have
the following traces and determinants:

| block | trace | determinant |
| --- | --- | --- |
| 1^r0 | tau+r b | delta |
| 1^(r-1)00 | tau^2-2 delta+(r-1) tau b | delta^2 |

If tau=0 the first radius grows linearly in r and the second is
constant, contradicting cycle equality. Otherwise their asymptotic
slopes give |tau|=1. For large r their dominant eigenvalues are real,
unique in absolute value, and have signs given by their traces.
Write the first as lambda_r. Equal radii force the second to be
tau lambda_r. Their characteristic equations imply

    (delta^2-delta)/lambda_r = -2 tau delta-b.

Since |lambda_r| tends to infinity, b=-2 tau delta; then delta^2=delta,
so delta=1 and b=-2 tau.

Replacing A by -A changes each word product only by an overall sign,
and therefore preserves the spectral-radius condition. We may take
tau=1. A shear commuting with J then conjugates A to

    F=[[0,1/2],[-2,1]].

Indeed trace one, determinant one and lower-left entry -2 determine
the remaining upper-right entry after that shear makes the first
diagonal entry zero. But at block length five, multiplication by three
sends 00101 (value 5) to 01111 (value 15) modulo 31. Their F,J products
have determinant one and traces 2 and -7. Their radii are respectively
1 and (7+3 sqrt(5))/2>1, contradicting (1). This excludes b!=0.

## 2. Triangular zero map with a quadratic odd orbit

Now b=0, so a,d are nonzero. Suppose gamma!=0. The explicit odd iterate is

    G1^k(x,y)=(x+k(y+u)+gamma*k(k-1)/2, y+k gamma).

Compare the native edge with source state G1^k z(m) and target state
G1^(k-1) z(3m+2). The coefficient of k^3 in target Q minus source Q
is Q11*gamma*(y(3m+2)-y(m)-gamma). Weakness therefore gives, with
f(m)=y(m)/gamma,

    f(3m+2)<=f(m)+1,
    f(2m+1)=f(m)+1,
    f(2m)=d f(m)+e,   e=q/gamma.                                (2)

Use m_N=2^N-(h+1), with h fixed and N large. The coefficient of N in
f(m_N) is d^popcount(h); in f(3m_N+2) it is d^popcount(3h). Equation
(2) gives d^popcount(3h)<=d^popcount(h). The exact count pairs at
h=5,23,11 are (2,4),(4,3),(3,2), so d^2=d^3=d^4. Since d!=0,
d=1. Then f equals its initial value plus the one count plus e times
the zero count. The comparisons m=1 and m=4 in (2) respectively give
e<=0 and e>=1. This is a contradiction.

## 3. Triangular zero map with a linear odd orbit

It remains that gamma=0. Let beta_Z=y_Z+u, where
y_0=y(s), y_(Z+1)=d y_Z+q. The second coordinate of an actual state
depends only on its number Z of zero digits after the leading one.
The odd drift at that state is beta_Z e1. Put f_Z=beta_Z^2. Comparing
the k^2 terms of the same long-ones native edges gives

    f_(Z(3m+2)) <= f_(Z(m)).                                    (3)

For m_N=2^N-(h+1), the zero counts are popcount(h) and
1+popcount(3h), respectively. The extra one comes from the output's
initial binary 10, before its long ones run. Thus

    f_(1+popcount(3h)) <= f_popcount(h).                          (4)

For h=2^j-1, j>=2, both popcounts are j. Hence f_(j+1)<=f_j for
j>=2. For each t>=2 define

    H_t=23*2^(t+10)+23*2^(t+3)+(2^t-1).

The separated blocks give popcount(H_t)=t+8 and
popcount(3H_t)=t+6. Equation (4) says f_(t+7)<=f_(t+8), the reverse
of the preceding monotonicity. Therefore f_j is constant for all j>=9.

The affine update of beta is beta -> d beta+q+(1-d)u, with d!=0.
Its eventual orbit lies in a set {B,-B}, and B!=0 because a zero odd
drift at any reached state would give a bounded odd orbit. An injective
affine map on this eventual finite orbit is either a fixed point or
a two-cycle. Its unique inverse extends the same orbit back to Z=0.
Consequently either beta_Z is a fixed nonzero B for every Z, or
beta_Z=B(-1)^Z with d=-1 and q=-2u.

In the fixed case all states lie on the line y=B-u. On that line the
odd map translates x by B and the zero map has nonzero linear part a.
Restricting Q to the line and completing a square reduces to L8283
in dimension one, with an irrelevant additive constant in W.

In the two-cycle case write epsilon=beta/B in {1,-1} and
t=x epsilon/B. Thus x=B t epsilon and y=B epsilon-u. The reached
states satisfy the exact new affine recursion

    H1(t,epsilon)=(t+1,epsilon),
    H0(t,epsilon)=(-a t-c-((p-cu)/B)epsilon, -epsilon).            (5)

The zero linear part is invertible, with determinant a!=0. On
epsilon^2=1 the original quadratic readout equals

    Q11 B^2 t^2 + 2 Q12 B^2 t - 2 Q12 B u t epsilon + Q22 B^2 epsilon^2 - 2 Q22 B u epsilon + Q22 u^2.

Adding K(epsilon^2-1), with sufficiently large real K, makes the
quadratic part positive definite without changing any reached value.
Completing a square expresses it as a positive definite quadratic form
of a translated state, plus a constant. Equation (5) is now a finite
affine state with a translation odd map and invertible zero linear part.
L8283 contradicts weakness. This closes the last case.

## Scope and controls

The proof uses actual leading initialization in each prefix family and
in the state change. The modular cycles compare necessary rates; they
are not asserted to be native divergent orbits. The input carry +2,
the multiplier-three block permutation, and the displayed popcount
comparisons belong to 3x+1. They are not transported to 3x-1 or 5x+1
by analogy. Bounded control cycles remain compatible with constant weak
values. No finite growing prefix supplies a divergence claim.
