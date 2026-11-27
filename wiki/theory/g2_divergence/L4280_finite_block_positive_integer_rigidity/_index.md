---
name: theory/g2_divergence/L4280_finite_block_positive_integer_rigidity
title: L4280 — positive-integer rigidity of finite block maps
desc: |
  A finite sliding-block Collatz endomorphism that sends every positive
  integer reaching 1 to a positive integer is a forward iterate.
  Variable zero gaps upgrade inverse-chain congruences to exact carry
  identities. Universal finite-window descent therefore gives no new map.
tags: []
sources: []
id: L4280
statement: |
  Let T:Z_2 -> Z_2 be T(x)=x/2 for even x and (3x+1)/2 for odd x,
  Q(x)=sum_{t>=0}(T^t(x) mod 2)2^t, and Phi=Q^{-1}.
  For an integer k>=1 and a rule f:{0,1}^k -> {0,1}, put
  F(x_0 x_1 ...)_t=f(x_t ... x_{t+k-1}) and H=Phi o F o Q.
  Let B={n in Z_{>0}: T^m(n)=1 for some m>=0}.
  If H(B) is contained in Z_{>0}, then there is j with 0<=j<k
  such that f(x_0...x_{k-1})=x_j on every k-bit word, and H=T^j
  on Z_2. Conversely each such projection preserves Z_{>0}.
  Thus H(Z_{>0}) subset Z_{>0} holds exactly for projections.
  No assertion that B=Z_{>0} is assumed. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:32:37Z
updated: 2026-10-26T08:32:37Z
---

# L4280 — positive-integer rigidity of finite block maps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_proof|_proof]]: Positive inverse chains and adjacent zero-gap lengths force exact
suffix carries, one-count conservation and a coordinate projection.

[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/evidence/_index|evidence/]]: Exhaustive widths 1–4 rational rejections, zero-gap boundary checks,
constructed positive inverse witnesses, and signed and quinary controls.

***

The preservation premise is already rigid on the basin of the cycle
\(\{1,2\}\). Every positive input used in the proof is constructed explicitly
to reach a power of two. No density statement or unproved convergence
assumption substitutes for membership in that basin.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. The
[proof](_proof.md) is self-contained apart from elementary arithmetic and
the definition of the 2-adic integers. It asserts no independent verification
or Lean warrant. The finite checks in
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/evidence/_index|the evidence]]
test exact rational outputs and the crucial boundary formulas; the
arbitrary-width conclusion rests on the proof.

## Mechanism and significance

Powers of two force \(f(0^k)=0\) and determine a positive dyadic scale \(c\).
Positive inverse chains then constrain the input and output carries modulo
powers of three. A long alternating prefix makes the available modulus
arbitrarily large. Changing an intervening zero gap by one isolates the
carry defect of a fixed suffix, forcing that defect to vanish exactly.
Concatenating these exact identities forces preservation of the number of
ones, and a single isolated one identifies the projection.

[[theory/g2_divergence/L4281_continuous_positive_integer_commutant/_index|L4281 extends the same classification to every continuous commuting map]]:
compactness gives a uniform finite window after parity conjugacy. Its
preservation hypothesis still ranges over the whole positive basin of 1.

The
[[../library/kraft_monks_2010_shift_endomorphisms/theorem_1|Kraft–Monks quotient theorem]]
concerns surjectivity and conjugacy on \(\mathbb Z_2\), not this arithmetic
preservation condition. Its setup, Theorem 1 and Lemma 16 were inspected;
the shift-commutation identity needed here is re-derived in the proof.
No quotient theorem is imported. The
[[../library/monks_yazinski_2004_autoconjugacy/theorem_2_1|Monks–Yazinski rational-preservation equivalence]]
was inspected as a comparison; its frequency-theorem dependencies were not
verified here and are not premises of L4280.

For any nonempty forward-invariant set \(S\subseteq\mathbb Z_{>0}\), a least
element \(n_*\) satisfies \(T^j(n_*)\ge n_*\). Thus a globally
positive-integer-preserving finite block map cannot supply a new strict
descent on such a least element. In the proposed descent route toward
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's divergent bounded-depth horn]],
this blocks the universal finite-window construction. It neither settles
L528 nor excludes a rule required to preserve just the orbit under attack.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/_index|run-end-marker route]]
asks instead for rationality of one transformed origin. L4280 does not close
that question. A rational image with a nontrivial odd denominator violates
the hypothesis here while remaining eligible for that route's consumer.

## Controls

For the shortcut \(3x-1\) map, the constant-one rule has \(H(n)=1\) for every
input, since 1 is a fixed point. It preserves positive integers and is not
a projection; the proof's first real inequality reverses its conclusion.
The evidence checks this on the complete cycle \(5,7,10\).

Projections also survive the exact \(5x+1\) cycle and finite histories in
the evidence. A restriction on commuting maps is compatible with divergent
orbits; no quinary divergence assertion is drawn from a finite prefix.

## How to verify

Read the proof, especially the two-gap subtraction and the terminal power
of two in each inverse-chain input. From the repository root, run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/evidence/main.py
~~~

## Roadmap

The stated classification is complete at author standing. Independent
adversarial verification remains unprovided. Any orbit-specific descent
construction lies outside the theorem and still needs its own positive
integer, divergence, horn-preservation and strict-descent arguments.
