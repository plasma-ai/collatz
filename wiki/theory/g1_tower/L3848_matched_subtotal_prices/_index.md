---
name: theory/g1_tower/L3848_matched_subtotal_prices
desc: Matched outside divisors, ancestral payment, and a scoped lower bound for the whole positive-tree price.
tags: []
sources: []
id: L3848
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  For a binary tree of nonzero integer leaves and nonzero subtotals s_x,
  let o_x=out(s_x) and unm(x)=log(o_x/gcd(o_x,o_sib(x))). Define
  J=sum_proper_internal log o_x-2 sum_internal log out(gcd(s_left,s_right)).
  Then J=sum_proper_internal unm(x)-sum_leaves log gcd(o_x,o_sib(x)).
  For every nonroot node x, log(o_x/gcd(o_x,o_root)) is at most the sum
  of unm along its path to the root. On a positive primitive strict row,
  the positive-tree floor J>=Path+Off-Gamma-L_match holds, where Path
  sums log u_J+(p_(J-1)-p_min)log 3 over proper source-containing nodes,
  J is their least omitted toll, Off sums the larger binary or ternary
  endpoint span bound over proper toll-only internal nodes,
  Gamma=sum_proper_internal log gcd(o_x,o_sib(x)), and
  L_match=sum_leaves log gcd(o_x,o_sib(x)). This is a bound on J,
  not on every consumer that evaluates selected node functionals exactly.
status: proved
tier: 0
depends_on: [L3842]
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3848_matched_subtotal_prices

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3848_matched_subtotal_prices/_proof|_proof]]: Proof and exact scope of L3848.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the hypotheses, complete prices, and finite scope. No independent
verification or proof of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3842_coherent_packet_tree/_index|L3842]] supplies the full positive-tree norm identity and its signed-height qualification.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|paid-consumer argument]] explains the remaining
cofinal weighted bound and original-source obligations. Its
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|executable evidence]] reconstructs the finite
witnesses and both control charts.

## Roadmap

The stated algebraic result is complete at author standing. The cofinal
weighted upper consumer and signed source-rank theorem remain open.
