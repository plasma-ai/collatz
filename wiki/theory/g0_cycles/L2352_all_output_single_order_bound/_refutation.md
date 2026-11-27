---
name: theory/g0_cycles/L2352_all_output_single_order_bound/_refutation
desc: "An explicit crossing seed, complete positive path and noneligible terminal valuation ten at multiplicative order seven."
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g0_cycles/L2352_all_output_single_order_bound/_refutation

***

**Verification record.** Author-recorded exact counterexample.

The order of two modulo $127$ is seven: $2^7=128\equiv1$,
and $2,4,8,16,32,64$ are not congruent to one.
The odd seed $v=7$ satisfies $0<3v<127$ and
$\operatorname{oddpart}(127-3v)=53$.
Iterating $Y\mapsto\operatorname{oddpart}(3Y+127)$ gives

    53,143,139,17,89,197,359,301,515,209,377,629,1007,
    787,311,265,461,755,299.

At its terminal vertex,

    3*299+127=1024=2^10.

Thus $\Gamma(127)\ge10>7+1$. No closure computation is needed for this
refutation. The evidence independently replays the path from its seed;
it also closes the complete finite union and finds its maximum to be ten.
The odd output is one and $3<127$, so this is not a counterexample to
an assertion restricted to eligible outputs.

Further exact failures at $d=5461$ and $8191$, with their full paths,
are retained in the research evidence. They are additional witnesses,
not premises of this refutation.
