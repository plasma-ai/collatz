---
name: theory/g0_cycles/L7912_ordinary_ternary_quotient/_proof
desc: "The preceding height parity chooses a numerator divisible by three, and symmetry gives an ordinary positive periodic row."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# theory/g0_cycles/L7912_ordinary_ternary_quotient/_proof

***

Each odd source value is nonzero modulo 3: its preceding equation
has numerator $3x+d$ with d coprime to 3. Thus P_i and Q_i, which
are dyadic multiples of these values, are also units modulo 3.
The preceding coupled equations give
$$\frac{P_i}{Q_i}\equiv
2^{\ell_{i-1}-r_{i-1}}
\equiv(-1)^{H_{i-1}}\pmod3.$$
If H_(i-1) is odd, S_i is divisible by 3. Otherwise U_i is.
Hence the selected quotient B_i is an ordinary integer.

No U_i vanishes. If H_i>0, one of P_i,Q_i is odd and the other
is even. If H_i=0, their equality would repeat an odd source value
after t steps, contradicting primitive period 2t. Therefore both
possible quotients are positive, and each is strictly below S_i.

After t steps P and Q exchange, S and H are unchanged and U changes
sign. Both selected numerators are symmetric in P,Q, so B is
t-periodic. Unroll its defining recurrence
$2^{\alpha_i}B_{i+1}=3B_i+f_i$ and use the return B_t=B_0
to obtain the stated full-D identity. No forcing restriction follows
from this telescoping calculation.

For example, ordinary finite unit rows
$(P_i,Q_i)=(7,17),(11,26),(17,40)$ have alpha=(1,1).
The same divisibility selection gives B=(8,5,19), whose forcings
are (-14,23) instead of low(B)=(8,1). These are finite paths,
not a closed-source counterexample to the supplier.

The construction does not need odd t or d=1; it also works at the
retained changed forcings. Dividing such a source by d may make B
nonordinary. The use of a single ordinary source is therefore a real
integrality hypothesis, but this lemma alone supplies no distinction
that excludes the nonunit controls or forces literal unit adjacency.
