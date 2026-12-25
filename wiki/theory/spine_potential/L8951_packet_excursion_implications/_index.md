---
name: theory/spine_potential/L8951_packet_excursion_implications
desc: "The packet bound lies between two different polynomial excursion bounds; neither reverse implication is asserted."
tags: []
sources: []
id: L8951
statement: |
  Let T be the positive shortcut Collatz map, lambda_t(n)=3^o_t(n)/2^t, u be L8943's transported price and K(y)=sup_(n,t:T^t(n)=y)u(n)lambda_t(n)^(1/4). Write EXC(gamma) for the existence of C such that T^t(n)+1<=C(n+1)^gamma for all positive n and all t>=0. EXC(gamma), gamma<=55/2, implies K(y)^4<=13^4 C^(1/5)(y+1)^(4/5). Conversely K(y)^4<=P(y+1)^(4/5), P finite, bounds both the full orbit maximum and the length of every distinct prefix from m by (16*6^(5/6))^6 P^30(m+1)^180 and implies EXC(180). These are conditional implications, not an equivalence at a common exponent.
status: proved
tier: 0
depends_on: [L8943, L8945, L13350]
created: 2026-10-28T00:00:00Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/L8951_packet_excursion_implications

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8951_packet_excursion_implications/_proof|_proof]]: The packet bound lies between two different polynomial excursion bounds; neither reverse implication is asserted. Complete argument and scope.

***

The [[research/spine_potential/late_source_green/packet_envelope/_index|packet construction]]
reduces its open PACKET condition to the displayed bound on K.
[[theory/spine_potential/L8943_all_odd_source_transport/_index|L8943 supplies the transported-price majorant]],
[[theory/spine_potential/L8945_dominant_stream_partition/_index|L8945 supplies domination of every original source]],
and [[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|L13350 supplies the distinct-integer carry bound]].
The implications disclose the quantitative strength of the proposed norm.
They are not a proof that no source-paid transfer can establish it.
For gamma>=2,
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) shows that EXC(gamma) is the open coefficient price L9002 with exponent gamma-1]],
at another constant.

## Roadmap

The conditional implications are proved. PACKET, EXC(55/2), EXC(180),
and L529 remain open. No necessary polynomial bound for L529 is asserted.

The [complete argument](_proof.md) gives the stated scope.

- [ ] The converse half of the proof cites L8945 for the inequality
  v(m)lambda_t(m)^(1/4)<=K(T^t(m)) for every m, and this page says L8945
  supplies domination of every original source. L8945's statement does not
  assert that inequality. It is the last step of L8945's proof; the statement
  has only K>=v and the bound on lambda_t(m) when sum_y K(y)^2 is finite. A
  proof of the inequality here, or a clause for it in L8945's statement,
  would close this.

## Verification

Author-recorded only. The analytic argument carries its universal
quantifiers; the
[[research/spine_potential/late_source_green/half_descent/evidence/_index|exact finite checks]]
reconstruct the specified witnesses and boundaries. They do not establish
any open global Green norm. No independent review or Lean warrant is asserted.
