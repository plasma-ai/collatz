---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry
desc: |
  Adaptive carry saturation for the tending-depth horn. Unequal-toll
  determinants exclude the fixed-gap w_R schedule; general orbit-selected
  windows still need an arithmetic saturation supplier. Integer carry kernels
  give finite affine certificates on residual tapes, with zero exceptions
  controlled by two independent forms. Their H1 growth remains open.
tags: []
sources: []
created: 2026-10-24T17:12:54Z
updated: 2026-10-27T15:40:20Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/aligned_coefficient_lattice|aligned_coefficient_lattice]]: Fixed three-phase tape exclusion through aligned coefficient elimination:
positive volume saving and a first-jet bound, with a short-vector
multiplicity estimate still missing.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/arithmetic_surplus|arithmetic_surplus]]: Arithmetic specialization of the three-phase determinant: cofinal local
lower bounds, nonresonant defects, and the unresolved all-prime cubic link.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|dimension_loss]]: The open actual-chain dimension loss, its source limitation, and an
explicit uniform arithmetic budget from Thue-Morse reset blocks.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing_clusters]]: Whole-H1 sketch using fixed-term concentration and growing carry images.
The index supplier is proved; the arithmetic norm or admissible-root
supplier remains open. Exact failures and concrete replacement tests.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|joint_clock_loss/]]: A whole-L527 sketch using complete joint reset clocks, paid normalization
and rational residuals; the actual-word loss or primitive-output upper bound remains open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping|joint_grouping]]: Exact joint-lattice and endpoint-gain repairs keep primitive content and
one integer; neither supplies the missing all-H1 arithmetic bound.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|primitive_grouping]]: Primitive grouping repairs the raw carry budget but exposes an integer-root
obstruction. Exact failures, interleaved counterexamples, and the remaining
H1 arithmetic supplier in the whole-L527 argument.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/_index|primitive_image/]]: Growing signed-phase images and global carry kernels, with exact content and valuation repairs and an open all-H1 primitive-height supplier.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression|repeated_reset_compression]]: Repeated affine resets give a fixed-term class exclusion; an exact
primitive regrouping obstruction and restart tests delimit the H1 supplier.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_reset_packets|signed_reset_packets]]: Signed pole elimination on h=3 improves the coefficient budget but
leaves an explicit growing-dimension arithmetic theorem unproved.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/_index|signed_return_selection/]]: Signed complementary returns in one original seed, exact diffuse-word
obstructions, tested weighted-phase repairs, and the remaining all-H1
occurrence and primitive-height problem.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/source_minor_images|source_minor_images]]: Full source-kernel minor images, their first-jet conditional supplier,
and the exact actual-chain repeated-root obstruction to uniform escape.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|three_phase_hankel]]: A nonlinear test of the H1 arithmetic supplier: exact seed nonvanishing
and content divisors, with the primitive-size and all-H1 links still open.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527's full
tending-depth horn]], retaining one positive integer for the entire orbit.
The [[theory/g1_tower/L577_anchor_clearance_reduction/_index|anchor-clearance
reduction]] supplies its exact reset vocabulary at tier 1. The
[[theory/g1_tower/L601_tape_infinitude_form/_index|tape-infinitude equivalence]]
identifies the integrality obstruction at tier 0. Neither changes the target
into a weaker theorem.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|primitive-grouping
analysis]] retains the complete normalized cost, actual interleaved
counterexamples, and the exact odd-lattice root obstruction. It narrows the
remaining arithmetic input without proving the whole target.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping|joint-lattice
and endpoint-gain corrections]] retain coefficient content and the actual M.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|three-phase
Hankel test]] gives exact seed nonvanishing and substantial polynomial
content; its cofinal primitive-size supplier remains open. These finite
and special-schedule results do not prove L527.

## Argument and the open link

For anchors write `x_(t_i)+1=2^d_i m_i`, with positive odd banks `m_i`.
The reset identity is

\[
2^{d_{i+1}+g_i}m_{i+1}=3^{d_i}m_i+2^{g_i}-1.
\]

Composing `k` resets gives

\[
2^{\nu_k}m_{i+k}=3^{O_k}m_i+E_k,\qquad
E_k=\sum_{h<k}3^{O_k-O_{h+1}}(2^{g_{i+h}}-1)2^{\nu_h},
\]

where `nu_h=sum_(a<h)(d_(i+a+1)+g_(i+a))` and
`O_h=sum_(a<h)d_(i+a)`. This retains every additive carry.
The least positive residue of `-E_k 3^(-O_k)` modulo `2^nu_k`
lower-bounds `m_i`. Combining it with the prefix affine identity gives
finite-prefix lower bounds on the same starting integer.

The proposed whole argument has three links:

1. Derive exact carry residues and transfer their positive-integer floors
   to the starting integer. **Proved.**
2. Supply cofinally many windows on every H1 tape whose arithmetic residue
   floors exceed the accumulated real height by an unbounded factor.
   **Open.** This is the substantive supplier; defining the floor does not
   establish its growth.
3. Apply all the bounds to one fixed positive integer. **Proved conditional
   on link 2.** Its finite size contradicts the unbounded floors.

Allowing all initial-prefix residues in link 2 makes it exactly TIF*, hence
equivalent to L527. Concrete tools acting on this form are the unequal-toll
determinant and integer carry-kernel reduction in the two-dimensional affine
bank image. Their general window-selection and height inputs are unproved.
No strict weakening of the whole target is asserted.

## A retained-carry repair

[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_index|L1450]] proves the
supplier for the fixed-gap schedule `d_(i+1)=ceil(6d_i/5)`,
`g_i=ceil(3d_i/10)`, with every positive initial depth. For the two actual
tolls `A=2^g-1`, `B=2^h-1`, adjacent residue equations imply

\[
Br\equiv A3^{e-d}u\pmod {2^{\min(g+e,h+f)}}.
\]

When both products lie below the modulus they are equal, so
`r >= A3^(e-d)/gcd(B,A3^(e-d))`. The identities for the gcd of two
Mersenne numbers and the bound `3^v_3(B)<=3h` make that floor larger than
the hypothesized small residue. The proof bounds the real carry separately
and obtains unbounded finite-prefix seed bounds.

Unlike the
[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|two-gap selector proof]],
this determinant compares actual successive tolls. On `g=h=1` it reduces
to the pure relation `r=3^(e-d)u` whenever there is no wrap. Thus fixed
gaps do not inherently prevent pair rigidity. The required size and spacing
conditions remain essential, and the result does not cover arbitrary H1 tapes.

## Signed comparison on actual banks

The same determinant has a useful signed form that retains the link between
successive banks. For two resets put `d=d_i`, `e=d_(i+1)`, `f=d_(i+2)`,
`g=g_i`, `h=g_(i+1)`, `K=e+g`, `L=f+h`, and suppose `e>=d`.
Write `A=2^g-1`, `B=2^h-1`, `s=e-d`, and

\[
F=A3^e-B2^K,\qquad
\Delta=Bm_i-A3^s m_{i+1}.
\]

The actual reset equations give, exactly,

\[
2^{\min(K,L)}\mid\Delta,\qquad
2^K\Delta=-F m_i-A^2 3^s.                    \tag{2}
\]

The divisibility follows by multiplying the two reset equations by `B`
and `A`, subtracting, and cancelling the odd unit `3^d`. If `F>0`,
positive integer banks make `Delta` strictly negative. Therefore

\[
m_i\ge
\frac{2^{K+\min(K,L)}-A^2 3^s}{F}.             \tag{3}
\]

This is an author-recorded bank lower bound, useful only where its right
side is positive. It can be transported to the fixed starting integer by
the affine identity. It is not an additive charge to be summed over resets.
On the fixed-gap schedule its logarithmic leading coefficient is
`3/10+(2-alpha)6/5`, which exceeds that schedule's bank-height coefficient
`5alpha-15/2`. On the linear depth ramp, the bound grows only exponentially
in the current depth while the bank-height budget has a quadratic exponent.
Thus this local form does not close the cumulative gap.

The sign is essential at exactly the second identity in (2): with carry
sign `c`, its last term is `-c A^2 q^s`. The 3x-1 cycle with
`d=e=f=2`, `g=h=1`, and `m_i=m_(i+1)=1` has `F=1` and `Delta=0`.
The positive-sign strict inequality does not transport to that cycle.
The 5x+1 version retains `q=5` and its own reset-domain condition;
no multiplier-3 height estimate is transferred to it.

### The cumulative signed-minor attempt

Two consecutive composed windows have the form
`2^K m'=3^D m+A` and `2^L m''=3^E m'+B`, with positive odd carries
`A,B`. Put `p=max(D-E,0)`, `s=max(E-D,0)`, and
`F=A3^E-B2^K`. The same calculation, without a restriction on `D,E`, gives

\[
\Delta=B3^p m-A3^s m',\qquad
2^{\min(K,L)}\mid\Delta,\qquad
2^K\Delta=-3^pFm-A^2 3^s.
\]

For `F>0` this supplies the cumulative lower bound

\[
m\ge\frac{2^{K+\min(K,L)}-A^2 3^s}{3^pF}.     \tag{4}
\]

**Exact failure of this supplier on the linear ramp.** Start at a ramp
anchor of depth `d>=26`, where subsequent depths are `d+1,d+2,...` and
all gaps are 1. If the first window contains `k` resets, then

\[
D=kd+k(k-1)/2,\quad K=D+2k,\quad A\ge3^{D-d}.
\]

For every `k>=3`, `A>2^K`. At `k=3` the required inequality is
`3^(2d+3)>2^(3d+9)`, which follows from `3^12>2^19` and `d>=26`.
Increasing `k` multiplies the ratio by
`3^(d+k)/2^(d+k+2)>1`. The numerator of (4) is consequently negative
for every second window, regardless of its length or number of ones.

For `k=1,2`, a positive right side of (4) is at most `2^(2K)`, since its
denominator is a positive integer. Rounding upward to an odd integer costs
less than a factor two. Here `K<=2d+5`, so the normalized seed bound is
at most `2^(5d+11)/H_(t_i)`. On the ramp `d=4+i`, while

\[
\log_2 H_{t_i}\ge\log_2 P_{t_i}
 >i^2/4+3i/4.
\]

Thus these upper envelopes tend to zero. The exact affine version also
stays bounded, because this ramp has `S_i<2`. No choice of the two
consecutive composed windows makes this particular positive-sign floor an
unbounded seed supplier on the ramp.

This is a limitation of (4), including its `F>0` branch and direct
positivity estimate. It does not refute L527, multi-row cancellation,
other determinant estimates, or the separate known exclusions of the ramp.
The obstruction is the squared first carry in (4), not merely the number
of terms in a chosen carry expansion. A credible repair must cancel that
carry before bounding its magnitude, or supply a different arithmetic
comparison.

## Cancelling carries before estimating the banks

Common-endpoint elimination does not remove the endpoint. For successive
windows with data `(D,K,A)`, `(E,L,B)`, `(F,J,C)`, write

\[
P=3^EA+2^KB,\quad Q=3^FB+2^LC,\quad
R=3^FP+2^{K+L}C.
\]

The exact identities are

\[
PQ-BR=2^L3^EAC,\qquad
B3^Dm_0-Pm_1=-A2^Lm_2,\qquad
Q3^Dm_0-Rm_1=-A2^{L+J}m_3.
\]

For odd actual banks, the last two expressions have exactly the displayed
dyadic valuations. Their minimum absolute values merely restate endpoint
bank positivity. Dividing out odd common factors supplies no extra dyadic
precision. This failure concerns these common-endpoint minors, not all
multi-row combinations.

Disjoint windows allow another construction. For rows
`2^K_j m'_j=3^D_j m_j+A_j`, compute an integer vector `u` with
`sum u_j A_j=0`. Put `D_*=min D_j` and `K=min K_j`. The quantity

\[
\Delta_u=\sum_j u_j3^{D_j-D_*}m_j
\]

is an integer multiple of `2^K`. Retain the full prefix affine formula
`m_j=a_j M+b_j` and compute `Delta_u=U_u M+V_u` **before** estimating
its magnitude. Large coefficients can cancel in both affine coordinates;
the triangle bound on the individual banks can miss that cancellation.

[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451]] proves two
valid finite instruments. A single form with `U!=0` gives
`M >= (2^K-|V|)/|U|`, provided its root `-V/U` is not an admissible
positive integer realizer. Two forms with nonzero affine determinant give

\[
M\ge\frac{2^K}{\max(|U_1|+|V_1|,|U_2|+|V_2|)}.                 \tag{5}
\]

The latter has no root exception because the two forms cannot vanish
together. The common integer `M>=1`, rather than unrelated bank choices,
is used in both inequalities.

### Exact construction and finite tests

Compute a basis of the integer kernel of `(A_j)` by extended-gcd row
operations. Map every basis vector to its pair `(U,V)` using the exact
prefix coefficients. Clear their common dyadic denominator, compute a
basis of the resulting rank-two integer image by gcd row operations, and
reduce that two-dimensional basis. Retain the coefficient vectors giving
each image row. Reduction is a search device: the final certificate checks
only integer carry cancellation, exact affine coefficients, a nonzero
determinant and the proposed norm bound. No reduction theorem is a premise.

Reducing coefficient size weighted by individual bank heights failed to
give useful late bounds on the tested ramp, burst and corridor prefixes.
Reducing the affine image with three disjoint windows also failed there.
Four rows can remove large common factors in that image. Exact retained
four-window certificates give (5) at least `2^883`, `2^284`, and `2^1326`
on specified prefixes of those three words. Their words and integer
vectors are in L1451's evidence. These finite results decide that
multi-row cancellation is a viable instrument; they do not prove a
uniform bound over all windows or any infinite H1 assertion.

### The zero direction and the remaining supplier

An individual short form can vanish at the actual positive integer.
On four one-reset windows of the orbit of 7, the carry annihilator
`(629,-963,295,195)` gives `Delta=9(M-7)/4096`. The affine image has
rank two. Ignoring the root would give the false bound `7>=16321/9`.
More generally, independent forms evaluated at any integer realizer can
be combined with integer coefficients to produce a nonzero form
proportional to `M-R`. Full rank never excludes this direction.

The open quantitative input is therefore a bound on **two** independent
affine forms relative to their common modulus, or a bound on a single
form with its positive-integer root controlled independently. Defining
the integer kernel or observing small finite norms does not supply it.
The pair criterion is sign-insensitive; uniform shrinkage would exclude
fixed-denominator rational realizers too. It is a sufficient condition
whose equivalence to L527, or strict weakness relative to it, is not
established. The complete positive-integer all-prefix formulation remains
equivalent to L527.

The cyclic 3x-1 and 5x+1 controls retain zero forms on their period banks.
The scalar and pair criteria preserve these cases. No cyclic endpoint
identification is used on a nonperiodic tape.

## What cumulative positivity does not supply

Dividing the composed reset identity gives

\[
m_i=A_km_{i+k}-C_k,\quad
A_k=2^{\nu_k}/3^{O_k},\quad C_k=E_k/3^{O_k}>0.
\]

The terminal bank bound `m_(i+k)>=1` yields `m_i>=A_k-C_k`.
H1 does not force these lower bounds to grow. For the literal word
`d_i=4+i`, `g_i=1`,

\[
A_k=4^k(2/3)^{4k+k(k-1)/2}\longrightarrow0.
\]

Every real bank starting with `m_0=1` and following the reset stays above 1,
since `3^d/2^(d+2)>1` for `d>=4`. Consequently the real linear system of
reset identities and bank positivity is consistent for all prefixes with
that same initial bank. It cannot yield an unbounded lower bound on it.
This word has decreasing anchor scores, clearance `Q_i=3d_i+1 -> infinity`,
and `P_N -> infinity`, so it satisfies H1 and DIV*. The first successor
bank is `41/32`: it is not an integer orbit. The example refutes the
positivity-only relaxation, not L527. A successful cumulative repair must
retain more than positivity of the banks.

## Window bounds and their scope

Let `P_t=3^O_t/2^t`, `S_t=C_t/3^O_t` and `H_t=P_t(1+S_t)`.
If `r` is a least suffix residue for an `h`-letter window starting at `t`,
every positive integer realizer satisfies both

\[
M\ge r/H_t,\qquad M\ge r/P_t-S_t.              \tag{1}
\]

The bound `r/H_t<2^h/H_t` limits the first instrument only. It is not a
ceiling for every finite-window lower bound. An exact counterexample is the
orbit of 27, at `t=72`, with the window `101`. There `r=1`,

\[
P_t=\frac{109418989131512359209}{4722366482869645213696},\qquad
H_t=\frac{938736382725161937131}{2361183241434822606848}.
\]

The second bound in (1) equals 27, while `8/H_t<27`. This can be checked by
72 direct shortcut steps and exact cross multiplication. For the exact
affine instrument the valid ceiling is `2^h/P_t-S_t`.

If `S_t` is bounded, a bounded normalized ceiling also bounds this stronger
ceiling. If `2^h/H_t<=1`, the stronger ceiling is at most 1 even without a
bound on `S_t`. Outside those conditions no universal local impossibility
follows. Dividing the word space by a normalized one-window margin is a
classification, not an exclusion theorem or a demonstrated strict weakening.

## Post-mortem and next mathematical test

Directly composed signed minors fail because of their squared carry.
Common-endpoint cancellation exposes the unchanged endpoint bank.
Disjoint-row affine reduction does cancel large carries and succeeds on
finite residual examples, so a claim that every cumulative repair fails
would be false. Its unproved link is the all-H1 norm estimate with the
zero direction handled. This is a failed whole-target argument with a
retained arithmetic construction, not an exclusion of the construction.

Two further mechanisms merit separate first tests. A sign-constrained
kernel search would seek a single form with `U,V` of the same sign,
making nonvanishing follow from positivity. Its first test is an exact
cone-constrained reduction on the retained words and the three cyclic
controls, followed by an estimate using the positive offset rather than
only absolute values. A quantitative image-index approach would bound
the gcds of three-row affine minors after a fourth row is added. Its
first analytic test is the linear ramp's exact index as a function of
window length, including exceptional common factors, and the separate
estimate for the second short direction. Neither input is presently
proved for arbitrary H1 words or arbitrary shallow bursts.

The control maps satisfy the reset with multiplier `q` and carry
`c(2^g-1)` in the coordinate `y=(q-2)x+c`. The determinant alone cancels
the sign. L1450 identifies the additional multiplier-3 estimates, positive
deposit bounds, and fixed-integer order input its conclusion consumes.
