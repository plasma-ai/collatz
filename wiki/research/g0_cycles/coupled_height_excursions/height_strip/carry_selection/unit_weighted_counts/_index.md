---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts
desc: "Exact interior target weights and complementary integer path counts, with the unit nonzero or reversal-exclusion step still open."
tags: []
sources: []
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T20:20:44Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|canonical_phase/]]: Virtual separation and zero full carries sharpen the positive source gap; explicit half-residue and word-root repairs retain exact limits.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/_index|closed_counts/]]: Closed-source splices, trace and seam weights retain exact limits; joint contents split the forcing without supplying a half target.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|defect_phase/]]: Joint integer defects and cyclic residue weights isolate a last unit candidate; two proposed exclusions are refuted.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/_index|evidence/]]: Exact complete cell checks, ordinary path witnesses, signed interior weights, recursive residues and least-period controls.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/failures|failures]]: Exact failures of parity, boundary complementation, crossing, ordinary order, centered rounding and quadratic-character repairs.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/_index|inverse_digits/]]: Exact inverse digits give a positive source weight, but local digit descent fails and the target-forcing identity remains open.

***

The target is a shorter positive ordinary half cycle supplied by a
globally least primitive literal-unit source in the nonconstant-height
even-even class. Source and target word domains remain distinct. The
source has primitive period $2t$, total exponent $2a$ and
$3^t<2^a<4^t$; a target is a positive word of length $t$, total $a$,
whose ordinary cycle is integral. No constant-height, omitted-parity
or whole-cycle-exclusion result is claimed here.

The source normalization, its full conductor and the existing consumer
are set out in
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/full_m_transfer|the full-conductor transfer formulation]].
The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/closed_counts/_index|closed-source count tests]]
retain exact CRT splice counts, a unit parity counterexample and the
literal-unit trace-weight cancellation. They leave the source-to-target
implication open and do not rule out arbitrary arithmetic weights.
The two explicit count formulas below are proved. Their required
nonzero or zero evaluation is open. All new closed results are
author-recorded; there is no independent strength ruling for the open
link relative to the restricted reconstruction target.

## End-to-end sketch and its exact gap

Put $D=2^a-3^t$, $M=2^a+3^t$. The normalized source variables are
$P_i=2^{\ell_i}x_i$, $Q_i=2^{r_i}x_{i+t}$,
$S_i=P_i+Q_i$, $U_i=P_i-Q_i$. They have periodic sum and
antiperiodic difference. With the height weights $c_i$, write
$F=\sum c_i(1+2^{H_i})$ and
$g=\sum c_i(2^{r_i}-2^{\ell_i})$. The actual same-word source has
$DS_0=F$, $MU_0=g$. Both divisibilities, positive ordinary values,
legal source letters and the exchanged seam belong to the premise.
Two independently chosen coordinate loops cannot supply it.

1. **Held source reduction.** A scoped ordinary source supplies this
   normalization with integral $S,U$. Its period is primitive and its
   height is nonconstant. This uses the actual connected cycle.
2. **Proved target weights.** For every legal periodic height path $q$,
   [[theory/g0_cycles/L2832_interior_signed_cut_identity/_index|L2832]]
   expresses $N(q)$ as signed source cut weights with the full endpoint
   term and clearing factor. The integer indicator is exactly $D\mid N(q)$.
3. **Open nonzero step.** Prove at least one such indicator is one,
   using the positive literal-unit source and its complete $M$ condition.
   The identity alone provides no positivity or uncancelled term. At
   fixed profile its target set is unchanged by forcings coprime to $D$.
4. **Held consumer.** A legal periodic $q$ with $D\mid N(q)$ gives a
   positive ordinary target by
   [[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123]].
   Its primitive period divides $t$, it avoids one because $a<2t$,
   and it cannot share a value with the primitive source by
   [[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111]].
   Thus it contradicts global leastness. No further reconstruction gap
   remains after the nonzero step. An arbitrary successful half word
   need not lie in this particular strip; that converse is unproved.

A second, live sketch replaces step 3 by the already open
[[theory/g0_cycles/L2126_ordinary_boundary_pair_orientation/_index|boundary orientation exclusion]].
It counts complementary finite ordinary half paths, a larger domain
than full source cycles. The count's unit lattice is the window of
[[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127]]
in different coordinates. This domain is inhabited at unit forcing
even when the full source cell is empty. The additional input is the prefix residue bound and the explicit
joint endpoint-defect recurrence of L2836. Its unit count is at most
one, with the final residue phase still unresolved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|defect-phase continuation]]
records the tested repairs; the orientation mechanism is inherited.

## Complementary integer paths

Orient a positive full word $w=ef$ so that its two half totals are
$a+h,a-h$ with $h\ge0$. Put $A=3^t$, $B=\rho(e)$,
$C=2^h\rho(f)$, $F=B+C$, $G=B-C$ and $S=dF/D$. Assuming $S$ is
integral, count pairs with exact words $e,f$ and

$$
x+2^hy=2^hX+Y=S.
$$

These pairs need not close into a cycle. The first start lies in the
specific ordinary itinerary residue

$$
r\equiv A^{-1}(2^{a+h}-dB)\pmod L,\qquad L=2^{a+h+1},\quad 0<r<L.
$$

[[theory/g0_cycles/L2830_complementary_path_lattice/_index|L2830 proves]]
that every pair is exactly

$$
x=r+Lk,\qquad y=(S-r)/2^h-2^{a+1}k,\qquad
0\le k\le\left\lfloor\frac{S-1-r}{L}\right\rfloor.
$$

Set $U_0=2x-S$ and $U_t=(A(2x-S)+dG)/2^a$. The strict reversal
interval has endpoints $S/2$ and $(AS-dG)/(2A)$, intersected with
$(0,S)$. If the resulting endpoints are $\mathrm{lo}<\mathrm{hi}$,
its exact arithmetic count is

$$
J_d(w)=\max\left(0,
\left\lceil\frac{\mathrm{hi}-r}{L}\right\rceil
-\left\lfloor\frac{\mathrm{lo}-r}{L}\right\rfloor-1\right).
$$

The count is zero for an empty interval. Unlike the old target indicator
modulo $D$, the least positive residue $r$ depends on the literal
forcing even when $\gcd(d,D)=1$.

The proposed
[[theory/g0_cycles/L2831_unit_complementary_reversal_exclusion/_index|unit exclusion L2831]]
says that the count is zero after filtering for primitive $ef$,
nonconstant height, and $2t$ distinct initial odd values greater than
one. It remains open. A full ordinary unit source supplies a filtered
pair with $X=y$, $Y=x$, so $U_t=-U_0\ne0$. Therefore a proof of the
exclusion would rule out the scoped source and imply the restricted
reconstruction statement by contradiction. This alternative uses no
global leastness and constructs no target. It is not claimed to be a
strictly weaker keystone.

The source itself would occur at

$$
U_*=-dG/M,\qquad x_*=S/2-dG/(2M).
$$

Substituting this point and restating full source integrality does not
evaluate $J_1$. The count is useful only if an additional arithmetic
argument excludes its ordinary residue from the reversal interval.

## Finite tests and a nonempty unit domain

The following complete cells retain all positive words; only cuts with
first-half total at least $a$ enter the pair count. No primitive or
distinctness filter is applied to the table.

| $t,a,d$ | Positive full words | Oriented ordinary-$S$ words | Ordinary pairs | Reversals |
| --- | ---: | ---: | ---: | ---: |
| $3,5,1$ | 126 | 22 | 2 | 0 |
| $3,5,59$ | 126 | 22 | 199 | 22 |
| $4,7,1$ | 1716 | 20 | 0 | 0 |
| $4,7,11$ | 1716 | 20 | 8 | 5 |
| $5,8,1$ | 5005 | 258 | 10 | 0 |
| $6,10,1$ | 75582 | 184 | 0 | 0 |
| $7,12,1$ | 1144066 | 433 | 0 | 0 |
| $8,13,1$ | 3268760 | 1330 | 0 | 0 |

These are selected complete cells, not all cells below a period bound.
The evidence compares the interval formula against direct integer
trajectories for every positive lift in these cells.

For an inhabited unit example, take

$$
e=(1,3,1,2,3),\quad f=(1,2,1,1,1),\quad
x=19,\ X=5,\ y=27,\ Y=107.
$$

Here $t=5$, $a=8$, $h=2$, $S=127$, and the ten initial odd values
are distinct. The exact lattice has $r=19$, $L=2048$ and one positive
pair. The interval $(127/2,5251/81)$ misses this residue; its actual
differences are $-89,-87$.

The pair count is strictly broader than a full-cycle count. At forcing
187 take $e=(1,1,3)$, $f=(1,3,1)$ and the paths

$$
941\to1505\to2351\to905,\qquad
929\to1487\to581\to965.
$$

Their normalized sum is 1870, their differences are $12,-60$, and
the six initial odd values are distinct. The endpoints are not
exchanged. There is one reversal among 29 positive pairs for these
words. This refutes a forcing-independent zero-count assertion, while
leaving the literal-unit assertion open.

## The forcing-one input and the remaining phase bound

The least residue can be built backwards. For a tail $v$ with residue
$r_v$ modulo $L_v$, choose the unique $j\in\{0,1,2\}$ for which
$2^b(r_v+L_vj)\equiv d\pmod3$, then reduce

$$
\mathrm{raw}=\frac{2^b(r_v+L_vj)-d}{3}
\pmod {2^bL_v}.
$$

At $d=1$, the unreduced residue already lies strictly between zero
and the modulus, by L2830. Larger positive forcings can require adding
a modulus. A first test of the tentative implication
“neither half needs an added modulus, therefore there is no reversal”
checks 5975 oriented ordinary-$S$ instances in cells $(3,5),(4,7),(5,8)$
at odd forcings 1 through 19, without a counterexample. That finite test does not establish the implication.
[[theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion/_index|L2837 refutes it]]
with a larger forcing-7 pair. The literal-unit exclusion remains open;
the no-addition lemma alone does not prove it.

To retain the boundary information, let $r_f$ be the least residue of
$f$, with ordinary endpoints $X_e,Y_f$ starting from $r,r_f$. Then

$$
\kappa=\frac{Y_f-2^hr_f-r+2^hX_e}{2D}\in\mathbb Z,
\qquad 2^hk+l=\kappa
$$

parametrizes the same positive pairs, with $k,l\ge0$. This integer
parameter measures sum matching for the two least-residue paths.
It is different from the closing defect $\delta=y-X$ in L2127:
the inhabited unit example has $\kappa=0$ but $\delta=22$.
The finite continuation ranks in L2127 hold only at nonzero $\delta$;
they do not exclude an actual source, where $\delta=0$.

Simply deleting the
first letter of each half loses sum closure: in the inhabited unit
example above the shortened pair has actual initial and final
normalized sums 193 and 127, while its formal periodic sum is $623/47$.
An induction assuming an integral periodic sum cannot be applied.

**Exact open input.**
[[theory/g0_cycles/L2836_joint_defect_terminal_count/_index|L2836]]
constructs a recurrence carrying both actual endpoint defects and the
fixed endpoint coordinates. Its exact zero-sum component is a terminal
integer residue inside a strict rational interval. A suffix insertion
retains one ternary subprogression, giving at most one final unit atom.
The open input is a phase bound excluding that atom after the original
filters, including the closed-source case $\delta=0$.

Two proposed simplifications are false: no additions in the selected
halves does not suffice uniformly in the forcing (L2837), and even
canonical literal-unit paths can reverse at negative endpoint-sum
defect (L2838). The all-cyclic-cut repair has the precise language
characterization L2839 and remains unrefuted as an exclusion with exact
sum closure. L2840's linear cyclic weight evaluates only the full return
lift; its $M$ divisibility remains a source test, not a nonzero target
count. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|complete continuation]]
states the proofs, exact witnesses and next phase question. The other
order and parity repairs are recorded in
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/failures|the failure analysis]].

## Controls and integrality

The ordinary starting residue modulo $2^{E+1}$, its nonnegative integer
lifts and the ordinary endpoints are essential. A rational or 2-adic
path cannot be counted by ignoring these constraints. The source
contributes only when its two half paths actually exchange endpoints;
ordinary sum closure is a different condition.

The residue and affine formulas transport algebraically to other odd
multipliers. Even the no-addition prefix lemma holds for forcing
$-1$ and for multiplier five with unit forcing. Direct controls are
the $3x-1$ cycles through 5 and 17, with primitive totals $(2,3)$ and
$(7,11)$, and the $5x+1$ cycles through 13 and 17, both with totals
$(3,7)$. All lie outside the primitive even-even source domain.
Repeating them gives imprimitive presentations, not new scoped sources.
These controls show that a future zero-count proof must also use the
specific positive multiplier-three slope, sum closure and full residue
constraints. The prefix lemma alone is insufficient.

The original $(10,16)$ and $(23,37)$ controls have ordinary difference
but nonordinary sum, of denominators 6487 and 43295774645 respectively.
They are distinct from the denominator-24917 ordinary-sum control of
[[theory/g0_cycles/L2134_cofactor_size_half_target_supplier/_index|L2134]].
None is an ordinary literal-unit source. Likewise
[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|L1077 supplies its specified padded-family target]],
whereas
[[theory/g0_cycles/L1078_common_one_padding_obstruction/_index|L1078 refutes a different padding rule]].
Neither yields arbitrary half-word coverage. These are scope controls,
not omitted premises silently supplied to the count.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/canonical_phase/_index|canonical-phase argument]] proves virtual sign separation and zero full carries for ordinary unit sources. It retains exact counterexamples to negative virtual separation and conductor-class filling, while leaving the positive exact-closure target count open.
