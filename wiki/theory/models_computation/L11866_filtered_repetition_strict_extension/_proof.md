---
name: theory/models_computation/L11866_filtered_repetition_strict_extension/_proof
desc: "A fixed two-term filter already excludes some no-000 formal tapes missed by ordinary repetition bills; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11866_filtered_repetition_strict_extension/_proof

***

**Standing.** Author-recorded.

Put alpha=log2(9/8) and kappa=3/alpha.

For k>=1 let L_k=2^k+1. Form an odd-length block B_k in which even
positions are 1 and odd positions are independent fair bits, independent
between blocks. Let

    tau=B_1 B_1 B_2 B_2 B_3 B_3 ...,
    e_(2i)=i mod2, e_(2i+1)=tau_i.

The tape tau has no 00, so e has no 000. Every random variable occurs
exactly twice in tau; its occurrences are separated by the odd L_k.
The prescribed-1 positions have runs of length at most two, including
block joins.

For c=1+x^2, s_(2i)=1 and s_(2i+1)=tau_i+tau_(i+1).
If a_k is the start of B_k B_k in tau, the filtered windows at

    u=2a_k, v=2(a_k+L_k), m=2L_k-2

are equal for every choice of the random bits. Here
a_k=2L_k+2k-8 and v=6L_k+4k-16. Since alpha<1/5,

    3m-alpha*v > (24L_k-4k-14)/5 -> infinity.

The corresponding original windows disagree at their first even-track
symbol, because L_k is odd.

Ordinary repetition bills are nevertheless bounded almost surely under
this construction's probability measure. Fix an original repetition of
length m and displacement Delta=v-u.

- If Delta=2h with h odd, it fails as soon as the window contains an
  even-track position.
- If Delta is odd, comparison with the deterministic even track fixes
  the random variables in a tau interval of length at least floor(m/2).
  There are at least a fixed positive multiple of m distinct variables.
- If Delta=2h with h even, the tau comparison has even displacement.
  No compared random variable is itself: its only other occurrence is
  at odd distance. Among a tau interval of length ell there are at least
  (ell-2)/3 variable occurrences, hence (ell-2)/6 distinct variables.
  Equality constraints form a graph on independent bits, with possible
  anchoring to the constant 1. Each nontrivial unanchored component has
  at least two vertices; its equations have rank at least half its
  vertices. Anchored components have full rank. The repetition therefore
  has probability at most 2^(-(m-5)/24), with an innocuous enlargement
  of the constant covering small m and the odd-displacement case.

For a positive ordinary bill one needs v<=kappa*m. Summing this
exponential probability over O(m^2) pairs and all m is finite.
Borel-Cantelli implies only finitely many positive-bill repetitions at
large m, hence a bounded ordinary bill. Thus with probability one the
constructed no-000 code is excluded by c=1+x^2 but not by unbounded ordinary repetition bills.
This proves existence of an infinite strict extension. It does not
assert that a particular pseudorandom finite output proves that property.
