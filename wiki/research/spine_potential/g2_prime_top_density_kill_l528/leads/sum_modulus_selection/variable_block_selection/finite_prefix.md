---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/finite_prefix
title: An effective bound for a prescribed variable-composition prefix
desc: |
  The weighted remainder remains nonzero on finite literal realizers
  once the cylinder precision exceeds its valuation. This gives an
  effective prescribed-prefix bound, without asserting a uniform P5
  escape time.
tags: []
sources: []
created: 2026-10-20T19:40:53Z
updated: 2026-10-20T19:40:53Z
---

# An effective bound for a prescribed variable-composition prefix

**Standing.** Author-recorded consequence of
[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774's exact
integer forms]] and the direct cylinder identity in
[[theory/g2_divergence/L775_quadratic_event_block_exclusion/_proof|L775's
proof]], both at tier 0. This concerns agreement with a prescribed germ,
not departure from the depth alphabet `{2,3}`.

Fix `m>=1`, `a,h>=0`, put `p=m+a`, and use `V_n,D_n,Lambda_n`
from L774. Set

```text
B_h=4*512^h,
K_n=floor((V_n+9h+2)/9)+1.
```

If a positive integer anchor `z` realizes the first `K_n` macro words
of L775's source, then

```text
2^(V_n+9h+2)
  < [3072*729^h(z+4)+8192*512^h] Lambda_n.             (1)
```

**Proof.** The literal cylinder gives
`v_2(z-z*)>=C_(K_n)=9K_n+S_(K_n)>V_n+9h+2`.
Write `theta=T_(x^m)((2/3)x^p)` and `A_z=3*729^h(z+4)`.
The seed identity yields

```text
A_z-B_h theta=3*729^h(z-z*).
```

The integer

```text
M_n(z)=A_z Qhat_n(1)-B_h Phat_n(1)
      =(A_z-B_h theta)Qhat_n(1)
        +B_h[Qhat_n(1)theta-Phat_n(1)]
```

has exact valuation `V_n+9h+2`: the first term has greater valuation,
while the second has that valuation by L774. Hence it is nonzero.
Its integer height is less than
`(1024 A_z+2048 B_h)Lambda_n`, giving (1). ∎

For each fixed parameter triple and proposed anchor `z`, search over
`n=1,2,...` for the first failure of the strict inequality (1), using
exact integer powers. The search terminates by L774's quadratic
margin. The depth code must disagree with the prescribed word before
all `3K_n` depths have been completed.

For example, when `(m,a,h)=(1,0,0)`,

```text
V_n=(27n^2+49n+20)/2,
Lambda_n=3^n 729^(n^2+n),
2^(V_n+2)<(3072z+20480)Lambda_n.                       (2)
```

Since
`V_n+2-log_2 Lambda_n>(7n^2+25n+24)/2`, a successful stopping
index is `O(sqrt(log(z+1)))` and its prescribed depth-prefix length is
`O(log(z+1))`. The constants for general fixed `m,a,h` may depend on
that triple. At the first disagreement, the integer may still have
depth two or three. Thus (1) and (2) prove neither uniform P5 escape
nor a germ-independent stopping-time estimate.
