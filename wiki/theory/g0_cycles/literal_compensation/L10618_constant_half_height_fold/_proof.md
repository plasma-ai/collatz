---
name: theory/g0_cycles/literal_compensation/L10618_constant_half_height_fold/_proof
desc: "Constant absolute half-window discrepancy gives a literal half-fold with conductor dividing an explicit gcd; a coprime normalizer yields integer descent."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/literal_compensation/L10618_constant_half_height_fold/_proof

***

We have d_(i+k)=-d_i and

    d_(i+1)-d_i=e_(i+k)-e_i.

Thus paired exponents differ by 0 or +/-2H. Their mean f_i is a
positive integer. Summing paired means over the first half gives a,
and the swapped weights give y_(i+k)=y_i exactly.

If consecutive d values have the same sign, the paired exponents
coincide. Adding the two source rows with weights 1,t (or t,1)
and dividing by q gives the target row with forcing b. For a switch
from +H to -H, write e_i=f_i+H and e_(i+k)=f_i-H. Then

    2^f_i (t*x_(i+1)+x_(i+k+1))
      = 2^e_i x_(i+1)+t*2^e_(i+k) x_(i+k+1)
      = m(x_i+t*x_(i+k))+b(1+t).

Dividing by q is the required row. Reversing the weights proves the
other switch. This covers every row and the seam without a guessed
target word or an unclosed seed.

The source formula shows that each denominator divides q. Iterating
the k literal target rows gives y_0=b C(f)/D0 and likewise every
rotated phase, so each denominator also divides abs(D0). Therefore
it divides their gcd. If that gcd is one, the target is integral.
The source numerator is odd, because t is even and both source phases
are odd; q is odd. Thus each integral quotient is odd and f_i is the
exact valuation. Positivity follows from the positive weighted mean.
The primitive target period is at most k, strictly below the original
primitive period 2k, irrespective of the target maximum.

For m=3,b=1 and a nontrivial source, every source phase exceeds 1.
Multiplication of the source rows gives 3^(2k)<2^(2a)<4^(2k),
so a<2k. The fixed ordinary odd phase 1 has exponent 2 on each
step, hence cannot have a presentation of counts(k,a). The target
is nontrivial. At H=1, q=3 is automatically coprime to 2^a-3^k.
No condition gcd(k,a)=1 is used.

An integral native example has b=295, word(1,2,3,1,2,1), source
(2093,3287,2539,989,1631,1297), H=1, target(1357,2183,1711)
and word(1,2,2). Dropping the gcd guard fails in the native domain:
b=59, word(1,1,5,1,1,1), source(589,913,1399,133,229,373),
H=2, q=D0=5 gives target(1121,1829,2891)/5 and word(1,1,3).
The latter is a rational literal target, not an ordinary integer one.

This result excludes its stated shape for a globally least hypothetical
nontrivial ordinary source. It does not show that a general source has
that shape, nor reduce odd-gcd or coprime totals to it. The odd
denominator q is outside the dyadic two-phase class restricted by
L2392. The odd-total square-root-two construction in L2385 has a
different hypothesis; no claim of priority is made here.

The generalized algebra also allows negative b when a positive source
exists. Evidence checks include m=3,5 and both signs of b, while the
ordinary nontriviality consequence is specifically for m=3,b=1.
