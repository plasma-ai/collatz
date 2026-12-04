---
name: theory/g0_cycles/L2377_local_pair_maximum_countercontrols/_proof
desc: "Exact construction and scope for L2377."
tags: []
sources: []
created: 2026-10-28T01:35:00Z
updated: 2026-10-28T01:35:00Z
---

# theory/g0_cycles/L2377_local_pair_maximum_countercontrols/_proof

***

**Verification record.** Author-recorded exact construction. No independent
verification or complete-source inference.

## Construction with both ordinary grids

Let B=2^H, c=B-1, C=B+1, and let d>3 divide c with gcd(d,6)=1.
Put g=c/d. Take a positive exponent word ending with alpha_n=H+1,
with n letters, total A, X=2^A, N=3^n and unsigned numerator R.
Put A_next=H+1 and choose u in {1,-1}. Choose an odd integer v with

$$X2^{A_{\rm next}}v\equiv dR\pmod N,$$

and define

$$v_m=(dR-X2^{A_{\rm next}}v)/N,\qquad
m=gv_m,\qquad\delta=Xgu.$$

Choose v so v_m has the requested sign and

$$\gcd(v_m,d)=\gcd(v_m+Xu,d)=\gcd(v_m-Xu,d)=1. \tag{1}$$

Such choices exist with either sign. Varying v by 2N varies v_m by
a power of two with an invertible coefficient modulo d. At each prime
of d, at most three residues are forbidden by (1); every prime is at
least five. The Chinese remainder theorem leaves an allowed progression,
unbounded in either direction.

The outgoing mean and spread, when row 0 is normal and row 1 reverses,
are m_out=Ngu and delta_out=-2^A_next gv. Choose S_out by the coprime
congruences

$$XS_{\rm out}\equiv CR\pmod N,\qquad
S_{\rm out}\equiv Ngu\pmod{4B},$$

and put S_in=(XS_out-CR)/N. Raise S_out by multiples of 4BN until
S_in>|m|+|delta|. The initial rows are W_0=m+delta,W_1=m-delta.

These congruences give complete ordinary grids for this finite word.
At the output, delta_out is 2B times an odd integer and m_out is odd,
so (S_out+W_j,out)/2 and (S_out-W_j,out)/(2B) are odd integers.
The congruences modulo N are the two full ternary inverse congruences
for the specified physical words (including alpha_n+H and alpha_n-H
on the reversing row). Reducing a full inverse congruence modulo three
first proves the last inverse step integral, then division by three
proves the preceding one, and so on. Each positive physical exponent
makes its inverse numerator odd. All intermediate inverse phases are
therefore odd integers. The chosen positive input phases and the actual
forward map make them positive, and odd output at every step certifies
the exact exponent, not just divisibility by its power of two.

Condition (1) makes both reduced difference denominators exactly d at
the input. Their denominator persists under the affine steps, since d
is prime to six. The same gcd condition gives the incoming mean denominator
d. The provisional terminal mean is -2^A_next gv, so its exact clock
before division by 2^alpha_n is alpha_n+A_next=2H+2.

## Expanding gain with negative provisional terminal mean

Take the least n with 3^n>2^(n+H) and word (1^(n-1),H+1).
Choose v positive and u=-1. Then the normal row supplies the incoming
maximum M_in and, because the provisional terminal mean is negative,
also the outgoing maximum. Exactly

$$M_{\rm out}=(NM_{\rm in}+R)/X>M_{\rm in}.$$

At H=40 the retained construction has d=366503875925, g=3,
n=69, A=109 and

$$M_{\rm in}=31011877033698394208018185790160895,$$
$$M_{\rm out}=39868059849454605472786064475864113.$$

The complete finite grids contain 280 distinct listed phases. The mean
starts negative, not at a crossing seed. The expanding word by itself
has no positive sum fixed point and is not a cycle.

## Contracting word with positive provisional terminal mean

Take (2,3,1,2,H+1), and choose v negative and u=-1. Its gain is
243/2^(H+9)<1 for the stated heights, but the reversing row's larger
incoming phase supplies the outgoing maximum. To enlarge it, replace
v by v-2Ndq, q>0. Then

$$\Delta m=4BXcq.$$

Increase S_in by the same quantity, equivalently increase S_out by
4BNcq. All congruences and gcds persist. The two incoming smaller
phases are unchanged, while the larger phases increase, and the outgoing
maximum grows by 4Ncq. It is therefore unbounded at fixed contracting
word and fixed incoming pair maximum.

The retained examples use q=X+1 after the first admissible residue choice.
At H=40 they have n=5,A=49,d=366503875925 and

$$M_{\rm in}=81083326624465,\qquad
M_{\rm out}=601638859092148694971551062717.$$

The evidence checks exact physical exponents, all ordinary inverse phases,
the denominator at every phase and distinctness of all listed phases for
both families at H=5,21,40,49. It also checks 24 contracting negative-mean
prefixes, the six actual-height common resets, and a separate local H37
prefix at denominator 616318177. None of these local constructions imposes
the original full ordinary sum and signed half-return equations. Their
absence is exactly why they do not decide the complete-source bound.
