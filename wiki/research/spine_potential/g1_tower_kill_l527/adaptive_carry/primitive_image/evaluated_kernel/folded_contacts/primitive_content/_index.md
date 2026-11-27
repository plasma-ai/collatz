---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content
desc: "Exact content and nonconvex two-free source images; useful cofinal H1 height remains open."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T16:27:49Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/_index|bounded_defect_lift/]]: A uniform coefficient lift on bounded-defect mixed-gap words leaves source nonvanishing and arbitrary-H1 selection open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/_index|evidence/]]: Portable exact checks of primitive content, unequal blocks, full-source heights and controls.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/full_odd_selection|full_odd_selection]]: Nonconvex complete contacts and full odd content repair finite selection; actual-source cofinal height remains open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/hankel_replacement|hankel_replacement]]: A polynomial replacement passes the slope-six product threshold; bounded-defect cancellation and arbitrary-H1 selection remain open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/height_repairs|height_repairs]]: Exact scopes of the integer-pin argument, certified minima and failed quantitative repairs.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/mixed_gap_selection|mixed_gap_selection]]: Complete circuit quotients, a mixed-gap calibration, and the remaining word-adapted cofinal height estimate.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/selection|selection]]: Exact pattern occurrence fails for positional H1; modular recurrence has a content denominator.

***

The rank-two content question has an exact answer:
[[theory/g1_tower/L3960_directional_primitive_content/_index|the largest primitive image content is the determinant divided by the mixed-minor gcd]].
This is compatible with both large positive finite gains and failures of
naive modular divisors. It does not bound the height of an attaining direction.
All results here are author-recorded; L527 remains open.

## Whole-target sketch

1. Assume a divergent positive integer shortcut orbit satisfies H1.
   Keep the same original integer $M$, every prefix, and all shallow tolls.
   [[theory/g1_tower/L3211_complete_good_window_groups/_index|Complete H1 groups are available at their stated scope]];
   occurrence alone gives no coefficient bound.
2. Form the complete contact kernel and pull its evaluated image back
   to the original bank. [[theory/g1_tower/L3961_unequal_block_source_image/_index|Unequal scalar blocks have exact convex source precision]].
   For two free coefficients,
   [[theory/g1_tower/L3965_nonconvex_full_content_image/_index|separated endpoint increments give the exact image through arbitrary shallow bursts and even gaps]].
   H1 supplies such endpoint choices cofinally; the higher-degree formula
   still retains its convexity hypothesis.
3. [[theory/g1_tower/L3960_directional_primitive_content/_index|Compute the mixed-minor quotient for every primitive direction]].
   The full original prefix is invertible away from six; its other content,
   source precision and coefficient cost are still charged.
   [Full odd selection](full_odd_selection.md) also optimizes the powers
   of three in the image denominator and preserves the entire lift price.
4. **[GAP 1]** Obtain cofinally useful height at the actual source:
   two independent primitive pairs with paid cost $o(2^H)$, or the
   [[theory/g1_tower/L3229_paid_image_contraction/_index|conditional cofinal whole-norm contraction criterion]].
   The finite pairs below pass in many cases. The raw content-maximizing
   direction can be extremely expensive. The [height repairs](height_repairs.md)
   identify what their failed estimates omit.
5. **[GAP 2]** Select blocks and directions with the useful height bound
   for every hypothetical H1 orbit, including shallow bursts. Rank and
   source precision alone are available in the two-free construction.
   [Modular recurrence](selection.md)
   repairs one occurrence problem, but supplies neither a span bound nor
   a free primitive dividend. The joint selection of interval sums,
   surviving content and span remains unproved.
6. The closing implication holds: at least one of two independent pairs
   has $AM+B\ne0$, and at the same fixed positive integer
   $2^{\nu_2(AM+B)}\le|AM+B|\le M(|A|+|B|)\le M h(A,B)$.
   It contradicts a cofinal paid gain only after the gaps are closed.

No strictly weaker keystone status is established. A formal H1 word or
separately chosen finite realizers are not an integer orbit.

## Contact, content and original charge

For $g=1$ put $S_k=\sum_{j=1}^k d_j$, $a_k=2^k(2/3)^{S_k}$.
Choose $s_1<\cdots<s_m$, $p=s_1-1\ge m$, and retain all $m-1$
interval contacts $C_{r,i}=\sum_{k=s_r}^{s_{r+1}-1}a_{k-i}$.
Evaluate by $U_i=1$, $V_i=-\sum_{k=0}^{p-i}a_k$.
For $K=\ker C$ the complete mixed-minor formula is

$$
s_1=\Gamma/\delta,\qquad s_2=D_0/\Gamma,
$$

where $\delta$ is the maximal contact-minor gcd, $\Gamma$ the gcd
of minors adjoining either one evaluation row, and $D_0=\det[C;U;V]$,
all taken away from six. Here $s_1,s_2$ denote Smith factors rather
than boundary positions. The maximum directional content is $s_2$.

The boundary identity is
$\det[C;U;V]=\pm\det(a_{s_r-i})_{r,i=1}^m$.
If $E_i=S_{s-i}-S_s+i d_s$ is independent of the boundary, put
$q=2/3$, $u_s=2^s q^{S_s}$, $v_i=q^{E_i}$ and $z_s=q^{-d_s}/2$.
Then $a_{s-i}=u_sv_i z_s^i$. Vandermonde factorization yields

$$
D_0=\prod_{s<t}(3^{d_t-d_s}-2^{d_t-d_s})
$$

up to units of $\mathbb Z[1/6]$. Equality of exact local patterns is
stronger than modular recurrence. It fails on a formal H1 example below.

For a complete prefix $x_a=(a_0M+b_0)/2^t$ the original pair is
$(-3^Da_0U,-3^D(b_0+2^t)U+2^{t+D}V)$. In the tests here $D=4$
and the prefix is empty. If a primitive coefficient vector is $b$,
clear $(-81U,-81U+16V)$ by $L$ and divide its full gcd $g$. Its
complete paid cost is

$$
\frac Lg\sum_i |b_i|\left(162+16\sum_{k=0}^{p-i}a_k\right).
$$

This dominates the original primitive pair's $\ell_1$ height. It is
not just the height of its local image. Actual valuations are recomputed
after the entire gcd division.

## Finite two-direction tests

The first tape has $d_0=4$ and increments in $\{1,2\}$; its exact
prefixes are retained as inputs. Boundaries have matching full signatures
$(S_s,\ldots,S_{s-m})\bmod N$. A unimodular HNF gives the saturated
coefficient kernel, an independent Smith reduction gives maximum content,
and weighted lattice reduction supplies ten tested primitive directions
per case. The gains below are exact integer lower bounds for the best
tested direction and an independent tested direction, **not global minima**.
Here $H$ is the dyadic image cutoff; each gain uses that direction's
measured actual valuation, which can exceed $H$.

| $m$ | $N$ | $H$ | $\log_2 s_2$ | Two paid gains at least |
|---:|---:|---:|---:|---:|
| 2 | 2 | 159 | 6.022 | -21, -33 |
| 2 | 3 | 154 | 14.227 | 12, 10 |
| 2 | 4 | 159 | 6.022 | -21, -33 |
| 2 | 6 | 819 | 9.377 | -226, -285 |
| 4 | 2 | 1786 | 276.949 | 389, 384 |
| 4 | 3 | 1021 | 27.852 | -197, -223 |
| 4 | 4 | 11923 | 811.876 | 2470, 2469 |
| 4 | 6 | 70555 | 2082.774 | 14665, 14660 |
| 6 | 2 | 11859 | 1880.187 | 2422, 2420 |
| 6 | 3 | 62753 | 2311.942 | 2764, 2760 |
| 6 | 4 | 181974 | 6479.554 | 30188, 30186 |

The old one-free $(m,N)=(2,6)$ system at boundaries $(26,30,34)$
has content five and paid gain about $-371.079$ at precision 1078.
Dropping its final contact gives boundaries $(26,30)$, maximum content
665 and image precision 819. The best tested maximum-content direction
still has paid gain about $-284.756$. Recovering content here costs a
contact; it is not a free improvement at the old precision.
In the final table row the raw Smith direction attaining maximum content
has paid gain about $-290974.624$. Content alone does not price a direction.

On the quadratic-depth formal word $d_n=4+n(n+1)/2$, exact patterns
do not repeat, yet the modular construction gives:

| $m$ | $N$ | Boundaries | $H$ | Two paid gains at least |
|---:|---:|---|---:|---:|
| 2 | 2 | 3, 7 | 72 | 15, 13 |
| 2 | 3 | 3, 12 | 282 | 62, 59 |
| 2 | 4 | 3, 11 | 222 | 51, 46 |
| 2 | 6 | 3, 39 | 9336 | 1964, 1961 |
| 4 | 2 | 5, 9, 13, 17 | 632 | 139, 135 |
| 4 | 3 | 5, 14, 23, 32 | 4517 | 956, 955 |

The seventeen systems give 170 reconstructed directions. All original
rational roots are negative; local-bank roots are also retained. Every
reported value lies strictly before the artificial tail extension used
to request source bits. Each family is one coherent formal word, without
an asserted positive integer realizer. The tests give no cofinal rate.

## Controls and the next link

The actual seed-seven form remains
$\Delta(s)=9(s-7)/4096=9(m_0-1)/512$, $m_0=(s+1)/8$.
Its zero is preserved. For signed maps use
$2^d m=(a-2)x+\eta$ and
$2^{g+d'}m'=a^d m+\eta(2^g-1)$.
The cycles $(a,\eta,d,g,M)=(3,1,1,1,1),(3,-1,2,1,5),(5,1,2,3,1)$
have geometric moments and rank-one boundary matrices. Nonsingularity,
strict convexity and H1 fail. The five-map coordinate $3M+1$ and its
toll seven cannot be omitted. The area barrier is an abstract norm fact
and makes no dynamical exclusion for any of these maps.

The next concrete problem is a joint estimate of complete interval sums,
their mixed-minor gcd, surviving modular content and span price. Its
first test at modulus $665$ separates the surviving factor five from
the lost factors seven and nineteen. It could repair selection only if
the surviving content also pays the actual-source height. The separate
whole-norm contraction route remains live at that same quantitative gap.
The [evidence entry point](evidence/_index.md) reconstructs all finite
calculations without disposable state; none substitutes for this link.

## Complete quotients and mixed gaps

[[theory/g1_tower/L3966_periodic_source_quotient/_index|The complete circuit quotient]]
prices every coefficient fiber and permits periodic endpoint compression
that preserves both the real norm and the two-local source image.
[[theory/g1_tower/L3967_mixed_gap_certificates/_index|A two-component mixed-gap calibration]]
then gives fully charged nonzero certificates for blocks
$1^{d_0+5i}0(11010)^{n_0+i}$, with positive quadratic gain.
The [word-adapted selection problem](mixed_gap_selection.md) retains the
explicit bounded-defect counterexample, its positive finite complete-kernel
repair, and the still-open cofinal estimate. These results do not supply
the arbitrary-H1 selection or shallow-gap composition in the whole sketch.

## Explicit single-component calibration

[[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|Rectangular q-binomial forms give an explicit paid supplier]]
when the depths are eventually $d_k=d_0+hk$, $h\ge1$, and the
gaps are constant. Taking numerator degree $2n$ and denominator degree
$n$ gives exact source precision with leading coefficient $4h n^2$,
while the complete original coefficient price is at most
$\tfrac52 h\log_2(3)n^2+O(n)$ bits. The positive margin follows
from $3^5<2^8$ without an unproved content divisor. The roots are
negative for sufficiently large $n$, and fixed complete prefixes are paid.
This excludes the stated eventual tails, with no external irrationality
premise. It supplies neither the non-affine contact cancellation nor the
shallow-burst selection required by the whole-target sketch.
