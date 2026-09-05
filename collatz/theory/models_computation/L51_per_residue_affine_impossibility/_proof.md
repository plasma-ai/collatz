---
name: theory/models_computation/L51_per_residue_affine_impossibility/_proof
desc: |
  Proof of L51 (per-residue affine impossibility): rates are
  nonnegative and finitely many; the halving chain forces
  infinitely many distinct trajectory values; chain families
  n_i = 3^i 2^(K+1-i) m - 1 propagate the factor (3/2)^K and zero a
  full arithmetic progression of classes; the zeros flood forward
  through T-images onto every class whose 3-part component is a
  power of 2 (using -1 in <2> mod 3^B); the 2^k chain lands there,
  contradicting distinctness. Corollaries K1 and K2.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L51_per_residue_affine_impossibility/_proof

[[theory/models_computation/L51_per_residue_affine_impossibility/_index|..]]

***

Setting as on the claim index: mu is a termination measure for D on
a step-closed S containing every encoding a^n, with values in
Q_{>=0}; t(n) = mu(a^n); t is eventually per-residue affine with
modulus M, threshold N0, rates lambda_r and constants c_r in Q. We
derive a contradiction. All segment facts consumed are
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]] (i)
(even segments a^(2m) -> a^m in 2m steps, every pre-step word of
length >= 2) and (ii) (odd segments a^n -> a^((3n+1)/2) in n + 1
steps for odd n >= 3, likewise); step-closure keeps every
intermediate word in S, so mu decreases strictly across each
segment.

Throughout, "class" means a residue class mod the current modulus.
Refining the modulus -- replacing M by any multiple P -- preserves
the per-residue affine form: each class mod P inherits the rate and
constant of the class mod M containing it. In particular the finite
rate set Lambda = {lambda_r : r mod M} never grows under refinement.

**Step -1 (rates are nonnegative).** If lambda_r < 0 then
t(n) = lambda_r n + c_r < 0 for all large n in the class,
contradicting values in Q_{>=0}. So Lambda is a finite subset of
Q_{>=0}.

**Step 0 (the halving chain is injective on values).** For k >= 1,
L17 (i) gives the run a^(2^k) -> a^(2^(k-1)) with every pre-step
word of length >= 2 and all words in S; mu decreases strictly at
each step, so t(2^k) > t(2^(k-1)) for every k >= 1, and the values
t(2^k), k >= 0, are pairwise distinct.

**Step 1 (dichotomy).** If Lambda = {0}: t is eventually constant on
each of the finitely many classes, so t takes finitely many values
on {2^k : k large}, contradicting Step 0. So some rate is positive.
Set lambda_plus = min(Lambda \ {0}) > 0, lambda_max = max Lambda,
and B = v_3(M). Choose K >= B with
(3/2)^K lambda_plus > lambda_max, and refine the modulus to
P = 2^(K+2) M. Classes mod P are pure-parity and each contains
infinitely many integers.

**Step 2 (limit inequalities).** Let s be a class mod P and n -> oo
along s.

- (a) If s is odd: T(n) = (3n+1)/2 lands, for n = s + jP, in class
  (3s+1)/2 mod P (j even) or (3s+1)/2 + P/2 mod P (j odd), each hit
  infinitely often. Strict decrease across the odd segment (L17
  (ii), n >= 3) gives t(n) > t(T(n)); inserting the affine forms,
  t(n) - t(T(n)) = (lambda_s - (3/2) lambda_s') n + O(1) for either
  image class s', and positivity as n -> oo inside fixed classes
  forces lambda_s >= (3/2) lambda_s' for both image classes.
- (b) If s is even: T(n) = n/2 lands in s/2 or s/2 + P/2, each hit
  infinitely often, and the same argument on the even segment (L17
  (i)) forces lambda_s >= (1/2) lambda_s' for both image classes.

Since rates are nonnegative (Step -1), a rate-0 class forces rate 0
on every one of its step-image classes.

**Step 3 (chain families zero a full AP of classes).** For m >= 1
and i = 0..K set n_i(m) = 3^i 2^(K+1-i) m - 1. Direct computation:
n_(i+1) = T(n_i) (odd steps), and every n_i is odd (n_i = -1 mod 4
for i < K, and n_K = 2 3^K m - 1). Fix the class of m mod P: every
n_i then sits in a fixed class rho_i mod P, and n_i -> oo as
m -> oo along that class. Composing Step 2(a) K times:
lambda_(rho_0) >= (3/2)^K lambda_(rho_K). Since
lambda_(rho_0) <= lambda_max < (3/2)^K lambda_plus, we get
lambda_(rho_K) < lambda_plus, hence lambda_(rho_K) = 0. As the
class of m ranges over all classes mod P, the bottoms 2 3^K m - 1
realize exactly the classes in the arithmetic progression
{x : x = -1 mod gcd(2 3^K, P)} (the image of m -> cm mod P is
gcd(c, P) Z/P); all have rate 0.

**Step 4 (zeros flood the unit 3-cosets).** One more application of
Step 2(a) from the bottom classes: their T-images are the classes
of 3^(K+1) m - 1 with m free, i.e. ALL classes x mod P with
x = -1 mod 3^B -- here gcd(3^(K+1), P) = 3^B since K + 1 > B and
the 2-part of P is coprime to 3, so the 2-part and the remaining
components of x are unconstrained. All rate 0. Now iterate Step
2(b) backward through halving: if every class whose 3^B-component
lies in a subset U of Z/3^B (other components free) has rate 0, the
same holds for U 2^(-1) -- given a target class x with
3^B-component in U 2^(-1), the class s = 2x mod P is even with
3^B-component in U, and x is one of s's two halving-image classes,
so lambda_s = 0 forces lambda_x = 0. Starting from U_0 = {-1} and
iterating, U_j = {-2^(-j) mod 3^B}, and the union over j >= 0 is
(-1) <2> inside the unit group (Z/3^B)*. That group is cyclic (odd
prime power) and ord(2) is even (already 2^2 = 1 mod 3), so the
subgroup <2> contains the group's unique involution -1; hence
(-1) <2> = <2>. For B = 0 all of this is vacuous (every class
qualifies after Step 4's first sentence). Conclusion: every class
mod P whose 3^B-component is a power of 2 -- in particular the
class of 2^k for every k past the threshold -- has rate 0.

**Step 5 (endgame).** For all large k, t(2^k) = c_(class of 2^k)
takes at most #(classes mod P) < oo values, contradicting Step 0's
pairwise distinctness. QED.

## Corollaries

**(K1) Affine mod-M state measures, every modulus.** Measures on
the [[theory/models_computation/L18_regular_over_approximation/_index|L18]]
canonical states with mu(shape(i, j)) = alpha + beta i + gamma j
and nonnegative rational coefficients keyed on (shape, i mod M), or
on (shape, i mod M, j mod M'), or any refinement by finitely many
residue classes of the parameters: on the encodings (state
S1(n, 0)) such a measure IS per-residue affine with modulus
lcm(M, M') exactly -- not just eventually, threshold N0 = 1 -- so
the lemma applies and none is a termination measure. (On the
encodings the j-key is pinned to 0, so modulus M already suffices;
lcm(M, M') is a harmless upper bound.) This closes the whole
finite-modulus affine ladder at once -- every M, including every
power of 2; the mod-2 instance is the exact cone computation of
[[theory/models_computation/L43_affine_measure_unsat/_index|L43]],
and
[[theory/models_computation/L43_affine_measure_unsat/_index|L43]]'s
conjecture that every finite-modulus refinement
fails likewise is resolved by this corollary.

**(K2) Arctic and tropical matrix interpretations.** By
[[theory/models_computation/L41_trajectory_forcing_kill/_index|L41]]'s
Lemma N, every arctic (max-plus) or tropical (min-plus) natural
one-letter trajectory t(n) = u ox M_a^(ox n) ox v with values in N
is eventually per-residue affine with rates in Q_{>=0}; the lemma
forbids it. The corollary is recorded as (C4)/(C5) on L41, whose
proof composes Lemma N with this page.

## Where the +1 enters

The proof consumes the sign of the additive constant exactly once:
the chain family of Step 3 (n = -1 mod 2^(K+1), whose K consecutive
odd T-steps stay in controlled classes) is 3n+1-specific
arithmetic. For the 3n-1 mirror system D' of L42 the corresponding
growth chains sit at n = +1 mod 2^(K+1) instead, and the
impossibility conclusion transfers with that one substitution -- as
it must, since D' has immortal encoding orbits and therefore no
termination measure of any shape. What is sign-sensitive is only
which chain family witnesses the rate collapse. The corollary (K1)
machine instances run UNSAT on both systems, as sign-honesty
requires of an impossibility claim.
