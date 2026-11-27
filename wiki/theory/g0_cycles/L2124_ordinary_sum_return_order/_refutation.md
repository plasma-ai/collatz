---
name: theory/g0_cycles/L2124_ordinary_sum_return_order/_refutation
desc: "Three exact unit-forcing return reversals and the full ordinary-source hypothesis each one lacks."
tags: []
sources: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-26T22:36:06Z
---

# theory/g0_cycles/L2124_ordinary_sum_return_order/_refutation

***

For a rational source word, compute its unique periodic orbit by
$x_0=\rho(w)/(2^{\sum w}-3^{|w|})$. The following primitive words
both have (t,a)=(10,16), D=6487 and M=124585:

```text
w1 = (2,4,3,1,1,1,1,1,1,1,1,2,1,1,1,1,1,1,1,6)
w2 = (1,1,1,1,1,1,2,2,3,4,3,2,3,1,1,1,1,1,1,1).
```

Cuts below are zero based. At cut 4 of w1, the graph data and two
paths, including their terminal values, are

```text
alpha = (1,1,1,1,1,6,1,2,1,1)
H = (5,5,5,5,5,5,0,1,3,5)
S = (543,831,1263,1911,2883,4341,204,307,231,351,543)
R = (367,551,827,1241,1862,2794,131,197,148,224,352)
T = (376,568,856,1288,1936,2912,137,206,155,233,350).
```

Each edge satisfies $2^{\alpha_i}R_{i+1}=3R_i+2^{v_2(R_i)}$,
and likewise for T; every value lies strictly between 0 and S_i and
has valuation at most H_i. Yet G(367)=352>350=G(376).
The rational source minimum is 660311/124585>1 and its U at this cut
is -273079/124585, so it has ordinary S but not full ordinary closure.

At cut 0 of w2, alpha=(1,1,1,1,1,1,2,2,3,3) and
H=(1,3,4,6,6,6,6,5,4,2). The preceding edge has alpha=3>H=2.
Nevertheless G(166)=155>154=G(169). At cut 3 of the same word,
S_0=751 and 370+381=S_0, while G(370)=352>350=G(381).
The complete paths are in the retained witness file. The latter pair
loses complementarity immediately: R_1+T_1=1128<S_1=1159. Its
initial valuations are 1 and 0, whereas H_0=6. Thus initial
complementarity is weaker than a pair coming from the source.

For any two admissible paths, with q_i=v2(R_i), r_i=v2(T_i),

$$2^a(T_t-R_t)=3^t(T_0-R_0)+\sum_i c_i(2^{r_i}-2^{q_i}).$$

The right sides for the three witnesses are respectively -131072,
-65536 and -131072. This is an exact return defect, not rounding
error. Exhausting the finite domains gives 32, 19 and 89 return
edges; each return graph is acyclic. The maximum successive return
lengths are 1, 2 and 2. No positive integer Collatz cycle is hidden in
these controls.

**Verification.** Author-recorded exact arithmetic, tier 0. The
[evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md)
recomputes the rational sources, every strip edge, the defects and
the complete finite return graphs. Complete-return order, reset-cut
order and initial-complement order are false at their stated relaxed
scopes. The source two-cycle implication in L2123 remains intact.
