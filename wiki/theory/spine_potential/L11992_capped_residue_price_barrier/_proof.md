---
name: theory/spine_potential/L11992_capped_residue_price_barrier/_proof
desc: "Complete author argument for L11992 at its stated scope."
tags: []
sources: []
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:01:32Z
---

# theory/spine_potential/L11992_capped_residue_price_barrier/_proof

***

Only the band containing y_M has a nonzero coordinate. In that band, any
ball either misses y_M or contains mass P_(J_M). Since j<=D(J_M) and
rho>1, P_(J_M)<=2^(J_M)rho^(-j). Thus every stated upper constraint holds.
This is a vector in the upper-price relaxation, not a proposed orbit tail.

Writing t=theta K log_3 2 and using 0<=t-floor(t)<1 gives

```text
2^(K(1-alpha)) <= P_K < rho 2^(K(1-alpha)).
```

Now K_M=M-1, while 2^(J_M) is comparable to 3^M with absolute constants.
Consequently, with positive comparison constants independent of M,

```text
a b^M P_(J_M)/P_(K_M)
  = Theta([b (3/2)^(1-alpha)]^M).
```

The bracket exceeds one for alpha<=1. This proves unbounded growth.
The multiplier a b^M is the genuine R_M block multiplier from
[[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|the guarded residual identity]],
with x_M in R_M because M is odd. The ratio is a single positive terminal
charge before any nonnegative source prefix, so the prefix cannot repair
this upper-price estimate.

For alpha>1, P_K tends to zero. The deepest allowed ball containing any
fixed chosen integer of B_K has proposed mass at most C P_K, which is
less than 1 for all large K and any fixed C. It cannot bound H_1=1 there.

The exact evidence illustrates the unbounded family at rho=29/10 and
D(K)=floor(K/3), including odd M<=41. At M=41 the certified price ratio
exceeds 10000. These finite checks are not the proof of unboundedness.
The theorem rejects only the stated positive upper-price induction; it
does not refute an actual Green profile or signed future comparison.


**Verification record.** This is an author-recorded argument. The
[[research/spine_potential/late_source_green/terminal_prefixes/evidence/_index|exact evidence]]
checks the stated finite inputs; it does not supply independent verification
or prove an open uniform estimate.
