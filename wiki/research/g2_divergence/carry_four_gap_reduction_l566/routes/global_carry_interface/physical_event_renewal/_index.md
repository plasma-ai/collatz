---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal
desc: |
  Same-orbit renewal into covered physical windows remains open.
  Growing-period local extraction fails by a height comparison;
  first-exit surgery loses its lift, and coordinate reanchoring
  moves the exponential cost into the three-shift. A qualitative floor
  covers bounded repetition with any rotation; actual supply and
  unbounded repetition still need nonlocal or different arithmetic input.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-21T02:20:58Z
updated: 2026-10-21T02:20:58Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/evidence/_index|evidence/]]: Exact actual-orbit controls for first disagreement, phase and copy
changes, first-exit surgery, signed physical-address reanchoring,
quotient height costs, and the full exit-carry bridge identity.

***

## Target and exact interface

The target is the whole global CARRY exclusion in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|combined
sketch]]: no fixed positive integer orbit satisfies `Div`, `H2_V`
for a fixed finite `V`, and global `NT`. The bounded-depth SAT
recurrence is separate. On DEEP, neither an inventory of mechanical
events nor a common lift bound has been established.

Suppose provisionally that such an inventory is supplied. At each event
let `w=w(A,K)` be the canonical mechanical word, with carry `c`,
signed conductor `delta=2^A-3^K`, and `D=|delta|`. At its actual
positive start `x`, let

\[
 y=\frac{\delta x-c}{2^{rA}},\qquad 1\le|y|\le C(n,V)<D.  \tag{1}
\]

The parents `u=(A_u,K_u)`, `v=(A_v,K_v)` obey
`A_u K_v-A_v K_u=-1` and straddle `log_2 3`, with slopes in
`[1,2]`; their mediant is `(A,K)`. A family used below must have
`K` tending to infinity. These are hypotheses on actual events,
not conclusions from unbounded odd depth.

The author-recorded
[[research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/_index|single-mediant
transport]] has the closed Wronskian
`W(u,v)=2^(A_v-1)3^(K_u-1)`. This follows from its two descent
steps and the weight-one base: removing `v` from `u` removes the
factor `3^(K_v)`, and removing `u` from `v` removes `2^(A_u)`.
Consequently, for `s=sign(y)` and `p=delta_u`,

\[
 |y|=[s3^{K_u-1}p^{-1}2^{-j}]_D,
 \qquad j=(r-1)A+1.                                    \tag{2}
\]

For the right parent the anchor is
`[-s3^(K-1)delta_v^(-1)]_D` and the address is `j+A_u`.
The window moves by the same `A_u`; there is no independent choice
of sign, shift or representative. All addresses are unreduced integers.

[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884,
tier 0]], supplies a floor tending to infinity on the signed inverse
window `J=[0,A+2]` for these brackets, with `|delta_u|>1` and
`D>1`. It is uniform in both signs and the shifts `K_u-1+kappa`,
`0<=kappa<=floor(K_v/2)`. At `kappa=0` it contradicts (1) for
a cofinal square family, since `j=A+1` is strictly interior. The
corresponding right-parent window is `A_u+J`. The floor and its
source-dependent standing are held inputs; the common cofinal event
supply remains open. Its extension by renewal must construct actual
new events, with eligible
parents, their own correct signs and shifts, and one bound `C'(n,V)`
independent of the old event, on the same cofinal orbit family.

[[theory/g2_divergence/L883_bounded_lift_mechanical_powers/_index|L883,
tier 0]], using L328 at tier 1, removes growing canonical one-copy
events and nonprimitive regroupings.
[[theory/g2_divergence/L887_farey_source_linear_window_escape/_index|L887,
tier 0]], gives a qualitative floor on every fixed linear box of
physical addresses and three-shifts. For an arbitrary rotation by
a prefix of length `a` and weight `k_a`, its address is
`j=(r-1)A+1+a` and its three-shift is `k_a`. All rotations and
all `r<=R`, for each fixed `R`, therefore have a growing minimum
on their literal three-point windows. This uses a different published
gcd theorem and an author proof handling all exceptional translates.
It does not give L884's effective floor.

Consequently the remaining repetition case, conditional on supplying
the family (1), is `r` tending to infinity. An orbit without a growing
eligible family or without one lift ceiling is still uncovered.
Short-window membership of a new coset representative alone would
not construct a new event or preserve its integer lift.

## A proof map for the realization link

| Route | Held step | Deciding obligation and outcome |
|---|---|---|
| Supply covered squares directly | L884's tier-0 short-window floor consumes bounded-lift canonical squares through (2), on its exact bracket family. | Actual cofinal supply with one lift bound remains open; neither the depth split nor L883 supplies it. |
| Supply bounded-repetition events in any rotation | L887's tier-0 qualitative floor consumes every fixed linear address/shift box. | A common cofinal growing family with one lift ceiling and one repetition ceiling remains unproved. If only the lift ceiling is supplied, repetition must tend to infinity. |
| Supply adjacent-parent contexts at any repetition count | L885's tier-0 2-adic and 3-adic criteria force a growing lift for following and preceding parents. | Common cofinal occurrence with a uniform lift bound remains open; maximality supplies neither context. |
| Change phase or copy count inside the old period | Exact phase and valuation identities below. | These cannot move a growing long-power address into the short window with a fixed new lift bound. |
| Extract a different, possibly growing period near the old event | L886, tier 0, compares actual heights with all possible replacement heights. | This local renewal is excluded even with a two-sided halo of length `A/8` on each side, eventually. |
| Include the first actual exit in a new word | The exact carry and endpoint determine its lift. | The explicit exit-block operation below loses mechanical coding, repetition and lift control; no universal repair follows. |
| Reanchor the same representative using `2^A=3^K mod D` | The congruence is exact. | It requires a negative three-shift growing with `r`; the short-window height certificate degenerates there. L887 covers fixed `r`, but not unbounded `r`. |
| Extend the source quotient to the literal long address | The quotient remains an exact integer. | Its stated coarse floor becomes one for all sufficiently large cells at `r>=3`. L887 supplies a different bounded-repetition estimate; growing `r` remains open. |
| Wait for a genuinely later covered event | The exact bridge identity below is available; L881 consumes simultaneous bounded bridge data. | Actual later occurrence and a uniform new lift or bridge bound remain unproved. No such word has been derived from H2. |
| Transport to the fixed seed or use consecutive future minima | The actual prefix identity and bounded-ratio return blocks are exact. | Prefix carry complexity and additive record gaps remain uncontrolled; neither operation supplies the eligible words or fixed lift/repetition bounds. |

These routes are possible components of a proof, not an exhaustive
classification of all approaches to CARRY. The unbounded-depth inventory
and its mechanical-avoiding complement remain open in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/_index|inventory
record]]. SAT retains its distinct recurrence debt. The partial
results here prove no branch exclusion.

For the adjacent-parent route, the same lift has a following left parent
exactly when `v_2(y)>=A_u`, or a following right parent exactly when
`v_2(y)=A_v-1`. An actual preceding left parent forces
`v_3(y)=K_u-1`; an actual preceding right parent forces
`v_3(y)>=K_v`. The full predecessor congruences and positivity tests
are in [[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885]].
These give the uniform pointwise lower bound
`min(2^(A_u),2^(A_v-1),3^(K_u-1),3^(K_v))`, tending to infinity
on the bracket family, independently of `r`. Existence of a positive
predecessor is an arithmetic predicate and does not select the actual
past of the fixed orbit. This route needs its own context supplier;
it does not extend the short-window estimate to all addresses.

## Same-period changes spend the lift bound

Let a prefix of `w` have length `ell`, weight `k` and carry
`c_p`, and rotate `w` past that prefix to `w'`, with carry `c'`.
The rational periodic point transports exactly:

\[
 2^\ell c'=3^k c+\delta c_p.
\]

At the actual shifted start `x'=T^ell(x)`, if `m` copies of
`w'` occur, their lift is

\[
 y'=3^k2^{(r-m)A-\ell}y.                               \tag{3}
\]

If both nonzero integer lifts have absolute value at most `C_*`, put
`L_2=floor(log_2 C_*)`, `L_3=floor(log_3 C_*)`. Comparing
their 2- and 3-adic valuations gives

\[
 |(r-m)A-\ell|\le L_2,\qquad k\le L_3.                 \tag{4}
\]

For `0<=ell<A` and `1<=A/K<=2`, mechanical balance gives
`ell<=2(L_3+1)`. For sufficiently large `A`, (4) forces `m=r`.
The inverse address becomes `j'=(m-1)A+1+ell`, so
`j'-j=(m-r)A+ell` changes it by at most `L_2`, while its
three-shift changes by `k`. The long address has distance at least
`A-1` from `[0,A+2]`. It cannot enter that window by this operation.
This also applies to a proposed replacement bound depending on the
fixed orbit, by taking `C_*=max(C,C')`.

Truncation at the same start to two copies gives
`y_2=2^((r-2)A)y`; cropping to the last two gives
`y_last=3^((r-2)K)y`. Neither preserves the bound. These identities
do not rule out different words; the next argument addresses that gap.

## Growing-period extraction fails too

The Farey hypotheses imply
`|A-K log_2 3|<1/K_u+1/K_v<=2`, hence the band used in
[[theory/g2_divergence/L886_mechanical_power_renewal_height/_index|L886]]:
`2^(A-2)<=3^K<=2^(A+2)`. That claim proves, at author tier 0,
that every value throughout the actual `w^r` and `H` steps on
either side exceeds

\[
 2^{(r-1)A-2r-H-3}.                                    \tag{5}
\]

By contrast, a square with **any** binary period of length `B`
and lift of absolute value at most `C'` starts below
`1440(C'+1)B^14 2^B`. A cyclic mechanical one-copy event starts
below `2160(C'+1)B^15`. Both statements include zero lifts.
Containment in the observed interval bounds the replacement lengths;
the resulting exponential comparison is uniform over all `r>=3`.

For fixed `C'`, eventually no such replacement is contained even
when `H<=A/8`. The new word may have a different conductor and an
arbitrarily growing period. Thus a whole-block extraction, a parent
subword, a changed phase, or a new block formed within this halo cannot
produce the requested small-lift one- or two-copy event.

**Post-mortem.** This attempt supplied actual realization by extracting
an already observed word. That advantage leaves too few steps to dilute
the large start into a bounded square lift. The failure is a proved
height comparison, not a finite search or an assertion that all later
renewal is impossible. A replacement must use sufficiently more of the
actual future or a consumer that accepts the original long event.

This consequence has the fixed-orbit quantifiers: if growing old events
were supplied on one fixed orbit, every fixed `C'(n,V)` would
eventually satisfy the exclusion. No family of varying seeds is being
substituted for that conditional statement. The conclusion still does
not construct or exclude the old events themselves.

## First-exit surgery does not preserve the bounded quantity

Two 2-adic starts with equal parity lose exactly one bit of agreement
per shared shortcut step. The rational periodic point `c/delta`
has parity `w` forever, and (1) gives its difference from `x`.
Thus the first disagreement with `w` repeated occurs at the exact
offset `rA+v_2(y)`. A bounded lift provides only a bounded number
of extra matching letters. It does not identify a new mechanical word
beyond that disagreement.

The tested changed-conductor operation appends the first actual exit
letter to all the old copies and treats the result as a new period.
It has a real word, so its one-copy lift is exactly the difference
between its actual endpoints. It need not have the mechanical shape,
need not repeat, and need not have small lift.

For an explicit family, let `w=11010`, `r=1 mod 4`, `r>=1`, and

\[
 x_r=(23+32^r)/5,\qquad y=1,\qquad
 X_r=T^{5r}(x_r)=(23+27^r)/5.
\]

These are positive integers, and `X_r` is even. The first-exit word
is therefore `v_r=w^r0`, of length `5r+1` and weight `3r`.
Its actual one-copy lift is

\[
 x_r-T^{5r+1}(x_r)
 =\frac{23+2\cdot32^r-27^r}{10}\longrightarrow\infty.    \tag{6}
\]

The word ends in `00`, whereas every cyclic mechanical word with
`1<=A'/K'<=2` has no adjacent zeros. Since
`(5r+1)/(3r)<=2`, none of these exit words is cyclic mechanical.
At `r=5`, `x=6710891`, the lift is `5275998`, and the exit
word does not repeat as an actual second copy. The evidence checks
the coding, lift and repetition failures separately.

**Post-mortem.** Including an observed exit does construct a new word,
but the normalization is now an ordinary return. The exponential
endpoint difference in (6) remains. These finite positive controls
reject this universal local recipe, not a theorem restricted to one
fixed Div/H2/NT orbit. A later adaptive exit would need an additional
bound on its actual endpoint and a proof of its mechanical coding and
repetition. Neither is supplied by naming the first later pd time.

## Reanchoring preserves a residue, not the consumer's shift range

Using the exact conductor relation to shorten the exponent in (2) gives

\[
 3^{K_u-1}2^{-((r-1)A+1)}
 \equiv3^{\beta'}2^{-(A+1)}\pmod D,
 \quad \beta'=K_u-1-(r-2)K.                            \tag{7}
\]

For every `r>=3`, `beta'<0`. Thus this operation does not put
the old event into the proposed floor family at shifts
`K_u-1+kappa`, `0<=kappa<=floor(K_v/2)`. It changes the
three-shift by an unbounded amount. The physical address of the old
event remains the one in (2); (7) is an alternative arithmetic
description, not an actual orbit shift.

The following calculation tests an extension of
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884's
source quotient]] beyond its growing short-window family. For a window
`[a,b]`, a shift `beta<K`, and
`z_j=[s3^beta p^(-1)2^(-j)]_D`, define

\[
 \begin{split}
 h&=\max(0,b-A),\quad \ell=K-\beta,\\
 M&=2^h p3^\ell,\quad
 N=2^h|p|3^\ell+2^{A+h-a},\\
 T_0&\ge12,\quad R=\left\lfloor\frac{\ell-1}{72T_0^2}\right\rfloor.
 \end{split}                                           \tag{8}
\]

The quotient `(M z_j-s2^(A+h-j))/delta` is an integer;
negative `beta` is permitted in this algebra because 3 is a unit
modulo `D` and `ell` is a positive integer. The candidate floor
expression considered here is `ceil(2^R D/N)`, with the trivial
value one if `R<2`. No assertion that this expression is a floor
is needed for the cost calculation below. Its relevance is the
source-height specialization in L884 of
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|the published
two-logarithm estimate]]. L884 proves the floor for `0<=beta<K`
with its specified `T_0`; its growth conclusion has the more restrictive
shift and window family above. Neither the published source proof nor
an extension of its floor theorem to negative shifts is reconstructed
by this page.

At the reanchored short window `[0,A+2]`, put `q=r-2>=1`.
Then `h=2`, `ell'=(q+1)K-K_u+1`, and the first term of `N`
is multiplied by `3^(qK)` relative to the original shift. The
[[theory/g1_tower/L328_rhin87_effective_measure/_index|two-sided conductor
gap from L328]], used as in L886, gives
`|p|>3^(K_u)/(1440 A_u^14)`, while `D<=4*3^K`. Hence

\[
 \frac{N'}D>
 \frac{3^{qK+1}}{1440A_u^{14}},\qquad
 R\le\frac{(q+1)K}{10368}\le\frac{qK}{5184}.             \tag{9}
\]

Since `A_u<=2K`, (9) implies `2^R D/N'<1` for all
sufficiently large `K`, uniformly over `q>=1`. The proposed
floor expression is then exactly one. This is a loss in this
certificate, not a counterexample to an arbitrary stronger estimate.

Keeping the literal long address instead has the same problem. A
window `[0,j]` with `j=(r-1)A+1` has
`h=(r-2)A+1`, `ell=K_v+1<=K`, and

\[
 \frac ND>\frac{3\cdot2^h}{5760A_u^{14}},\qquad
 R\le K/10368.                                         \tag{10}
\]

As `A>=K` and `r>=3`, the same expression again becomes one,
uniformly as `K` grows. Shrinking the window to the single literal
address does not remove its first positive term `2^h|p|3^ell`.

**Post-mortem.** Exponent shortening trades a large power of two for
a large negative three-shift. The quotient's positive height term pays
for either choice. Improving a constant or evaluating more addresses
does not repair this particular exponential loss. A literal long-ray
consumer needs a different estimate or new fixed-orbit information
that changes the coefficient height. Full-coset membership is not
that information.

## Nonlocal renewal remains a dynamical obligation

Let `X=T^(rA)(x)`. Take an actual following word `a` of length
`h`, weight `J` and carry `c_a`, followed by a new actual word
`v^m`, with period coordinates `(B,N,c_v,delta_v)` and lift `z`.
Literal affine composition gives

\[
 \begin{split}
 \delta2^{h+mB}z
 &=\delta_v3^{rK+J}y+W,\\
 W&=\delta_v3^Jc+\delta\delta_vc_a-\delta2^h c_v.
 \end{split}                                           \tag{11}
\]

All exit carries are retained. This is the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/temporal_bridge/_index|temporal
bridge identity]], not a bound on `W`. Choosing the first later
bounded-depth pd point makes its time an actual orbit operation, but
does not make the following word mechanical or make the right side of
(11) small. H2 restricts the depths and future depth scores there;
these inequalities provide no estimate here for `c_a` or the
required mixed-sign cancellation.

The attempted renewal through this first pd return consequently stops
at two explicit steps: obtaining the next eligible mechanical word
with its multiplicity, and proving the uniform lift estimate in (11).
Neither follows from the identity or the local exit depth. The
[[theory/g2_divergence/L881_bounded_lift_bridge_cells/_index|tier-0 bounded-bridge
consumer]] would help only with simultaneous small lifts and bounded
`W`; the guaranteed inventory in
[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|L882]]
has fixed one-letter parents and growing bridge defects. It does not
provide those bounds for this attempted renewal.

**Post-mortem.** Moving to a genuinely later checkpoint avoids the
local height obstruction but abandons the known word. The proof has
reached an unproved actual-word and cancellation theorem, not a newly
constructed event. No credible derivation of that theorem is supplied
here. Reopening this route requires an operation that controls one of
those quantities beyond the identities, not a new name for the desired
recurrence.

## Current conclusion and evidence

The short-window floor, linear-box floor and adjacent-parent criteria
are held at author tier 0, with actual cofinal supply and a uniform
lift bound still open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/_index|linear-box
proof map]] separates the bounded-repetition consumer from its
unbounded-repetition residual and the actual event inventory.
The local growing-period repair is excluded at author tier 0. The
first-exit recipe and the stated quotient-based reanchoring repairs
also fail at their precise scopes. The live alternatives are direct
cofinal supply of covered or adjacent-parent events, genuinely nonlocal
renewal with its same-orbit lift bound, or a different consumer for the
literal unbounded-repetition addresses. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/linear_window_gcd/orbit_supply|fixed-seed
and future-minimum attempts]] have not supplied such a mechanism.
No one of these remaining steps is established, and the mechanical-avoiding
DEEP complement is still uncovered. SAT's independent recurrence
obligation and the full-L528 CT qualification through L683 and L325(e)
are unchanged.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/physical_event_renewal/evidence/_index|finite
evidence]] checks the phase/address identities, first-exit family,
shift trade and the bridge with actual positive words. L886 has its
own proof and finite height controls. Everything here is author work
by Plasma AI; no independent examination or literature-wide novelty
is claimed.
