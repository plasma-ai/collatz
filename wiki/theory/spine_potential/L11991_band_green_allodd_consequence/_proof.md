---
name: theory/spine_potential/L11991_band_green_allodd_consequence/_proof
desc: "Complete author argument for L11991 at its stated scope."
tags: []
sources: []
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:01:32Z
---

# theory/spine_potential/L11991_band_green_allodd_consequence/_proof

***

Let y be odd, 1<=M<=v3(2y+1), v=(2y+1)/3^M, and x=2^M v-1.
Both v and x are positive odd integers, v2(x+1)=M, and
3^M v=2y+1=3 mod4. Hence x is in R_M. The
[[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|actual residual block identity]]
gives, first at finite horizons and then by monotone convergence,

```text
g(x)=sum_(t=0..M)b^t+a b^M g(y).
```

This is an identity of extended nonnegative quantities. The assumed band
bound makes g(x) finite. If x belongs to B_K, positivity yields
g(x)<=C2^K<=Cx. Since x<(2/3)^M(2y+1), division by a b^M proves the bound.
For odd M, y=(3^M-1)/2 is odd and v=1, giving the displayed family bound.
Its power of 3 is (2/b)^M=3^(M(5log_3(2)-1)/4).

The hypothesis is the uniform **unweighted** band estimate. No converse from
L529 and no implication from the original L7773 norm to this particular
hypothesis is asserted. The argument retains the actual integer x and its
actual integer image y; it does not replace them with residue averages.


**Verification record.** This is an author-recorded argument. The
[[research/spine_potential/late_source_green/terminal_prefixes/evidence/_index|exact evidence]]
checks the stated finite inputs; it does not supply independent verification
or prove an open uniform estimate.
