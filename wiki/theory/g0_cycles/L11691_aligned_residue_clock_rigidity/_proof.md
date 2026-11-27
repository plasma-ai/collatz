---
name: theory/g0_cycles/L11691_aligned_residue_clock_rigidity/_proof
desc: "Aligned congruent closed records with small clock differences must coincide."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11691_aligned_residue_clock_rigidity/_proof

***

Every phase is a unit modulo m: the preceding equation reduces to
2^a r_i=c. Subtract the two rows and use phasewise congruence to obtain

    (2^a_i-2^b_i)r_(i+1)=0 modulo m^p.

Thus the order of 2 modulo m^p divides a_i-b_i. This order is
(m-1)m^(p-1) for m=3 and m=5. At the prime the orders are two and
four. Binomial induction gives respectively

    v3(4^(3^t)-1)=t+1,  v5(16^(5^t)-1)=t+1,

which proves the exact higher orders. The strict clock-difference bound
therefore forces a_i=b_i. For fixed clocks the cyclic affine system has
determinant of absolute value |2^A-m^K|>0. It has a unique rational
solution, so r=y.

## Descent scope

For two positive odd integer 3x+1 records bounded by M, every clock is
at most floor(log2(3M+1)). Hence a modulus with
2*3^(p-1)>floor(log2(3M+1)) prevents a different aligned target of
the same or lower maximum. A shorter primitive target repeated to length
K also falls under this conclusion. It does not prohibit a nonaligned
target or a shorter-period target with an unbounded larger maximum.

For a binary rational source, projecting each phase to its odd
representative in [1,2*3^p) would give target clocks at most
floor(log2(6*3^p-2)) if the projection closed. For p>=2 this is below
2*3^(p-1): check p=2, then the left bound grows by at most two when p
increases, while the right bound triples. Source clocks are one or two.
The projected aligned record could close only by already equaling the
source. Nonordinary binary records therefore cannot be repaired this way.

The [[research/g0_cycles/nonaffine_words/source_selection/forcing|rewired finite-graph test]] escapes the alignment hypothesis but still owes closure to a nonconstant
ordinary target of lower original rank. Its computed moduli do not
supply one. Negative-forcing and multiplier-five controls use their own
prime and remain intact. The argument proves rigidity, not exclusion of
ordinary sources.
