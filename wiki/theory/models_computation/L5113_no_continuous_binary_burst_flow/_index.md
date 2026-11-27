---
name: theory/models_computation/L5113_no_continuous_binary_burst_flow
title: "L5113: no nonzero continuous binary power tail for burst flow"
desc: "Positive integer paths near dense negative expanding centers exclude nonzero continuous binary leading profiles for a forward-monotone burst potential."
tags: []
sources: []
id: L5113
statement: >-
  For positive odd n write n+1=2^k 3^s v with gcd(v,6)=1 and
  pi(n)=(k+s,v). Put Q(j,v)=pi(oddpart(3^j v-1)) and
  X={(j,v): j>=1, v>=1, gcd(v,6)=1} minus {(1,1)}. Suppose
  w:X->(0,infinity) satisfies w(Qy)>=w(y) whenever y,Qy belong to X.
  Fix j>=1 and p>0. If w(j,v)=v^(-p)(phi(v)+epsilon(v)) as v tends
  to infinity through positive integers prime to 6, where epsilon(v)
  tends to zero and phi is a continuous nonnegative real function on
  the odd 2-adic integers, then phi is identically zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:45:00Z
updated: 2026-10-26T08:53:13Z
---

# L5113: no nonzero continuous binary power tail for burst flow

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5113_no_continuous_binary_burst_flow/_proof|_proof]]: Expanding parity words give dense negative binary centers and genuine positive integer paths that contradict a continuous decaying leading profile.

[[theory/models_computation/L5113_no_continuous_binary_burst_flow/evidence/_index|evidence/]]: Exact rational expanding centers, positive integer quotient paths, arithmetic correction failures, and the four control cycles.

***

The [proof](_proof.md) constructs expanding finite paths of actual positive
integers whose endpoint quotient coordinates have the same fixed j. Both
unit coordinates approach one negative rational number in the binary
topology, while their ordinary real ratio tends to a number greater than
one. These negative centers occur in every odd binary residue class.

The asymptotic error is required to tend to zero along all positive
integers prime to 6, not merely in density or along selected subsequences.
The conclusion rules out a nonzero continuous leading profile. It does
not rule out potentials with a zero leading profile, irregular real tails,
or joint corrections whose dependence on real height does not admit the
stated asymptotic form.

## Role and standing

The result is author-recorded, tier 0. No independent acceptance or Lean
proof is asserted. The argument is self-contained and uses no external
source theorem. Its finite evidence checks constructions, not the
universal density or continuity argument.

The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_transport|sourced-transport sketch]]
would prove convergence from a positive occupation flow with finite
superlevel sets. Such a flow is forward-monotone, so this claim excludes
its proposed continuous binary power-tail supplier. The unrestricted
occupation estimate remains open. This is a restriction on a method,
not a conclusion about convergence or the existence of nontrivial cycles.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5113_no_continuous_binary_burst_flow/evidence/main.py

The exact integer and rational checker constructs 64 expanding centers,
one for each j=1,...,4 and odd residue modulo 32, and follows an actual
positive integer path for each. It also checks the three infinite-family
formulas on specified finite parameter sets and the four control cycles.
Runtime is a few seconds or less. The proof supplies the infinite
statements independently of these finite checks.

## Roadmap

The stated obstruction is proved at author standing. Reopening this
supplier requires escaping the specified asymptotic form; simply adding
continuous binary factors cannot produce a nonzero leading profile.
