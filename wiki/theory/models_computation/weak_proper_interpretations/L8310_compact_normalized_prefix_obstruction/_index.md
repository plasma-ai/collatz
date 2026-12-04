---
name: theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction
desc: "A compact normalized irreducible quotient with zero fair exponent supplies a persistent leading cylinder and excludes a comparable expanding weak value."
tags: []
sources: []
id: L8310
statement: |
  Let X(1)=s and X(2m+b)=Bb X(m) be a finite real linear digit
  representation, L(n)=floor(log_2 n), and W(n)=L(n)+q(X(n))
  with q a nonnegative quadratic form. Suppose r>1 and C,h exist
  with C>0 and h>=0 such that ||B_w||<=C r^|w| (|w|+1)^h for every binary word.
  Suppose a surjective linear map pi to a nonzero space satisfies
  pi Bb=r Db pi, the real pair D0,D1 is irreducible, pi s is
  nonzero, and all D-word products are bounded. Assume their
  fair exponent lim_k 2^(-k) sum_|w|=k log||D_w||/k is zero,
  and q(X(n))+C0>=c||pi X(n)||^2 for every positive n, with
  C0>=0 and c>0. Then W fails W(Tn)<=W(n) for some n>=3
  for the positive integer shortcut 3x+1 map T.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:30:11Z
---

# theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction/_proof|_proof]]: Zero fair exponent prevents contracting words; a compact minimal-rank image gives a persistent prefix and a finite climb contradiction.

***

The [proof](_proof.md) allows singular matrices in the normalized
semigroup. Its minimal-rank image supplies a positive lower bound
through every continuation of one fixed actual prefix. An ordinary
integer interval then supplies endpoints 3^K m-1 in that prefix
cylinder; no equidistribution of a fixed residue class is needed.

**Standing.** Author-recorded, tier 0. This is a conditional exclusion,
not a derivation of its product bound, zero exponent or readout
comparability from native weakness. No independent examination is
supplied. The proof is noncomputational.

## Roadmap

The conditional conclusion is proved. Applying it to an arbitrary
candidate still needs its explicit hypotheses. In particular,
[[research/models_computation/weak_proper_interpretations/necklace_boundaries|odd-period spectral equalities and removal of an invariant kernel do not supply the missing bounds]].
