---
name: theory/g0_cycles/L2657_unbounded_near_run_controls/_proof
desc: "An explicit rational near-cycle family has unbounded runs, large normalized minimum and full-determinant unit carries."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2657_unbounded_near_run_controls/_proof

***

Take any odd prime K>=5. Let A be the least even integer with 2^A>3^K,
and t=A-K, which is odd. Then K<A<2K and gcd(K,A)=1. Set

    h_r=1 for even r with 0<=r<t, and h_r=0 otherwise,
    E={r+K*h_r:0<=r<K}.

Decode the word using temporal residue successor r -> r-t mod K. If r>=t,
the base letter is one and h_r=0; if r<t, the base letter is two and the
height can drop by at most one. Every resulting letter is positive.
Counting the isolated points and the one interval gives R=t. Thus R is
unbounded and is asymptotic to (log_2 3-1)K.

The unmodified interval E_0={0,...,K-1} is the balanced base word v. Its
positive unit-forcing solution B has max(B)<2min(B). Here B_r denotes
the phase of residue r. Reverse residue order and write C_j=B_(K-1-j).
Then 2^w_j C_(j+t mod K)=3C_j+1, where w_j=1 for j<K-t and w_j=2
otherwise. Define g_j=C_(j+1)-C_j for j<K-1 and g_(K-1)=2C_0-C_(K-1).
Subtract adjacent rows, using the dyadic wrap at the branch boundary:

    2^w_j g_(j+t mod K)=3g_j+1_{j=K-1}.

For j=K-t-1 this follows by subtracting the row with denominator two
from the row with denominator four; at j=K-1 double the row for C_0
before subtracting the last row. All other differences are immediate.
The permutation is transitive and its total denominator is positive D.
Composing around it expresses each g as a positive weighted sum of the
single nonzero forcing, divided by D. Thus every g is positive, proving
C_0<...<C_(K-1)<2C_0 and the asserted spread.

Apply the positive inverse-weight bounds of L2655 to forcing 2^h. The
forced solution Z satisfies B<=Z<=2B. Dividing by 2^h gives a
positive odd rational cycle x with max(x)<8min(x). Put
beta=1/(2^(A/K)-3). The base product identity gives
min(B)<=beta<=max(B)<2min(B), hence min(x)>beta/4.
Since A<K log_2 3+2 and 4^(1/K)<=1+3/K, beta>K/9. Therefore

    min(x)>K/36.

The normalized minimum can be arbitrarily large while the near geometry
holds and R grows. Clearing the common odd denominator makes a positive
integer changed-forcing cycle of the same primitive period. The word
cannot repeat a proper block: its prime length K and sum K<A<2K
would force every letter equal. A shorter state period would force
the exponent word to repeat, since each literal row determines its
exponent. Thus the primitive period is K.

There is no hidden ordinary counterexample in this family. Put
alpha^K=2, U=sum_(r=0)^(K-1) alpha^r, and
F=sum_(n in E) alpha^n. With s=(t+1)/2,

    F = U + sum_(j=0)^(s-1) alpha^(2j),
    (alpha^2-1)F = alpha+alpha^(t+1).

In the coprime quotient of L2651, alpha maps to a unit tau with
tau^t=3/2, so the right side is 5*tau/2. The carry is a unit multiple
of F in this quotient: substituting 3=tau^A and 2=tau^K gives
rho_e(3)=tau^(A(K-1))*sum_i tau^(K*S_i-A*i); translating E only
multiplies that sum by a power of the unit tau.
For K odd and A even, 5 is coprime to D: modulo five, 3^K is 2 or 3,
whereas 2^A is 1 or 4. Thus F, and therefore every rotated carry, is a
**unit modulo the entire D**. The denominator is exactly b=D. Since
A>=3 and K is odd, positive D is 5 modulo eight, hence D>1. This is
a full-prime-power statement, not a first-order test.

The exact constructions at K=7,11,17,23,41,113,307 verify every
literal row, the formula R=t, spread<8, and gcd(carry,D)=1. This family
shows that a bounded-term argument cannot be justified merely from
positive-word validity, near geometry and a large normalized minimum.
Global leastness at its forcing is not asserted. It does not prove a
limitation of every possible unbounded-term arithmetic method, nor does
it show that an ordinary integral source must have large R.
