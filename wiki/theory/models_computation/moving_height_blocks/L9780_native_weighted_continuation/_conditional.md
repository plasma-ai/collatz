---
name: theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation/_conditional
desc: The open weighted continuation implies high-height thirty-two-boundary descent, conditional on no model substitution.
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation/_conditional

***

Set c_h=(7/3)(29/30)^h. The
[[theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_index|proved initial native estimate]]
gives W_1<c_h W_0 with W_0=2^(h-1). Assuming the open statement
for j=1,...,31, induction gives

\[
|E_{32}(h)|\le W_{32}(h)\le2^{h-1}(7/3)^{32}(29/30)^{32h}<1
\quad(h\ge71).
\]

The first inequality holds because each summand of W_32 is at least
one. At h=71 the final upper bound is below one by the exact integer
comparison 2^70*7^32*29^2272<3^32*30^2272. Each increment of h
multiplies it by 2(29/30)^32<1. These comparisons are replayed by the
shared `--weighted-only` evidence.

The nonnegative integer |E_32(h)| is therefore zero. This rounding
argument concerns a native count; an expected count in an independent
model cannot be rounded in this way.

Now assume separately that every positive integer below 2^71 reaches
1. For odd x of larger height, the empty survivor set supplies an actual
boundary B^j(x)<x, j<=32; ordinary strong induction proves its
convergence. Even sources reduce to odd ones by halving. This proves
the conditional implication, not the weighted premise. The finite base
asserts ordinary convergence only, not a 32-block bound on its sources.

The native 3x-1 cycles invalidate that map's corresponding convergence
base. For 5x+1 the required decaying initial moment is unavailable.
The conditional argument consequently gives no false convergence result
on the controls. No claim about D16 follows from this 32-block route.
