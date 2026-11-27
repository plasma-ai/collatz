---
name: theory/g1_tower/L3863_future_minimum_state_scale/_proof
desc: Proof and exact scope of L3863.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# theory/g1_tower/L3863_future_minimum_state_scale/_proof

The [[theory/g1_tower/L3863_future_minimum_state_scale/_index|claim card]] states the complete hypotheses and standing.

L1453 gives F=sum_(i=s+1..s+k)d_i>(2/5)N_w. L1452 gives

    alpha F <= (alpha-1+alpha epsilon)N_w
        +(1+epsilon)log2 m_s+epsilon alpha d_s+c(k,epsilon).

Subtracting proves the first statement because
(2/5)alpha-(alpha-1)=delta_0. The specified epsilon range makes the
left coefficient positive. These uses retain the standing and
fixed-dimensional published premise already consumed by L1452;
no new external premise is introduced.

The exit intervals include their selected following odd runs, hence
N_w>=F. At a future-minimum anchor each of those depths is at least
d_s, so N_w>=k d_s. Therefore

    log2(m_s)/d_s >=
      [k(delta_0-alpha epsilon)-epsilon alpha-c(k,epsilon)/d_s]
      /(1+epsilon).

For any desired lower bound, choose k first and then a positive epsilon
small enough that the constant part on the right exceeds it. Finally
let s tend to infinity through future-minimum anchors. H1 makes d_s
tend to infinity, killing the fixed-k constant. This order of choices
never applies a fixed-dimensional theorem at growing k. Such anchors
are cofinal: every tail of an integer sequence tending to infinity has
an attained minimum, and its tail minima tend to infinity.

Following depths may be much larger than d_s. The argument does not
make log m_s divided by their total tend to infinity. Nor may m_s be
identified with an outside-{2,3} normalized subtotal without paying
removed powers and boundary factors. No universal capacity price is
inferred; the retained L3612 family has capacity o(log bank).
