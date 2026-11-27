---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/arithmetic_limits
desc: "Fixed-measure clock restrictions, affine-lattice congruences, and the exact limitations of full-class and norm repairs."
tags: []
sources: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:19:34Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/arithmetic_limits

***

## Fixed donors do not describe every reset

With fixed labelled donors, returning each donor after m full source turns
gives clock $(m\ell,mA)$. Returning the unlabelled weighted measure may
happen sooner. For word 231114121111113 of clock (15,24), take phases 0,5,10
with weights 1/4,1/4,1/2. Their length-5 block sums are 8,9,7. Target 31121
has clock (5,8); evolved weights 1/4,1/2,1/4 at phases 5,10,0 restore the
same measure. Its value is 665/13, with source maximum 437483825/2428309.
Thus labelled whole turns are not necessary for unlabelled return.

The corrected fixed-measure restriction is proportional clocks,
$B/n=A/\ell$. Multiply weight updates on a permutation orbit of returning
donors: the traversed source exponent sum is the corresponding multiple
of A. Repeating to a common traversal length recovers the labelled form.
This argument does not apply to pointwise scalar resets, as the changed-clock
native-29 witness in [reset constructions](reset_constructions.md) shows.

For three distinct integer donors $X_0,X_1,X_2$, an integer Z strictly
inside their hull admits strictly positive $\mathbb Z[1/6]$ weights
exactly when
$\operatorname{core}_6(\gcd(X_0-X_2,X_1-X_2))\mid Z-X_2$.
Necessity follows from the affine lattice over that localization. For
sufficiency, Bezout gives a localized solution; the one-dimensional
kernel has localized rational points dense in its real line, so it meets
the open interval of strictly positive real solutions. Hull membership
alone does not supply the congruence.

For two unequal donor clock sums separated by d and a strictly interior
target sum e below the larger one, the smaller-clock weight is
$$
\alpha=\frac{2^{d-e}(2^e-1)}{2^d-1}.
$$
Its reduced odd denominator is $(2^d-1)/(2^g-1)$, where $g=\gcd(d,e)$.
This denominator is a power of 3 only for
$(d,e,\alpha)=(2,1,2/3),(6,3,8/9)$. If d is odd its denominator is
prime to 3 and greater than 1. If g is even, its 3-adic valuation is
$v_3(d/g)$, while the geometric sum exceeds d/g. If g is odd and d
even, the denominator is at least $2^{d/2}$, whereas its possible
power of 3 is at most $3d/2$. This excludes d at least 8; checking 2,4,6
gives the list. Three donors and larger admissible rings are outside it.

## Balanced targets and class payment

For fixed clock $(\ell,A)$, rotate a word to a minimum of the discrepancy
$s_j-jA/\ell$. Its prefix sums are at least $\lceil iA/\ell\rceil$, so
$$
\max_j C_{\mathrm{rot}_j w}\ \ge
\sum_{i=0}^{\ell-1}3^{\ell-1-i}2^{\lceil iA/\ell\rceil}.
$$
The upper balanced rotation attains this bound, and equality forces its
prefixes. This is a minimax bound, not a source-supplied target. It also
does not govern the changed-clock scalar-reset example.

An admissible transport cannot universally reach a target of full source
conductor class: source 1111312123 has conductor 6487 and reduced class
499, so
[[theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_index|class monotonicity]]
forbids class 6487. A single balanced-prefix defect need not have full
class either: 1222222 becomes 1223122 on raising its fourth prefix, with
D6005, C8615, gcd5. These are exact failures of the stronger premises.

## Norms do not select the required root

Let $M_{ij}=2^{S_i(j)}$ and $c_i=3^{\ell-1-i}$. Then $M^Tc$
is the vector of rotated carries. Ordinary integrality makes it divisible
by D. Multiplying by the adjugate and using that $c_0$ is a unit mod D
gives the necessary condition $D\mid\det M$, stronger than radical
divisibility. The converse fails: for 11112214,
$$
D=1631=7\cdot233,\quad C=7553,\quad x=1079/233,\quad
\operatorname{core}_6(|\det M|)=380023=7\cdot233^2.
$$
The norm is divisible by D but C is not. This is the selected-root
limitation also described in
[[research/g0_cycles/integer_cycle_divisibility/norm_presentations|the norm presentation]].

The ideal condition retains the missing root: in
$\mathbb Z[1/6][\theta]/(2^A\theta^\ell-1)$, put
$G(\theta)=\sum_i2^{s_i}\theta^i$. Quotienting by $1-3\theta$
gives $\mathbb Z/D\mathbb Z$, where
$3^{\ell-1}G(1/3)=C_w$. Thus ideal membership is equivalent to
D dividing C; norm divisibility is only necessary.

A finite single-prefix norm test covers valid +/-1 changes of an interior
prefix of lower balanced words, $2\le\ell\le40,\ \ell<A<2\ell$,
$\gcd(\ell,A)=1,\ D>1$. With $\phi^\ell=1/2$, $r=iA\bmod\ell$,
the norm up to powers of 2 is that of
$1+2(2^\delta-1)\phi^r(1-\phi)$. Exact resultants cover 8431 words and
1520 distinct polynomials; all fail D divisibility. In 8429 cases the
positive reduced norm is already below D; two exceptions at (5,8) still
fail divisibility. This is finite evidence, with no source reduction to
that family and no all-length norm estimate. A defect in one prefix
height is different from one exceptional circuit in a repeated word.

## Finite construction domains

The optional evidence producer retains these exact limited first tests:

- Full-class transport: positive compositions through length 7 with
  coprime clock, first positive-conductor sum $A_0\le A<\min(2\ell,A_0+2)$,
  and binary words through length 12 with positive conductor,
  $A<2\ell,\gcd(\ell,A)=1$, modulo rotation. Balanced or valid one-prefix
  +/-1 targets are kept only when gcd(C,D)=1. Positive pair/triple weights
  have denominators 2,3,4,6,8. The domains contain 268 and 88 necklaces;
  245 and 83 have full class; 173 and 25 reach a nonrotation target;
  77 and 21 have proper literal packets; 18 in each have largest packet at
  most 3. No complete peak claim attaches to these counts.
- Fixed $H_{47}$: among 170 positive-conductor binary words of lengths 4
  through 16, beginning 111 and ending 1, no literal target occurs. The
  ternary domain of lengths 4 through 11, beginning 111, ending 1 or 3, and
  with positive conductor, gives 152 guarded packets and 4552 nonliteral
  candidates; the shortest guard is 111323 to 231212. In particular
  1112222221 produces candidate carry 310011, which does not decode at
  clock (10,16).
- Positive pair/triple averages among phases 0 through r in an initial
  one-run, $r=2,3,4$, denominators 2,3,4,6,8, with identical affine slopes
  deduplicated for each r, are tested on binary words of lengths r+1
  through 18, starting with $1^r$, ending 1 and having positive conductor.
  This gives 394637 anchor/block pairs and 6964 literal words, but no
  complete per-prefix affine guard on $x\ge17$. This does not exclude
  another coefficient range or a stronger global peak certificate.
- The crossing anchor 39/32 has guarded positive-conductor packets and
  guarded negative-conductor local packets; the explicit accepted words
  in [[theory/g0_cycles/nonlinear_supported_generation/L9121_guarded_binary_packet_descent/_index|L9121]]
  are sufficient witnesses. The expanding local packet is essential to
  cyclic high-minimum tests and is not an ordinary cycle by itself.

Finally, two complete source rotations have concatenated fixed point
$(3^\ell x_i+2^Ax_j)/(2^A+3^\ell)$; ordinary integrality is equivalent
to $(2^A+3^\ell)\mid(x_i-x_j)$, since this denominator is prime to
both 2 and 3. No unproved bound on the source difference is used to exclude
it. The complete-rotation peak obstruction is a separate result in
[[theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier/_index|L9113]].
