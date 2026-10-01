---
name: theory/g2_divergence/div/L170_size_forced_concentration/_proof
title: Proof of L170 (size-forced concentration)
desc: |
  Proof of L170: reduction mod p^j is the identity on
  [1, p^j - 1] (a); support counting -- ceil(B/2) odd values,
  injective image in the accessible coset -- plus
  TV >= mu(E) - Haar(E) at E = the support (b); the constant
  chase q n_k + d <= 2qC 2^{sigma k_max} <= p^j with parity
  strictness (even vs odd) for the wedge corollary (c).
tags: []
sources: []
created: 2026-07-24T01:37:38Z
updated: 2026-07-24T01:37:38Z
---

# Proof of L170 (size-forced concentration)

***

Frame (from
[[theory/g2_divergence/div/L169_index_fixed_record_identity/_index|L169]],
consumed as the definition of the record calculus): odd prime p,
driver (q, d) with q = p, d in {+1, -1}; odd-step map
n_{k+1} = (q n_k + d)/2^{a_k} on odd positive integers; records
R_{k,j} = (q n_k + d) mod p^j, which lie in the accessible coset
{x mod p^j : x == d (mod p)}, a set of p^{j-1} residues. Note that
q n + d is even for odd n, and p^j is odd -- used for strictness in
part (c).

## Part (a): pointwise

If 0 < q n_k + d < p^j, then q n_k + d is a positive integer in
[1, p^j - 1], and reduction mod p^j is the identity there:
R_{k,j} = q n_k + d as integers. QED (a).

## Part (b): window concentration

Let K be a nonempty finite set of orbit indices with n_k <= B for
all k in K, and let p^j > qB + d. Then for k in K,
0 < q n_k + d <= qB + d < p^j, so by (a) every record of the window
IS its integer q n_k + d, with n_k odd and 0 < n_k <= B. Hence the
empirical law mu_K (mass 1/|K| at each R_{k,j}, k in K) is
supported on

    E := {q n + d : n odd, 0 < n <= B}.

Counting: the odd n in (0, B] number ceil(B/2) for integer B (and
n_k are integers, so restricting to integer B loses nothing), the
map n -> q n + d is injective, and all these values are distinct
integers below p^j -- hence distinct residues. So |E| =
ceil(B/2) <= B + 1. Each value q n + d == d (mod p), so E sits
inside the accessible coset. Haar on the coset is uniform over its
p^{j-1} atoms, so Haar(E) <= (B+1)/p^{j-1}. For any event E',
TV(mu_K, Haar) >= mu_K(E') - Haar(E'); at E' = E,

    TV(mu_K, Haar_coset) >= 1 - (B+1)/p^{j-1}.

Nothing above identifies which atoms carry mass, and nothing
extends beyond the window K. QED (b).

## Part (c): wedge corollary

Assume n_k <= C 2^{sigma k} for k in K (C >= 1, sigma > 0) and
j >= (sigma k_max + log2(2 q C)) / log2(p), k_max = max K. For any
k in K:

    q n_k + d <= q C 2^{sigma k_max} + 1 <= 2 q C 2^{sigma k_max}
              = 2^{sigma k_max + log2(2 q C)} <= p^j,

using d <= 1 in the first step and q C 2^{sigma k_max} >= 1 in the
second; the last step is the hypothesis on j after taking log2.
Equality q n_k + d = p^j is impossible (the left side is even, the
right side odd), so p^j > q n_k + d strictly, for every k in K.
Part (a) applies at every window index, and part (b) applies with
B = C 2^{sigma k_max} (its hypothesis p^j > qB + d is what was just
established at the maximal value, and the counting in (b) only used
p^j > q n_k + d pointwise, which holds). The confinement threshold
in k is linear with slope sigma/log2(p); for the 5x+1 driver at its
heuristic drift sigma = log2 5 - 2 the slope is
sigma/log2 5 = 1 - 2/log2 5 = 1 - log_5 4, displaying as ~0.1386.
QED (c).

## Remarks

The lemma is a pure counting statement over the record frame: no
orbit-fate content, no claim about which atoms are hit, and no
claim below the threshold depth. Its strength is exactly its
genericity -- it holds for every driver in scope with the same
constants, which is what makes it a negative control against
sign-blind rigidity mechanisms (see the standing prose and the
realizability door on the claim index).
