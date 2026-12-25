---
name: theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_proof
desc: Evertse bounds total clock for floor cycles through each fixed bank and at each fixed length, with the length-dependent constant retained.
tags: []
sources: []
created: 2026-10-28T11:10:47Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_proof

***

## Per-bank cycle obligation and its exact remaining price

Put a=log2(3). For a chosen h>=2 and each fixed positive bank b prime to six, write PC_h(b) for:

```text
The minimum K_i among edges of a positive integral floor cycle through
b, with every D_i,K_i>=h, is bounded over all such cycles.
```

If the L3797 infinite-path exclusion holds at the chosen h, it implies
PC_h(b) for each b. Otherwise choose cycles through the same
b with minimum K tending to infinity. For each finite cycle let F be
its maximum prefix envelope excess
`log2(m_t/b)-(a-1)N_t`. Repeating the preceding cycle returns to b and
adds positive clock. Finitely many repetitions make the accumulated
clock large enough to absorb F for the next cycle. Concatenating in
this way produces one ordinary-integer path, with one fixed envelope
constant, K_i tending to infinity, and all D_i,K_i>=h. Thus it would
contradict L3797. No single repeatedly used finite cycle has tending
clocks and no such exclusion is inferred for it.

The fixed-length portion of PC_h(b) can be paid with the held theorem,
without a growing-dimensional constant. For a cycle of exactly r
edges, full elimination gives positive integer summands

```text
y_0=3^S b,
y_(i+1)=2^N_i 3^(S-S_(i+1)) C_i,
sum_(k=0)^r y_k=2^N b.
```

Their common gcd g is prime to six and divides b. Indeed y_0 is odd
and the last toll term is prime to three. The normalized vector has
height at most 2^N b, at least one odd coordinate, sum of binary
valuation N, and product of outside parts at most
`b product C_i`. All its nonempty subsums are positive. Applying
Evertse 1984, Theorem 2 (14), with these **r+1 fixed coordinates** and
selected place two gives, for every fixed epsilon>0,

```text
(1-epsilon)N
  <= log2 b+sum_i log2 C_i+epsilon log2 b+C_(epsilon,r),
(.049-epsilon)N <= (1+epsilon)log2 b+C_(epsilon,r).    (P18)
```

Choose epsilon<.049. For each fixed b and fixed r, the total clock of
these cycles is bounded. The original theorem was reread and this
application re-derived; no effective value of its constant is claimed.
The r=1 case can first cancel b from `2^K b=3^D b+C`, giving the
stronger fixed-pair bound
`(.049-epsilon)K+log2 b<=C_epsilon`.

This does **not** prove PC_h(b). A ladder with minimum clocks tending
to infinity must have unbounded cycle lengths, and (P18) has the
explicit unpaid constant C_(epsilon,r). Controlling that dependence,
or a different whole-history argument for those long cycles, is an
extra mathematical target charged to the route. It is not hidden in
O_h(1), in a bank-height term or in the assertion that a fixed-pair
constant is uniform. The present transport and convergent calculations
do not pay it. No claim that h is cycle-free is used.

The directed filter was also tested exactly. One-edge floor cycles
include

```text
b=1, D=46, K=73,
C=2^73-3^46=581794846086789331463,
C^1000 <= 2^69423.
```

Repeating this cycle satisfies the positive path equation and the
envelope with c=0, and has all D,K>=h for every h<=46. It has bounded
clocks. Any proposed supplier or route that excludes it from those
hypotheses alone is false. The weaker examples (2,4,7), (5,8,13) and
(41,65,2^65-3^41) were also fed through the endpoint constructions.

`per_bank_cycle_controls.py` exhausts the one-edge cases with K<=4096
for b=1,5,7. It finds respectively 36,6,4 cases, whose largest witnessed
values of min(D,K) are 46,41,41. For K>=12 the eligible interval below
2^K contains at most one power of three, since
`3^1000<2^(49*12+1000)`; this justifies testing only the largest power
there. These are finite enumeration results, not global bounds or a
search of multiedge cycles.
[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_index|L15004]]
(tier 0) proves that the one-edge lists are complete at every clock:
with D,K>=2, a one-edge floor cycle at any bank has K<=73, D<=46 and
b<=13. So no one-edge floor cycle has min(D,K)>46. No h above 46 is
certified free of multiedge cycles.

`projective_cycle_checks.py` verifies the complete sum, gcd, primitive
outside product and height account in (P18) on 16 cyclic controls,
including the generalized cycles through banks one and seven obtained
from the complete 1->7->1 bank prefix. It also checks 36,302 instances
of (P6). The signed cycle `8=9-1` and the multiplier-five cycle
`32=25+7` obey the transported algebra in their respective primes.
They are not excluded: positivity is required for the positive subsum
height account, and the upstream ternary closing coefficient is still
what separates multiplier three from five.

Standing against the target: the fixed-length bound is proved at
author level; PC_h(b) at unbounded length is open. It is a necessary
extra target of this L3797 route, with its entire growing-length
arithmetic price displayed. No L3789 uniform cycle-mean supplier is
being asserted, and there is no new K-strength classification.

**Verification scope.** Author-recorded argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|shared finite evidence]] replays the exact controls; no independent tier is inferred.
