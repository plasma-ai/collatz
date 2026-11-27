---
name: theory/g2_divergence/L4551_count_balanced_formal_horns/_proof
title: "Count-balanced positive-growth formal tapes with different horns \u2014 proof"
desc: "Exact argument and limitations of L4551."
tags: []
sources: []
created: 2026-10-26T18:40:00Z
updated: 2026-10-26T18:40:00Z
---

# Count-balanced positive-growth formal tapes with different horns — proof

***

For consecutive integers $u\ge68$, concatenate the stages

$$Y_u=1^{56u}0^{32u},\qquad
X_u=1^{21u}0\,1^{35u-1}0^{32u-1}1.$$

Both have length $88u$ and $56u$ ones. At every prefix their odd-count
difference $O_X-O_Y$ is zero or minus one: the single early missing one
in $X$ is restored by its last symbol. Runs grow linearly in $u$ and
elapsed times quadratically. Hence every future score
$3d(t+s)-2s$ tends to minus infinity as $s\to\infty$, so each envelope
is finite and attained. Here a pd time means $D(t)=3d(t)$, and H2
means cofinally many pd times of uniformly bounded depth.

Let $t_u$ be the first position of the long zero gap of $X_u$. Its depth
is zero. The next odd run begins at the final one of this stage and
continues into $X_{u+1}$, with length $21(u+1)+1$. Its score relative
to $t_u$ is

$$3[21(u+1)+1]-2(32u-1)=68-u.$$

The following odd run has length $35(u+1)-1$ and score

$$3[35(u+1)-1]-2[32u+21(u+1)+1]=58-u.$$

For runs of the first type in successive later stages, the score drops
by $176v-63$; for the second type it drops by $176v-105$ at stage
$v$. These quantities are positive. Within a run the score drops by
five at each position, and zero positions have nonpositive scores.
Both displayed first scores are nonpositive for $u\ge68$. Therefore
$D_X(t_u)=d_X(t_u)=0$, proving formal H2.

At a position of $Y_u$ with $r$ ones remaining, its present run and
the next stage's run give

$$D_Y(t)\ge\max(3r,104u+168-2r)\ge(312u+504)/5.$$

At any zero position in this stage, the next run gives at least
$104u+168$. Thus $D_Y(t)\to\infty$ throughout the tape. In particular
the depths at pd times tend to infinity; pd times are cofinal because
an attained maximizing future time is itself pd.

Each complete stage multiplies $P_t$ by
$(3^{56}/2^{88})^u>1$, since $3^7>2^{11}$. Within a $Y$ stage the
multiplier never drops below its starting value. The $X$ multiplier is
either that of $Y$ or a third of it. Consequently both tend to infinity.
Every positive real branch history on either tape diverges by the affine
iteration, or by [[theory/g2_divergence/L4550_positive_bank_divergence_transport/_index|the positive-bank identity]].

## Exact scope

The construction refutes a formal count-only H2 transport implication.
It does not refute transport from finite affine transition identities,
or from further arithmetic of one ordinary integer. Finite literal
positive integer lifts exist and are checked at one, two and four stages;
their sources vary between horizons and between tapes. No compactness
argument turns them into a positive ordinary infinite source. Formal
growth occurs for the quinary control as well and implies no exclusion
there. The depth and pd definitions used in this construction are the
stated ternary formal definitions.
