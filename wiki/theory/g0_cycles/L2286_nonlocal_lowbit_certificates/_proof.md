---
name: theory/g0_cycles/L2286_nonlocal_lowbit_certificates/_proof
desc: "Three exact lowbit-circuit certificates reject rational words that pass every full two-prime pair test."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:35:00Z
---

# theory/g0_cycles/L2286_nonlocal_lowbit_certificates/_proof

***

Let w=(a_0,...,a_(K-1)) be a positive exponent word. Compose
T_a(x)=(3x+1)/2^a. If E=sum(a_i) and C is obtained by starting E_0=C_0=0
and updating C_(j+1)=3C_j+2^E_j and E_(j+1)=E_j+a_j, its fixed point is
x_0=C/(2^E-3^K). Iterating its literal rows defines x_i. All indices here
are zero-based, in the input's displayed order.

For positive distinct odd localized rational states x_i>1, set
H=max floor(log_2 x_i), t_i=H-floor(log_2 x_i), l_i=2^t_i and u_i=l_i*x_i.
The u_i lie in [2^H,2^(H+1)). They are distinct: equality of two would
equate odd localized rationals differing by a nontrivial power of two.

For a triple in increasing u order, let

\[
 (A,B,C)=(l_j-l_k,l_k-l_i,l_i-l_j),\qquad
 g=\gcd(|A|,|B|,|C|).
\]

If g>0, the canonical circuit is
Z=(A*u_i+B*u_j+C*u_k)/g. If all three heights agree, it is the specified
fallback Z=u_i-2u_j+u_k. Its integer coefficient vector c satisfies
sum(c)=sum(c*l)=0 and is primitive. In odd coordinates its coefficients
are c_i*l_i; their gcd is a power of two because no odd prime divides
every c_i. Removing that power does not change the norm below.

For nonzero rational z define N(z)=|z|*|z|_2*|z|_3. Equivalently strip
all factors of two and three from the reduced numerator and denominator
and divide the resulting positive integers. A nonzero ordinary integer
has N at least one. Thus 0<N(Z)<1 rules out integrality of all states.
Zero is never a certificate. This implication is valid for both affine
controls as well as for 3x+1.

The exact words are the arrays `generic.seed_2` and `comparison.L2171` in
`wiki/research/g0_cycles/dyadic_hole_lifting/evidence/assets/context_words.json`
and the array in
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`.
These labels identify inputs; no assertion of either comparison claim is
used as a premise.

| Input | Ordered indices | Heights | Primitive c | Odd coefficients after removing a power of two | Exact bound |
| --- | --- | --- | --- | --- | --- |
| seed_2 | (189,197,194) | (23,22,21) | (1,-3,2) | (2,-3,1) | 0<N<1/1000 |
| L2171 | (270,262,257) | (22,26,28) | (-16,21,-5) | (-1,21,-20) | 0<N<1/3 |
| L1057 | (144,204,171) | (14,16,19) | (-28,31,-3) | (-7,31,-24) | 0<N<1/1000 |

The entry point reconstructs each rational orbit from the word, checks
positivity, minimum greater than one, every exact odd valuation, closure
and primitivity, and then recomputes this table. It checks every one of
the 46665 differences in each full pair family using reduced rational
arithmetic. Each has norm at least one. The displayed strict bounds are
integer comparisons, not comparisons of floating approximations.

The respective norms are approximately 0.0007702532343222362,
0.3245386575752661 and 0.000630423840598468. These decimal displays play no
role in the checks. The corresponding integer controls have integral
nonzero circuit values, hence norm at least one; exact zero values are
recorded separately. No conclusion about arbitrary rational words follows
from these finite constructions.
