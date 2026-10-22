---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_fiber_count
title: "Modular fiber counts and the missing concentration estimate"
desc: |
  Exact weighted fiber counts characterize short modular witnesses.
  The proposed inverse-concentration import lacks its polynomial
  concentration hypothesis. A rational dual certificate can disprove
  a height bound, but no low-collision selection estimate is supplied.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Modular fiber counts and the missing concentration estimate

**Standing.** Author investigation by Plasma AI. The counting identities
and elementary dual test below locate a possible construction; its
required uniform estimate is unproved. No bound on the general modular
witness height, and no counterexample to that bound, is claimed.

Use the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/difference_quotient|difference-coordinate
page's]] M=M_r, integer kernel, h_p(r) and signed-agreement score E_r.
Write n=2r+1. The missing domain is the actual Lemma-J jump levels
with E_r<r/10; central-defect examples are not instances of that
complement.

## An exact count, and the estimate it does not supply

For H≥1 let f_c(s) count the x in {0,…,H}^n satisfying
Mx=s and Σx_k=c modulo 5. Put

```text
W_H(q)=product_k(H+1-|q_k|),
A_H=sum_(q in ker_Z M, ||q||<=H) W_H(q),
B_H=sum_(q in ker_Z M, ||q||<=H, sum q_k=0 mod5) W_H(q).
```

Counting pairs x,y with q=x−y gives

```text
A_H=sum_s (sum_c f_c(s))^2,
B_H=sum_s sum_c f_c(s)^2.
```

Thus A_H−B_H>0 is equivalent to h_5(r)≤H. A mixed pair
constructs the integral witness directly; no denominator clearing
is left to do.

The stronger estimate considered was B_H≤3A_H/5 at H=2^(3r),
uniformly at sufficiently large eligible levels. It would supply a
modular witness within Theorem SM's exponential budget. No proof
of this estimate is given.

An exact Fourier form makes the missing comparison explicit. For
column m_k of M put

```text
K_H(t)=|sum_(j=0)^H exp(2 pi i j t)|^2,
I_t=integral_[0,1]^r product_k K_H(m_k . theta+t/5) d theta.
```

Character orthogonality yields
`I_0=A_H` and `5B_H=I_0+I_1+I_2+I_3+I_4`.
All I_t are nonnegative. The proposed estimate is exactly
`I_1+I_2+I_3+I_4<=2I_0`. Full rank modulo 5 and avoidance
of long signed agreements have not been shown to imply it.
The integral identity alone leaves the selection problem unchanged.

## Why the proposed inverse-concentration import fails

Theorem 2.1 of Nguyen–Vu, *Optimal inverse Littlewood-Offord
theorems*, requires concentration at least n^(−C) for fixed C.
The statement and the adjoining generalizations on printed pages
6–7 of the [authors' manuscript](https://math.osu.edu/~nguyen.1261/cikk/optimalILO-final.pdf)
were inspected; their proofs are not used here.

Draw independent X_k,Y_k uniformly from {0,…,H}, and set
q_k=X_k−Y_k. Each q_k has largest atom 1/(H+1). Since M
has rational rank r, choose r independent columns. Conditional
on the other coordinates, Mq=s determines those r coordinates
uniquely. For every target s this proves

```text
Pr(Mq=s) <= (H+1)^(-r).
```

At H=2^(3r), the maximum concentration is at most 2^(−3r^2),
with n=2r+1. It does not meet the printed polynomial hypothesis.
Conditioning on Mq=0 destroys coordinate independence; it cannot
be used to invoke that theorem on the required conditional
sum-class distribution. This is a failure of this source
application, not an obstruction to every Fourier approach.

## An exact dual test for a proposed height bound

For p in {5,23}, suppose rational y and integral z exhibit

```text
epsilon=M^t y+(1/p)1-z,
H ||epsilon||_1 < 1/p.
```

For every integral q in ker M of sup norm at most H,

```text
epsilon . q = (sum q_k)/p-z.q in (1/p)Z,
|epsilon . q| <= H ||epsilon||_1 < 1/p.
```

It follows that epsilon.q=0 and p divides Σq_k. Thus the
displayed rational data certify h_p(r)>H. Approximate lattice
search may suggest such data; only exact rational checking proves
the certificate.

An eligible counterexample to a universal low-collision estimate
must also pass the actual jump condition and a complete E_r<r/10
check on the same prefix. A small example cannot refute an
unspecified eventual threshold. No such counterexample is asserted.

## Post-mortem and reopening condition

The attempt sought a positive proportion of modular witnesses
through factorized auxiliary coefficient counts. Its exact
counting step works, but the relative Fourier estimate remains
the original hard step. The attempted outside theorem misses
the concentration scale and the conditional independence interface.

Reopening needs a deterministic conditional estimate using the
overlapping-window structure or an explicit integral construction
on E_r<r/10. A carry-graph diameter assertion, Fourier positivity,
or a lower bound on approximate characters without such a
construction merely renames the height gap. The dual test is
a useful discriminator; it is not the missing selection theorem.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|primitive
order-basis construction]] gives a different exact rational spanning
interface and a qualifying counterexample to its proposed factor-16
local growth law. Its adjacent levels pass the low-collision, actual
jump, full-rank and nontrapping tests. That failure concerns the
prescribed generators, not the shortest integral modular witness:
it is not a dual certificate of the kind above and leaves the
uniform selection question open.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|restricted-minimum
and integral-quotient investigation]] supplies a different finite
certificate. At one actual full/untrapped low-collision jump window,
613 independent nonescaping directions have height one, while every
escaping integer vector has height greater than 2^704 and an explicit
one has height below 2^708. Polynomial division and a primitive
rank-one quotient certify the lower bound for all witnesses. This is
not a failure of the required exponential budget or an infinite
counterexample. The source avoidance theorem and exact integral lift
still leave the projected determinant/minimum estimate open.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/carry_factor_lifting/_index|carry-factor
and integral-lifting tests]] preserve that distinction at the same window:
the least row singular values of M and its sum-row augmentation exceed
1/200 and 2^(-15), respectively, despite the all-witness lower bound
above. A controlled real inverse therefore still needs an integral lift.
The same account proves exact carry-factor descent within the SM height
budget and exhibits the cancellation that defeats unrestricted
dense-relation nonvanishing. Neither supplies an asymptotic selector.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/_index|cyclotomic
alternative]] instead proves a conditional positive-realizer exclusion:
a cyclotomic kernel polynomial of degree at most 2r, with multiplicity
at one at most r/4, has height at most 2^(2r) and enough real
separation. A qualifying seven-period window tests this alternative and
the degree limit of a six-binomial multiplier construction. A separate
module calculation shows that rational evaluation vanishing does not
force a common denominator factor, even inside the qualifying degree
window. Neither statement proves that failure of short modular selection
produces such a polynomial. The inverse implication and the uniform
integral-height link remain open.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/_index|nested
anti-periodic construction]] supplies a class inside the eventual
low-collision residual rather than an estimate for all its members.
L773 gives a computable source and an uncountable family with bounded
signed scores, together with height-one integral selectors of sum
four at unbounded actual full and untrapped jumps. Its graph counts
independent primitive seed signs before imposing any equality event;
it does not condition a dependent output distribution into independence.
The same construction has long four-term relation runs, so bounded
two-term scores do not obstruct the weighted L797 alternative.
The universal height and inverse-selection obligations remain open.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance/_index|bounded-pivot
congruence test]] controls reconstruction before searching for an integral
escaping vector. At the qualifying r=613 window it supplies a cyclic
chart, a nonzero prime character and ten free coordinates, but the exact
escaping free height is ceil(delta/8), with delta of 708 binary digits.
The all-witness bound gives a large gap above the index's tenth root
for every bounded pivot and ten-coordinate block with nonzero prime
character at that input. Neither the
cyclic chart nor additional free coordinates supply the missing uniform
estimate; the proposed exponential selector allowance is not refuted.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/integrated_selector_sketch/_index|integrated
selector sketch]] keeps the original-sign and weighted consumers
separate. L784 and L802 provide integral lifting and anchor completion;
L799 and L801 implement short full rational spans at finite actual
low-collision jumps. L803 proves that every escaping vector and every
full rational integer spanning family can exceed the rate-five budget
at one other qualified window. Its later first failure instead admits
L804's integral selector, with height and same-prime jump/escape proved
together. This makes source-level choice of favorable windows necessary;
the inverse occurrence implication remains open. The obstructing window
has a low-degree order pair and does not satisfy the balanced-degree
hypothesis of the evaluation-factor route below.

For genuinely varying 222/322 compositions, L774–L777 supply named-class
exclusions and uniform weighted order/height interfaces. L778 enlarges
the bounded rational span with a centered integral lift, but still
needs arithmetic escape inside that span at unbounded levels of one
fixed actual tail. Neither full-kernel escape nor saturation supplies
bounded-span membership. This separate weighted consumer does not
transfer an unweighted sign relation or assert the original jump
hypotheses. Universal residual selection and its extension remain open.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/_index|evaluation-factor
removal test]] supplies a more local arithmetic discriminator. A balanced
full/untrapped low-collision jump at r=891 has two primitive pairs below
height2^r whose determinant has one factor243X-128. Scalar cancellation
and primitive normalization produce a4847-bit denominator, exceeding
2^(5r), whereas a polynomial combination of the same inputs gives a
1321-bit integral selector with nonzero sum modulo5. This rejects that
pairwise scalar rule, not global short selection: other pairs in the
same box already have independent evaluations. Uniform polynomial
cancellation must still control the row change, evaluated denominator,
degree and height. A logarithmic bound for the remaining polynomial
index supplies none of those arithmetic estimates by itself.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/_index|degree-adapted
extension]] computes the least scale for TWO polynomial multipliers
and describes all their integral corrections. It removes a representation
restriction without supplying the required height. Its
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/whole_family_collision|whole-family
evaluation-fiber descent]] uses integral C division and the fixed-realizer
line. The resulting interval upper bound is proved compatible with the
cube lower bound throughout the forcing budget at late balanced orders.
That comparison rules out this particular count as a source of the
missing saving, while leaving sharper arithmetic image bounds and
actual short coset representatives open. It is not a Fourier estimate,
a finite-field qualification, or an obstruction to every selector.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_jet_removal/_index|simultaneous
jet test]] examines the entire multiplier lattice for a chosen pair,
including its saturation. At the qualifying r=891 input, both one-
and two-factor full-degree constructions force every nontrivial
primitive output above2^(5r). A lower-degree row change repairs
them, and the smaller filtered-degree control is inexpensive.
Thus the arbitrary-pair rule fails without deciding selection from
the minimum-index bounded family.

A separate [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_factor_failure/_index|primitive-factor
argument]] pays extraction in a supplied principal sum-zero space.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/_index|division-at-one
construction]] first completes any supplied full short S_0 at height
4r^3H^2 or forces its principal exact prefix, with a same-prime unit
constant at an actual low-score jump. L806 bounds that primitive
factor's weight by2^(r+1)sqrt(2r+1)H from one height-H multiple.
A first recurrence discrepancy not divisible by256 then excludes a
fixed rational value at unbounded such principal levels, without
L805's triangular tail budget. In a genuinely principal whole space,
[[theory/g2_divergence/L807_principal_sum_zero_supply/_index|L807]]
supplies the short multiple and all spanning shifts automatically:
one relation has height at most4(2r+1)^2, and the primitive generator
has weight at most2^(r+3)(2r+1)^(5/2). The finite-block argument of
[[theory/g2_divergence/L809_principal_block_certificate/_index|L809]]
retains the same rational-value bound whenever a block has valuation
below its omitted even-tail threshold. Its fully qualified r=186916
window has first discrepancy256 but a passing two-term block, so the
one-term guard is not an automatic all-level consequence. Principal
occurrence with noncancelling tails at unbounded levels remains open;
a uniform bound on the passing block length is unnecessary. The modular selector
alternative retains its own first-discrepancy unit and complete
W/T16 conditions.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/short_image_selection/_index|primitive
divided-image construction]] needs only two short sum-zero inputs
when their normalized image has a same-prime unit. But this is not
an exhaustive local alternative. At the modified qualifying r=8191
window of [[theory/g2_divergence/L808_short_sum_zero_image_separation/_index|L808]],
the entire sum-zero box below2^(5r) spans only r-1 directions and
has proportional divided images, although the whole space is
nonprincipal. Direct control of its two-parameter integral quotient
nevertheless supplies a full kernel basis below2^(3r), including
two escapes modulo23 at that same level. This separates a failed
whole short-space supplier from a successful integral selector;
source-uniform occurrence at unbounded levels remains open.

In the separate weighted kernel, the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/_index|bounded-relation
construction]] pays all but four rational quotient directions through
integer fibers and joint division. Its explicit derivative functional
must still be nonzero on one paid relation at unbounded aligned levels
of the same source. A sole escaping module direction can lie among
the unpaid directions. This count is not a modular mixing estimate
and supplies no source-uniform escape or original-sign jump.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/_index|short weighted frame]]
identifies the first useful jet as exactly the actual determinant
multiplicity e, even when e>1. Rational escape then exists in the
whole U_2 preimage, but an integral escaping representative inside
H_4 remains unpaid. A costly coprime-pivot control has a cheap
shifted-generator repair and does not refute that actual preimage
selection. The weighted integral-height problem and original-sign
qualifications remain distinct. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/_index|relative quotient refinement]]
places all short lower-degree corrections inside that actual preimage.
For its intrinsic integral quotient lattice, a class of gauge B has
an integral representative of norm at most B+dim(W)H_1/2. This
pays correction once the escaping class is supplied. Its dimension
bound below41r/128 does not construct that class, and complete
scalar saturation of a selected ray can still miss the budget.
A simultaneous repair on that same control prevents treating the
ray failure as an obstruction for the entire actual bounded span.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|actual-degree consumer]]
allows norm `K n^c 729^(2r-D)H_4` for a final integral pair of
actual degree D, with the same fixed source, center and anchor.
Combining this with the quotient lift gives the larger sufficient
class budget `729^e H_4-dim(W)H_1/2`, because the final lift has
both degrees at most2r-e. Its escaping class remains unconstructed.
A smaller degree of a real representative alone pays no further
credit after rounding. Joint root inputs of norm
`K n^c H_2^2 kappa^e`, with fixed `kappa<=217*729`, would also
suffice if they lie in actual U_2 and their integral quotient escapes.
The [combined sketch](integrated_selector_sketch/_index.md) gives
this implication and the source quantifiers.

Prime-three relative division spends degree credit already in that
consumer. A selected constant-relation family can fail its enlarged
budget while a polynomial shift repairs the same input. The general
repair still owes integral scalar coordinates with their full degree
and height paid; a literal normal-prefix control also defeats a
source-only prime-support shortcut. These tests supply neither an
actual-U_2 obstruction nor the missing uniform integral construction.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/lower_degree_selection/_index|lower-degree construction]]
reserves space for every admissible polynomial shift of the entire
short family. It supplies a rank-two module with a small determinant
defect, rational joint-root escape and an exact bilinear integral
supplier with its full cost stated. At a finite normal prefix, every
nonzero integral low-degree scalar map on the retained short inputs
exceeds a specified sufficient allowance, even after saturating the
whole map image. That prefix already has independent short evaluations:
the failure concerns a stronger global-map certificate, not the actual
forced-line selector or any eventual polynomial allowance. Paid
polynomial repairs on four one-event controls keep pair-dependent
selection and direct output bounds open. The required uniform
fixed-source estimate remains unproved.

For that smaller output lattice,
[[theory/g2_divergence/L965_simultaneous_output_quotient/_index|L965
proves the actual correction-space hypotheses]]: W=U_(t-e),
quotient dimension e, and an integral lift of an actual class gamma
with norm at most its quotient gauge plus dim(W)3^(t-e)H_mid/2.
The final lift has degree at most d-epsilon-e, so the sufficient
total allowance is K n^c 729^(epsilon+e)H_4. A rational
representative of degree D0-1 does not confer the larger degree
credit on an integral lift. The class's membership and small escaping
gauge must still be proved in the actual image Gamma.
[[theory/g2_divergence/L966_output_degree_separation/_index|L966
tests minimum-degree output compression after complete saturation]]:
at r=171 the entire normal-degree plane exceeds its finite allowance,
while 84 short independent outputs in a larger slice repair the same
prefix. Both retained finite sources have e_mid=0, so this is no
forced-line obstruction. These author-tier-0 results supply neither
a uniform height bound nor a modular mixing estimate.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/discrepancy_content/_index|discrepancy
construction]] supplies four direct integral mechanisms with explicit
reconstruction bounds. Four complete low-score successor windows test
whole discrepancy normalization, zero-boundary filtering, affine boundary
correction and delayed inversion. Two entire sufficient families fail,
but different paid selectors repair those same windows. L811 also
supplies unbounded actual same-prime levels with difference-complexity
surplus on each fixed aperiodic source; their low-score whole sum-zero
spaces are nonprincipal. Integer height on an unbounded subset remains
open. Surplus does not imply balanced rational basis degrees, and none
of these constructions supplies the missing Fourier estimate.

The [[theory/g2_divergence/L949_integral_defect_position_quotient/_index|complete
integral defect quotient]] makes every congruence and its integral section
explicit. Its height formula still requires a paid reference vector and a
controlled reciprocal. The [[theory/g2_divergence/L950_surplus_defect_selection/_index|surplus-family
construction]] supplies these inputs for every h=0,...,6552 at r=8191:
the same actual F_23 jump is full and untrapped, the whole signed score is
below r/10, and direct selectors have height below2^20525 with nonzero
sums modulo23. Backward shifts repair the direct map's loss of h directions,
giving a full rational span of integer vectors below2^20536. Both bounds
fit the original squared budget2^(9r). This settles the entire finite
family, without requiring lattice saturation for SM(b). It does not pay
those seed and recurrence inputs at unbounded levels of each fixed source.
Neither the exact congruence description nor its basis algorithm is a
mixing estimate or a source-uniform height theorem.

The [modular-remainder construction](modular_remainder_selection/_index.md)
retains integer prefix errors instead of assuming a rational lift of a
modular recurrence. A qualifying r=570 rank certificate disproves that
lift hypothesis. The exact correction lattice has an escaping integer
point and, at maximal remainder degree, full rational span, with no
uniform height estimate. At the common qualifying surplus level r=3072,
both complete constant-remainder planes, over 5 and 23, exceed the
rate-five budget for EVERY nonzero vector. A linear remainder over 5
repairs that SAME window with three original integer escapes below the
rate-9/2 bound. These finite tests distinguish the correction families;
they neither refute favorable-level selection nor establish its
source-uniform height. The full polynomial remainder and the original
sum character must be retained in any quantitative continuation.

The [coupled-remainder account](remainder_coupling/_index.md) pays a
supplied character-zero frame by exact rounding in the original norm.
Its stronger one-coordinate phase estimate fails at a qualified r=6143
window: the entire linear-remainder family projects onto one primitive
character line, and every escaping member exceeds 2^(5r). A quadratic
remainder repairs that SAME window with two integral escapes satisfying
H^2<=2^(6r). The exact even-block retraction and lift also pay a supplied
endpoint-transverse pair or full short base span. Their explicit
rate9/2 bound for k>=log_2(s) does not yield unbounded levels on a fixed
aperiodic source, whose anchored block lengths k are bounded. The
existential trace chain remains open, as does a favorable character hit
on unbounded qualifying levels of every fixed residual source. Neither
this local failure nor its finite repair is a modular mixing estimate.

The [weighted real-separation construction](real_separation_selection/construction.md)
pays a separate consumer at x=512/729. Periodic completion gives original
centered norm-one pairs with actual degree, contact, normality and strict
real separation on unbounded levels of a specified fixed paired source
class. All-pair Taylor-value interpolation exceeds its height allowance,
and a source-only obstruction prevents extending its two-term family to
every paired source. Neither result supplies the original same-prime
full/untrapped selector. The general modular character-height estimate
and the general weighted positive-source height-and-separation estimate
remain distinct open links.
