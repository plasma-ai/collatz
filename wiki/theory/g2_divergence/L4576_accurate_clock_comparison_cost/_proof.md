---
name: theory/g2_divergence/L4576_accurate_clock_comparison_cost/_proof
title: "Proof: Necessary costs of accurate clock comparisons"
desc: "Exact adjacent-clock relations and sparse signed resonances force large periods in accurate integer-frequency comparisons."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Proof: Necessary costs of accurate clock comparisons

***

## Adjacent and bounded-gap clocks

Consecutive clock exponents increase by zero or one, so

    2 r_(s+1)=3^(a_(s+1)-a_s) r_s.

Replacing q r_s by m_s makes the left minus right an integer of
absolute value at most 3Delta. If Delta<1/3 it is zero.
For a selected gap t-s<=g, use instead

    2^(t-s) r_t=3^(a_t-a_s) r_s,
    3^(a_t-a_s)<3*2^(t-s).

The integer error is less than 3*2^g Delta, hence is zero under
the displayed hypothesis. Telescoping the exact relations gives
2^M m_d=3^a_M m_0, because a_0=0. The coprimality of two and
three forces 2^M|m_0. Since |q-m_0|<=Delta and m_0 is positive,
q>=2^M-Delta. The proof allows real q.

In particular Delta<=1/72900 and selected gaps at most 14 force
this bound. Exact finite checks at M=4,8,12 in the sector containing
3^theta=3/2 find minimum total nearest-integer error 1/2 among integer
q<2^M, and exact comparison at q=2^M. These illustrate the proof;
they are not its all-order justification.

## Sparse signed resonance

Suppose q eta+Delta<1. Then the integer sum epsilon_i m_i has
absolute value less than one, so it is zero. No two m_i can have
ratio two, because m_i=2m_j would imply

    q |r_i-2r_j| <= |q r_i-m_i|+2|q r_j-m_j| <= 2Delta.

Consequently the lowest 3-adic group is a singleton. Divide the
zero signed sum by its lowest power of three: exactly one summand
is nonzero modulo three, a contradiction. This proves (b).

The first clock sector has the following exact signed-sum-one lists:

| M | Selected frequencies, with their signs | Minimum double gap |
|---|---|---|
| 8 | +256,+384,+576,-486,-729 | 13/128 |
| 12 | +4096,-4608,+6912,-5184,-7776,+6561 | 13/128 |
| 16 | +65536,-98304,-147456,-82944,-93312,+139968,-78732,+118098,+177147 | 139/1024 |

Here r_i is the listed frequency divided by 2^M. At Delta=1/72900,
part (b) forces q>=(1-Delta)2^M. No infinite family of fixed-size
signed-sum-one relations is asserted from these three examples.

These are costs of accurate surrogate clocks. They are not lower
bounds on the original short-interval occupancy. The coherent
five-row theorem obtains a cheap occupancy bound on the M=8 support
despite this obstruction. The adjacent-clock divisibility mechanism
also holds for the changed quinary multiplier with its own constants;
it is not a ternary divergence-exclusion argument.
