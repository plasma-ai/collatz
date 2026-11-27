---
name: research/spine_potential/pointwise_slack
desc: |
  A conditional integer-path exclusion sketch with profile-dependent arithmetic, complete banks and signed indices.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T08:51:00Z
---

# research/spine_potential/pointwise_slack

[[research/spine_potential/_index|..]]

[[research/spine_potential/pointwise_slack/blocks|blocks]]: Shared projection maps pay boundary banks explicitly but leave the uniform arithmetic conversion open.

[[research/spine_potential/pointwise_slack/duals|duals]]: Signed congruence compression retains prefix support, full index, and every historical boundary bank.

[[research/spine_potential/pointwise_slack/failures|failures]]: Exact scopes of failed compression, positive-flag, interpolation, window
cancellation and real-tail deductions, with the surviving repairs.

[[research/spine_potential/pointwise_slack/profiles|profiles]]: Separate cycle consequences of finite suppliers and the exact lower-profile replacement.

[[research/spine_potential/pointwise_slack/relations|relations]]: Persistent integral relations, exact quotient denominators, and the scoped cost of paying full lifts.

[[research/spine_potential/pointwise_slack/segments|segments]]: A uniform finite-segment supplier, its complete consumer, and the limits of quantitative confinement.

[[research/spine_potential/pointwise_slack/tails|tails]]: Real-tail identities, a uniform analytic stopping price, and the unpaid ordinary-source arithmetic.

[[research/spine_potential/pointwise_slack/trees|trees]]: Full subtotal/gcd accounting, a negligible backfill budget, and finite
tests of scale and noninterval packet stopping rules.

***

## Target and exact model

For some h>=2, exclude an infinite path from one ordinary positive
integer M prime to six, with every bank m_i and toll C_i positive and
prime to six, satisfying

```text
m_0=M, 2^K_i m_(i+1)=3^D_i m_i+C_i,
D_i,K_i>=h, K_i tending to infinity, log2 C_i<=.951K_i,
log2 m_j-log2 M<=(log2 3-1)sum_(i<j)K_i+c
```

for one finite c>=0. The reduction from an actual divergent Collatz
orbit to this generalized path is a separate provisional premise; it
is not examined or proved here. This account proves neither the path
exclusion nor the Collatz conjecture. A different finite CRT source at
each horizon is not a path in this model.

There is a cycle obligation inside this target:
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|G_h
excludes unbounded minimum-K cycles through each fixed bank]]. No single
repeated cycle tests K_i tending to infinity. The
[[research/spine_potential/pointwise_slack/profiles|supplier scopes]] distinguish
that necessary fixed-bank consequence from the stronger repetition
consequences of the unprofiled T, U and AC claims.

Write a=log2(3), theta=a-1, rho=.049, delta=.01 and use base-two logs.
For n edges define B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i, N=B_n,
X=2^N m_n and Lambda=N-log M-sum log C_i. The positive leaves
x_0=3^E_n M and x_(i+1)=2^B_i 3^(E_n-E_(i+1))C_i sum to X.
Their prefix through x_j is 2^B_j 3^(E_n-E_j)m_j.

## Current conditional argument

1. **Open arithmetic input.** Fix a nondecreasing integer lower profile
   phi(i)>=h tending to infinity and impose K_i>=phi(i). Seek
   Lambda<=delta log X+A_h H_D+B_(M,c,phi), where
   H_D=sum(1+log(D_i+K_i)), A_h is independent of length and profile,
   and B_(M,c,phi) is finite. Under the explicit fixed-depth premise,
   [[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_index|L8846]]
   identifies this with G_h. It is not a strictly weaker keystone.
2. **Proved consumer.** Positivity and the envelope give E_j<=B_j+c/a.
   Concavity gives H_D=o(N) when K_i tends to infinity. The floor and
   envelope give Lambda-delta log X>=(rho-delta*a)N-(1+delta)log M-delta*c,
   with positive coefficient. Any counterpath supplies its lower
   profile phi(i)=min_(l>=i)K_l, so the input excludes it.
3. **Proved full tree bookkeeping.** The
   [[research/spine_potential/pointwise_slack/trees|subtotal/gcd identities]]
   retain all leaves, proper subtotals and full joining gcds.
   [[theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_index|L8834]]
   bounds every backfill gain by the real carry, which is o(n).
   Only joins advancing the record frontier can supply linear gain.
   **[GAP 1]** Construct a nonlocal stopping rule that pays the creation
   and later use of every record-bank divisor. No such rule is proved.
4. **Proved complete block prices, open conversion.**
   [[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_index|L8842]]
   gives P_res<=aN/59+O_(M,c)(log N)+R_n at scale 60, R_n=o(n).
   **[GAP 2]** Prove a profile-dependent arithmetic conversion from
   these data; a small residual does not remove the retained aE_n.
   Its consumer has .01a+a/59<rho. The unprofiled
   [[theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion/_index|AC]]
   remains a separate open, stronger sufficient statement.
5. **Proved analytic slice input, open source arithmetic.** On eventual
   D>=K the envelope window forces eventual D=K. Real tails then exist
   and remain below 4/5. The
   [[theory/g1_tower/pointwise_slack/L8847_tail_stopping_price/_index|uniform
   analytic stopping price]] is o(N). **[GAP 3]** The
   [[theory/g1_tower/pointwise_slack/L8853_ordinary_source_tail_supplier/_index|ordinary-source
   tail upper bound]] is open. It excludes the comparable-clock subcase
   if proved; sharp drops and general D<K remain outside that consumer.
6. **Tested signed repair with retained debt.**
   [[theory/g1_tower/pointwise_slack/L8850_signed_dual_index/_index|Short
   signed duals have exact prefix support and denominator/index debt]].
   Full-bit normalization pays at least N on every complete partition.
   **[GAP 4]** Exploit the retained cyclic quotient arithmetically with
   the same source and all joining coefficients. Cyclicity is not a
   dimension-uniform arithmetic theorem.

The exclusion remains open at these arithmetic links. A fixed-dimensional
theorem gives a separate finite constant at each dimension. Neither tree
normalization nor a change of coefficient basis supplies uniformity.

## Tested failures and their remaining scope

[[theory/g1_tower/pointwise_slack/L8835_source_paid_interval_uncrossing/_index|The
source-one entry through bank 113]] refutes payment only by the original
source and real carry. It does not refute all paid nonlocal record trees.
[[theory/g1_tower/pointwise_slack/L8840_packet_floor_tax/_index|Packet
taxes]] retain every discarded deficit and hole clock;
[[theory/g1_tower/pointwise_slack/L8849_flat_packet_barrier/_index|the flat
source-alone barrier]] concerns only fixed-arity partitions on slow clocks.

The [[research/spine_potential/pointwise_slack/tails|tail analysis]] retains
the local-amplification counterexample, sparse-endpoint failure, and
cubic-spike clocks. The [[research/spine_potential/pointwise_slack/duals|signed
analysis]] tests full frames, adaptive volume cuts, geometric cuts and
coordinate allocations on the exact 256-edge path. The
[[research/spine_potential/pointwise_slack/relations|integral relation analysis]]
and [[research/spine_potential/pointwise_slack/blocks|complete block maps]]
record the earlier lift and boundary costs. Their failures are scoped;
none rules out an arithmetic use of retained data.

## Next link and integrality

The remaining record construction must charge creation of an internal
bank before spending its divisor at a later join. A signed alternative
must relate successive retained block phases rather than discard their
cyclic quotient. The source-one/internal-113 example tests local payment;
the source-one 256-edge path tests repeated costs. The source-seven and
source-eleven paths test different bank scales. Cubic drops and alternating
tolls test any use of a real-tail bound to pay amplification.

All constructions keep one ordinary M, full dyadic and ternary clocks,
primitive unit tolls and every joining bank. Native minus lacks the
positive carry and packet bounds; native five has a different multiplier
and native floor margin. The signed index algebra passes both controls,
so an exclusion still needs additional positive-three arithmetic.

All settled results here are author-recorded tier 0. The shared
[[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] reconstructs
the finite witnesses; it establishes no infinite extension or independent
review. The unprofiled suppliers keep their original statements and open
standing. No equivalence to those stronger statements is asserted.
