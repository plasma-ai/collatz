---
name: research/g0_cycles/higher_support_literal_descent/joint_placements
desc: "Full-conductor counts need coupled choices; source-height reset bounds give a literal rank certificate and a live finite selection problem."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:17:22Z
---

# research/g0_cycles/higher_support_literal_descent/joint_placements

[[research/g0_cycles/higher_support_literal_descent/_index|Descent sketch]]

***

The full least-source target is unchanged: construct a nontrivial
ordinary literal cycle below one fixed original rank, (primitive odd
period, maximum). Full-conductor selection and arbitrary-source
coverage remain open. The
[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_index|reset displacement criterion]]
supplies a maximum certificate before solving the conductor equation;
the [[theory/g0_cycles/L2536_height_guarded_placement_count/_index|source-conditioned count]]
is the remaining link for that construction.

## Why a single modular count is necessary

Put $B_s=(1^s,2,2)$ for $s\in\{0,1,2\}$ and compare the two
targets $1^{s+1}3$ and $1^s31$. If $u$ is a cyclic list of such
blocks, the all-first-choice target has numerator $\rho_0$.
Its positive weights are

$$
w_i=2^{s_i+1+A_{<i}}3^{K_{>i}},\qquad
\sum_iw_i=\frac{\rho_u+D}{7},
$$

and changing choice i adds $3w_i$ to the full numerator. Thus
the entire source gcd $G=\gcd(D,\rho_u)$ is retained exactly when

$$
3\sum_{i\in J}w_i=\sum_iw_i\pmod G.              \tag{1}
$$

For the primitive source with s-list $(0,0,1,2,1,2)$, the exact
data are $K=18$, $A=30$, $D=686321335$, $G=35$. Among all 64
binary choices, 20 satisfy closure modulo five and seven satisfy
closure modulo seven. None satisfies (1) modulo 35. The source
is a positive rational unit-forcing cycle, with minimum
$62125919/19609181>3$; it is not ordinary. This disproves universal
nonvanishing on the rational domain and any inference based only
on separate-prime success. It does not disprove an ordinary-source
nonvanishing theorem.

Enlarging the dictionary repairs this guard. Allow every rotation
of $1^{s_i+1}3$ at each block. Exactly 21 of the 576 choices retain
all G, and one has lower original rank: the repeated target
$(313111)^3$ has primitive period six and maximum $751/59$.
Its period is compared with the original source period 18, never
with a repeated source.

Rank remains a separate condition. For the s-list
$(0,0,0,0,1,1,2,2)$ the primitive totals are $(22,38)$ and G=343.
All 2304 local rotations give five full-conductor targets, none
with lower original rank. Allowing all placements of eight threes
among 22 exponents gives 319770 words, 1188 full-conductor closures
and 330 lower ranks. A best target has primitive period 11 and
maximum $2268241/347141$. Thus crossing block boundaries matters;
local rotation failure is not a full-placement obstruction.

## Reset displacement gives a rank certificate in advance

For a primitive V source, write its aligned binary word as
$w=P^{r_1}E\cdots P^{r_N}E$, where P=(1,2), E=(2), and
$r_i\ge1$. Let $Y_i$ be the w-phase before $E_i$ plus five.
In this coordinate P multiplies by c=9/8 and E sends Y to
$3Y/4+3/2$.

Move the reset positions by nonnegative integers $d_i$ and set

$$
t_i=r_i+d_i-d_{i-1}\ge0,\qquad
v=P^{t_1}E\cdots P^{t_N}E.                         \tag{2}
$$

The full cyclic equation gives
$Y_i'\le c^{d_i}Y_i$. Consequently the inequalities

$$
c^{d_i}Y_i<\frac76\max_jY_j                       \tag{3}
$$

guarantee strict maximum descent from the original V source.
Every target in (2) already has the correct totals and literal
closure. Positivity and nontriviality hold because a positive-D
binary cycle with at least one P has all phases above one.

Put $T_i=\sum_{j\le i}r_j$ and
$B_i=2^{3T_i+2(i-1)}3^{2(R-T_i)+N-i}$. Then the exact remaining
conductor condition is

$$
\sum_iB_i(8/9)^{d_i}=0\pmod G.                    \tag{4}
$$

This is one congruence with the cyclic constraints (2), not a list
of independently chosen congruences. An ordinary source has G=D;
a solution gives ordinary target values and all adjacent ordinary
unit-forcing equations. The
[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_proof|proof]]
derives (2)--(4) from the centered source return equations.

Binary displacements satisfy (2) and (3) automatically and yield
$M_v+7\le(27/28)(M_u+7)$. In that window (4) simplifies to

$$
\sum_{d_i=1}B_i=2\sum_iB_i\pmod G.                \tag{5}
$$

The simplicity of (5) does not imply nonvanishing. One retained
counterexample has source runs

    (1,1,1,2,3,1,1,1,9,2,3,1,5,3,4,1).

Its primitive totals are (94,149), which are coprime, its full
G is 215663, and its minimum is above 1,000. All 65536 binary
vectors miss (5). Thus neither a large positive floor nor coprime
primitive totals repairs this restricted dictionary.

## The source-height repair survives its first tests

A third displacement is permitted where $c^2Y_i<(7/6)Y_{\max}$,
equivalently $Y_i<(224/243)Y_{\max}$. The reset may move further
there because that part of the source is sufficiently below its
maximum. Neighboring displacements must still give nonnegative
target runs. These are literal changes to the target word, not
rounding or integer seed selection.

Of 109 retained singular primitive V sources, 88 have binary
solutions. Every one of the 21 failures has a solution with entries
zero, one or two satisfying all the height and cyclic constraints.
Counts are complete in the stated displacement window on each
retained source; the source list itself is not exhaustive.
None is an ordinary nontrivial unit-forcing source.

For the period-94 guard, rotate the source runs to

    (1,1,1,1,2,3,1,1,1,9,2,3,1,5,3,4).

Exactly 54 guarded three-choice vectors close. One is

    d=(0,2,2,1,2,0,0,1,0,0,2,1,0,0,0,0),
    t=(1,3,1,0,3,1,1,2,0,9,4,2,0,5,3,4).

Its target preserves the entire source conductor, remains primitive
of period 94, and has strictly smaller maximum. The
[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence/_index|exact replay]]
reconstructs all source and target values, checks every literal edge,
and counts every permitted vector.

The next link is nonvanishing of (4) in the complete height boxes
(3), or a counterexample after all such choices have been exhausted.
The full source return relation supplies $7\sum B_i=0\pmod G$;
that fact alone does not prove (5), as the high-floor guard shows.
The larger count must also use the source-dependent boxes and their
cyclic adjacency. A transfer recurrence tracks the previous
displacement and the partial residue modulo G, keeping the cyclic
boundary value fixed until the last step. It is an exact finite
test, not a proof that every ordinary source supplies a path.

The repair therefore remains a live construction rather than a
conclusion of impossibility. It retains the same original rank and
all prime powers. Its source grammar, and hence arbitrary-source
coverage for L526, remains independently restricted.

## Integer carries and an actual forced-edit extension

For the paired B_s model, lift (1) to the integer equality

$$
3\sum_i\epsilon_iw_i-W=kG,\qquad
\lceil-W/G\rceil\le k\le\lfloor2W/G\rfloor,
\qquad W=\sum_iw_i.                               \tag{6}
$$

Writing q=D/G, the quotient is $k=q(y_0-x_0)$, the difference of
the ordinary offset-q target and source roots. At a unit boundary
$\eta_i=q(y_i-x_i)$ obeys

$$
2^{s_i+4}\eta_{i+1}=3^{s_i+2}\eta_i
+q\,2^{s_i+1}(3\epsilon_i-1).                      \tag{7}
$$

These are even integer carries on a full-conductor return. Their
height bounds are $-qx_i<\eta_i<q(M-x_i)$, including corresponding
bounds at all internal odd phases. At q=1 they use the full finite
ordinary source height. A fixed carry admits at most one binary
literal extension; (7) reduces its choice to a congruence modulo 16.
Adding a quotient variable therefore does not automatically create
a free local choice or prove a closed carry path exists.

The [[theory/g0_cycles/L2537_monotone_height_edit_closure/_index|monotone height edit theorem]]
does give an actual extension rule. Order every local rotation
$1^{s+1-c}3\,1^c$ by increasing c. Their forcing numerators strictly
increase. Thus all cyclic unit-boundary values increase when any
choice increases. If a unit currently exceeds the source maximum,
every feasible extension must move that unit's three earlier.
Repeat all forced moves. Either a maximal choice still violates
height, proving this upper choice range infeasible, or the process
reaches its componentwise least feasible vector. Further increases
followed by this closure reach every height-feasible vector. All
these words are complete literal returns before the full-G filter.

Two retained paired controls demonstrate what the upper carries add.
Their complete binary counts are 24745052897270 at G=91 and 2160271
at G=497; both sources are rational, with G<D. For the latter,
the forced-edit certificate proves that **no binary target has
smaller maximum**. A separate position certificate excludes every
proper target period, 17, 34 and 51. Thus all its full-G binary
closures fail the original rank. This is a complete family failure,
not a sample and not a refutation of the block-count ranking.

Allowing all local rotations repairs that failure. Start with the
least height-feasible vector, increase choice 1, then 11, then 21,
and apply forced closure after each increase. The final target
preserves all G=497 and has strictly smaller maximum. At G=91,
the binary dictionary already permits the corresponding construction:
increase choices 2 and 34 from the least feasible vector, closing
after each. Indices are zero based. The full source lists, final
choices, exact integer quotients, carry bounds and all literal edges
are retained in the theorem's
[[theory/g0_cycles/L2537_monotone_height_edit_closure/evidence/_index|evidence]].

This is a source-height edit operation with a tested enlarged
dictionary. It neither proves that the finite conductor filter is
always nonempty on ordinary sources nor covers arbitrary source
words. The reset-displacement count in L2536 and this forced-edit
construction are live alternatives with those exact open inputs.
