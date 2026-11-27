---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/limits
title: "Arithmetic limits of formal degree and point saturation"
desc: "A conditional modular lifting criterion, its failed automatic hypothesis, and the exact costs that polynomial corrections still need to control."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T17:29:40Z
---

# Arithmetic limits of formal degree and point saturation

***

Use the [research sketch's notation](_index.md). All statements below keep
the full integer coefficient kernel; replacing it by an arbitrary cleared
rational basis loses precisely the arithmetic being tested.

## Reduction at a prime: a conditional criterion

Fix a prime $p$. Suppose $T_w\bmod p$ has normal rank $n$ and

$$\operatorname{rank}_{\mathbb F_p}C_D
=\operatorname{rank}_{\mathbb Q}C_D. \tag{RS}$$

If $D\ge d_{\max,\mathbb Q}$, then

$$
p\nmid[\Lambda_n:S_D]\quad\Longleftrightarrow\quad
D\ge d_{\max,\mathbb F_p}. \tag{1}
$$

Smith reduction of $C_D$ shows that (RS) makes reduction of its saturated
integer kernel onto $\ker_{\mathbb F_p}C_D$ surjective. For $p\ne3$,
homogeneous evaluation at $(8,9)$ differs by a unit from ordinary
evaluation at $8/9$ in the field. The polynomial kernel is a direct
summand; a reduced basis specializes independently at every finite point.
Its degree-$D$ image therefore has dimension equal to the number of
minimal degrees at most $D$. For $p=3$, homogeneous evaluation is at
infinity: the multiples $Y^{D-d_i}$ expose the independent leading vectors,
giving the same dimension count.

Finally, $\Lambda_n$ is saturated in the ambient integer lattice, so its
reduction has dimension $n+1$. The reduction of its sublattice $S_D$ has
that dimension exactly when $p$ does not divide the finite index. This
proves (1), with (RS) retained as a hypothesis.

The automatic use of (RS) is false. For $n=4$, $w=00010001000$, the
rational minimal degrees are $(8,8,9,10,16)$, whereas those over
$\mathbb F_{17}$ are $(7,8,9,10,16)$. At cutoffs $16$ and $19$ the
coefficient ranks are respectively $(119,118)$ and $(131,130)$ over
$(\mathbb Q,\mathbb F_{17})$. Yet the **lifted integer** specialization
image has rank five modulo $17$ at both cutoffs. Thus (RS) is sufficient
for the criterion, not necessary for the absence of an index factor.

The unconditional test is

$$\operatorname{rank}_{\mathbb F_p}\bigl(\operatorname{ev}_{(8,9)}M_D\bmod p\bigr)=n+1.$$

It cannot be replaced by the dimension of the entire modular coefficient
kernel. The exact coefficient matrices and lifted images for this witness
are reconstructed by the shared evidence entry point.

The smaller boundary obstruction is now explicit in
[[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_index|L9950's filtered-map formulas]].
A nonzero lifting quotient can have injective multiplication by $Y$;
full rank stability is therefore unnecessary even at the prime two.
[[theory/models_computation/burst_compression/L9951_origin_index_eight_repair/_index|L9951 gives an actual index-eight origin image and paid boundary repairs]].
The affine integral-lift height remains a separate obligation.

## Largest degree and exterior data

An inexpensive rational normal form need not have an inexpensive integral
representative. For the fixed Thue--Morse word at $n=13$, the canonical
Popov minimal degrees are

$$107,107,107,107,107,107,107,108,108,112,118,133,137,150.$$

Thus the largest is already below $n^2=169$. Nevertheless, individually
clearing the rational rows and applying the retained lattice reduction
gives an integral family of height above $2^{2167}$ and an image index
above $2^{23232}$. Its full paid inequality fails by more than $70$ bits:

$$5H3^{E}>2^{V+70}.$$

The complete polynomial rows and reduced integral family are retained.
The checker verifies their equations, Popov conditions, full-module
degree comparison, exact image index and integer height inequality.
This refutes universal payment of that specified output. It is not a
lower bound on the last minimum of the full lattice or even of that
canonical image lattice. Joint selection in the coefficient lattice
addresses a different arithmetic object.

L4476's bound controls $\sum_i d_i$, which can be cubic. A quadratic
bound for $d_{\max}$ requires additional information on the other degrees
or a direct reduction invariant. A tropical upper bound for a maximal
minor is not its exact degree, and dividing by the full polynomial gcd
is indispensable. No uniform cyclotomic classification of these gcds,
or word-uniform extremality of an edge word, is proved.

The explicit L9948 edge correction has a quadratic degree and paid height.
For a word differing from the pure ramp only in its first $h$ local
positions, $h\le n$, the changed matrix entries lie in the first $h$ rows
and last $h$ columns. Gaussian auxiliary rows supported before those last
columns can be chosen to vanish on rows $h+1,\ldots,n$. Their first $h$
residuals form an invertible scaled Vandermonde matrix. An adjugate corrects
the affected ramp relations; exact common polynomial factors of each
whole corrected vector may be divided before integral specialization.

This is a first-tested extension of the one-entry repair, not a uniform
central-window theorem. The default evidence reconstructs every word
$1^h0^{3n-1-h}$ with $1\le h\le\lfloor n/2\rfloor$ at $n=4,6,8,10$,
checks its polynomial equations and evaluated independence, and verifies
the complete paid inequality by integer comparison.
If an arbitrary central block is changed, those
auxiliary rows no longer solve the unaffected equations. Substitution of
an arbitrary inverse reintroduces sums of polynomial degrees and nonunit
integral costs. The missing estimate is a correction or elimination that
keeps **each** resulting degree below the paid quadratic ceiling and
controls coefficient height.

For the complete original lattice's last-coordinate ideal, the tentative
divisor $9^{n^2}\prod_{j=1}^{n-1}(9^j-8^j)$ is false: the word
$00011001100$ has generator $5\cdot9^{14}$, while that expression lacks
the prime $5$. Including the factor with $j=n$ repairs this counterexample
and survives finite first tests. No uniform divisor theorem or inexpensive
representative follows; this candidate is not a premise of the route.

## Why a small point defect is not the missing height theorem

L9944 gives a family whose maximal minors have small product-derived height
and common point multiplicity $h=o(n^2)$, conditionally on degree slack.
Dividing those minors by $(9Y-8)^h$ is integral and height nonincreasing.
Recovering individual rows from those exterior coordinates may still cost
a sum of roughly $n$ row degrees.

L9945 isolates an even smaller hard instance. A defect-one family with
coefficient heights bounded by $81$ can have a primitive raw constant
relation of height $9^L$. The bounded-degree-independent constant-operation
bound is false. Its polynomial repair uses the multiplier $p_L$ of height
at most $32$ and exactly recovers the Gaussian row. Therefore a theorem
allowing polynomial operations with degree slack remains a credible repair.

One must either prove such an integral polynomial saturation theorem or
select directly from the whole small coefficient body. Full rank over
$\mathbb Q(Y)$, point multiplicity, reduction modulo a prime, and a
specialization index are useful inputs; none alone supplies the affordable
evaluated representative.
