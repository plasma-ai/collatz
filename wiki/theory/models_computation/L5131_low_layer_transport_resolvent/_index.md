---
name: theory/models_computation/L5131_low_layer_transport_resolvent
title: "L5131: a bounded lowest-layer transport resolvent"
desc: "Exact residue classes modulo nine bound all cumulative incoming transport that remains in the j=1 burst layer by 46 times a square-summable power envelope."
tags: []
sources: []
id: L5131
statement: "For positive odd n define pi(n)=(k+s,v) by n+1=2^k 3^s v with gcd(v,6)=1, and Q(j,v)=pi(oddpart(3^j v-1)). Let S={(1,v): v>1, gcd(v,6)=1}, let (Af)(x)=sum_{y in S: Q(y)=x} f(y) for x in S, and put b(1,v)=v^(-3/5). For every finite G>=0 and every nonnegative g on S with g<=G b, the nonnegative series sum_{t>=0} A^t g is pointwise at most 46 G b. Consequently its finite partial sums have uniformly bounded ell^2(S) norm."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:49:54Z
updated: 2026-10-26T08:49:54Z
---

# L5131: a bounded lowest-layer transport resolvent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5131_low_layer_transport_resolvent/_proof|_proof]]: A two-class triangular decomposition and exact geometric tails give the constant 46 for the nonnegative restricted resolvent.

***

## Statement and scope

Use the exact burst quotient Q(j,v)=pi(oddpart(3^jv-1)), where
pi(n)=(k+s,v) comes from n+1=2^k3^s v, gcd(v,6)=1. On
S={(1,v): v>1, gcd(v,6)=1}, retain only edges whose source and target
are both in S, and call their incoming transport A. Set p=3/5 and
b(1,v)=v^(-p).

For every nonnegative g<=G b, with G finite,

\[
\sum_{t=0}^{\infty}A^t g(1,v)\le46Gv^{-3/5}. \tag{1}
\]

The series and all incoming sums have their nonnegative extended-real
meaning before the estimate proves finiteness. Since 6/5>1, (1) also
gives uniform square summability of the partial sums on S.

**Standing.** The [complete proof](_proof.md) is author-recorded, tier 0.
It sums every inverse tail through exact classes modulo six of the
halving exponent. There is no numerical extrapolation or external premise.

**Boundary.** The operator A absorbs both exits to j>=2 and entry into
the root (1,1). Estimate (1) concerns all stays within S; it makes no
claim about returning mass after an exit. In particular it does not
establish uniform occupation on the full quotient.

## Verification

Read the residue calculation and the two rational power comparisons in
the proof. The companion
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/_index|exact transport probe]]
also checks the residue rule on a finite target range and the exact
rational comparisons. Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/main.py

The infinite series bound follows from the proof, not from that range.

## Roadmap

The restricted bound is proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|sourced occupation sketch]]
still needs a bound retaining joint sparse support across high returns.
[[theory/models_computation/L5130_no_finite_power_transport_cone/_index|Finite power cones fail]]
even after all j=1 stays are eliminated, so (1) does not close that gap.
