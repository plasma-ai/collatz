---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/contribution_interfaces
desc: |
  Composition of the central coarse bounds, actual-address packet laws
  and complete loss accounting. The two-grid conditional interfaces
  agree after their normalization is reconciled; the located flat
  remainder and signed arithmetic estimate remain unproved.
tags: []
sources: []
created: 2026-10-21T04:04:53Z
updated: 2026-10-21T04:04:53Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/contribution_interfaces

***

**Scope and standing.** These are Plasma AI's author arguments toward
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
at tier 0. The ten linked claims supply exact reductions, coarse
estimates and counterexamples to proposed suppliers. They do not give an
upper estimate for the actual closing count. The conditional source
construction retains the claims-checked, proof-unverified standing of
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin
Theorem 2.1]]; no proof step or numerical constant is imported from it.

## One carry convention and two alternative rotation reductions

For a chronological binary word, use

\[
 S(w)=\sum_{i:w_i=1}2^i3^{\sum_{h>i}w_h},\qquad
 D=2^A-3^K,\qquad Q_{\rm all}=D H_{\rm all}/\binom AK.
\]

All closing counts include repetitions. Work at even `A=2m` on
`4/7<K/A<log_3(2)` with `D>=2^(A-1)`. Two different independent
product laws cover the same rotation-invariant closing family.

- [[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889]]
  uses half lengths `m,m` and left weight `floor(K/2)`. With
  `Nc=binom(m,floor(K/2))*binom(m,ceil(K/2))` and
  `pc=Nc/binom(A,K)`, it proves `pc Qc<=Qall<=A pc Qc`.
- The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice|crossing
  reduction]] uses `w=0u1v`, tail lengths `m-2,m` and weights
  `floor(K/2)-1,ceil(K/2)`. With its product size `Na` and
  `pa=Na/binom(A,K)`, it proves `Qall<=A pa Q+`. The
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/crossing_flux|crossing
  transport]] independently retains this law and proves `H+=H-`
  by a first-return bijection between upward and downward crossings.

These are alternatives, not successive reductions. Apply the appropriate
outer multiplier once. Component masses in a decomposition of either
single product law sum to one before that multiplier. Independence holds
before closure; selecting a distinguished closing rotation does not
produce a new independent law. Smaller rotation orbits stay covered.

## What the coarse estimates actually supply

L889 gives a coarse convolution norm gain on the unfolded central carry
law, with its normalization and scale explicit.
[[theory/g0_cycles/L892_prefix_conditioned_coarse_gain/_index|L892]]
retains every left prefix of length `t<=floor(A/8)`, with exact weight
`pi_p=Np/Nu`, while proving a uniform coarse gain for the independent
suffix and right-half factors. In its notation the remaining joint law is

\[
 K_p(e,z)=\Pr(E=e,Z_p=z\mid p),\qquad
 Q_c=D\sum_p\pi_p\sum_{e,z}K_p(e,z)
       {\bf1}_{D\mid r+2^t(Vz+e)}.                    \tag{1}
\]

The bound is on `sum_e Kp(e,z)`. Equation (1) still needs the
compatible remainder. [[theory/g0_cycles/L890_dyadic_carry_address_covariance/_index|L890]]
proves that exposing the full half-length remainder fixes the left word,
and computes exactly the covariance lost by replacing the joint table
with its marginals. The retained `(22,13)`, `(34,20)` and `(40,24)`
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/supplier_tests|address
witnesses]] show that this replacement can introduce a false closure,
including at L892's protected-prefix scale.

[[theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound/_index|L891]]
also disproves exponential smoothing uniformly over all nonsingleton
balanced fibers. L889's rotation cover avoids that false requirement
without discarding its probability. None of these results transfers
automatically from unfolded carries to folded residue laws, or from
equal halves to the unequal crossing tails.

## The two conditional cover interfaces do agree

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/full_pair_cover|full
pair cover]] and the [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/regular_tree_interface|regular-tree
incidence argument]] compose on one common construction as follows.

Their exact-count conventions must first be distinguished. The full
cover's equal-half example uses the centered carry
`T(u)=2S(u)-3(2^m-3^j)`. If `f0=3^(K-j)S(u)` and
`g0=-2^m S(v)` are the literal central addresses, its two centered
addresses are the images of `f0,g0` under the same affine map
`x -> 2x-3*3^(K-j)*(2^m-3^j)` modulo `D`. This follows from
`3^(K-j)*(2^m-3^j)+2^m*(2^m-3^(K-j))=D`.
The map preserves equality, hence `Qc`, but need not preserve coarse
cells or their norm profiles. The cover's rectangle and incidence
algebra also applies directly to the literal addresses, with new
coarse laws formed from those addresses. That is the construction
used below; no coarse estimate is transferred by the affine map.

First form the two actual residue supports modulo `D`. Only then pad
them onto an integer circle. Both grids keep their source translations;
reflection sends an integer interval `[x,x+n)` to `[1-x-n,1-x)`.
Thus the right grid origin is `d_nu+1`, not `d_nu`. For `w=2^t`
use the cover's `M_src=b ceil((A+1-t)/b)` and padded length
`L0=w*2^M_src` in both calculations. The source depth is
`ell=M_src/b`; `M_src` is distinct from the half length `m`.
No modulus, affine offset or coarse grid is replaced.

The same rectangle algebra applies to the crossing law with its own
literal addresses. Its tail carries lie below `3^m-2^m<D` for
`m>=3`, and the dilations are units modulo `D`; fixed-weight carry
injectivity therefore gives distinct residue labels in each factor.
This verifies the uniform-support input without identifying its coarse
law with L889's equal-half law.

Let `lambda_c` be the original pair mass of a structured rectangle,
`n_s` its physical mesh, `F_(c,s),G_(c,s)` its occupied-cell counts,
and `R_(c,s)` its number of intersecting occupied cell pairs. Set

\[
 \omega_{c,s}=\frac{\lambda_c D}{n_sF_{c,s}G_{c,s}},
 \qquad\mathcal W_s=\sum_c\omega_{c,s}R_{c,s}.
\]

At branching numbers `r_(c,s),v_(c,s)`, the elementary incidence
bound is `R_(c,s+1)<=2 min(r_(c,s),v_(c,s)) R_(c,s)`.
For `B=2^b` and `r_(c,s)>=B^(1-delta)` this gives the proved
factor `2 B^delta` per block. The remaining source-shaped case
has `v_(c,s)=1`. It requires an additional arithmetic inequality
on that same weighted forest:

\[
 B\sum_{c\in O_s}\frac{\omega_{c,s}R_{c,s+1}}{r_{c,s}}
 \le\Gamma_s\sum_{c\in O_s}\omega_{c,s}R_{c,s}+e_s.   \tag{2}
\]

Use `O_s={c:v_(c,s)=1}`, as in the full cover. Its complement has
near-full first branching by the source alternative, so the incidence
proof applies with this partition. The regular-tree page instead takes
the complement of the near-full case as its one-child set. Either
partition gives the same form of recurrence with its own aggregate
hypothesis; a bound for one sum is not silently transferred to the other.
Neither version is proved. With `g_s=max(2 B^delta,Gamma_s)`, the
conditional recurrence is `Wcal_(s+1)<=g_s Wcal_s+e_s`.

Comparable terminal bin masses cost a factor four once. Exact closing
incidence costs the additional mesh factor `w`. The combined bound is

\[
 Q_c\le4w\frac D{L_0}\prod_{s<\ell}g_s
       +4w\sum_{s<\ell}e_s\prod_{s<t<\ell}g_t
       +D F_{\rm flat}+D b_d.                         \tag{3}
\]

Here `Fflat` is the full weighted mass of the two actual target bins
in norm-flat packets, and `b_d` is unclassified pair probability.
There is no mesh divisor in these last two terms. Exact full covering
removes `b_d`, while retaining the flat packets. The cover's extraction
fraction includes its coarse-bin loss
`kappa=2^(-(q+1)delta M_src)w^(1-q)`. Its number of layers and all
two-child errors are charged in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/loss_recurrence|full
loss recurrence]], rather than inferred from balanced depth.

For `delta=1/400`, `b>=400`, `w<=A` and the required source
threshold, (2) with `Gamma_s<=2 B^delta` has a structured main
term bounded by `C0 A 2^(A/200)`, where `C0=4*2^(b/400+1)`.
If the other terms in (3), on this same cover, obey
`E<=C1(A+K)^r 2^(zeta A)`, `zeta<1/100`, the outer rotation
bound gives the consumer constants
`C=C0+C1`, `d=1+max(1,r)` and `eta=max(1/200,zeta)`.
If `ell0` and `Aerr` are the source and error thresholds, take
`Astart=max(32,2b(ell0+1),Aerr)`. These
constants specify the conditional implication; the premises are open.

## Folded kernels and the length-dependent norm test

[[theory/g0_cycles/L893_folded_conditional_coarse_gain/_index|L893]]
provides a direct estimate after the genuine conductor fold. For every
nonempty left restriction, including a singleton, with the full central
right factor retained, its relative counting norm and labelled operator
norm have gain at most `(2wJ/Nv)^(1/qprime)`. Here `Nv=binom(m,ceil(K/2))`,
`Smax=2^(A-K)(3^K-2^K)` and `J=floor(Smax/D)+1`; for `A>=1024` and dyadic `2<=w<=A` the
gain is at most `2^(-A/(20qprime))`. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain|folded
proof]] separately verifies the same estimate on the literal crossing
product, with its own offset and smaller lift count. This supplies the
folded estimate directly; no affine transfer of coarse norms is needed.

The refined kernel retains the quotient sum `z` and remainder sum `r`
after folding at `D` and padding to `L0=wM>2D`. Its closing mask is
exactly `(z,r)=(0,0)` or `(M-1,w)`. The signed operator on original
left-word labels obeys the stronger bound `(J/Nv)^(1/qprime)`.
It permits arbitrary coefficients of modulus at most one on the original
pairs, including rotation-survival masks. It does not control the signed
sum against those masks sharply enough. Arbitrary right restrictions
are outside the stated exponential gain. In particular, a source
extraction that restricts both margins cannot apply this rate afresh
without proving a replacement right-factor bound.

The independent
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/renewal_operator|length-dependent
operator]] also retains the full conductor and literal offset. With
`p=K/A`, `Bf(x)=f(2^(-1)x)`, `Cf(x)=f(3x+1)`, and
`f0=1_{0}-1/D`, using the counting `L2` norm, it gives

\[
 P_p(z)=pzCB(I-(1-p)zB)^{-1},\qquad
 Q_{\rm all}=1+\frac D{\pi_{A,K}}
                 [z^A](P_p(z)^Kf_0)(0),
 \quad \pi_{A,K}\ge\frac4{7(A+1)}.
\]

Odd anchoring preserves all rotation orbits, including repetitions.
The balanced length mixture has weights
`binom(b-1,k-1)binom(A-b-1,K-k-1)/binom(A-1,K-1)` and retains
its singleton endpoints. A uniform operator approximation error at the
root costs `D/pi_(A,K)` in this formula. Local errors accumulate as
`product_internal(1+epsilon_v)-1`, with every vertex charged.

[[theory/g0_cycles/L894_length_twisted_renewal_contraction/_index|L894]]
proves a two-step squared norm at most
`1-1/(512 ceil(log_2 D)^2)` on mean-zero functions, uniformly for
`|z|=1` and `4/7<=p<=2/3`. Its explicit monomial packet prevents
a constant uniform two-step gain. More strongly, the exact conditioned
operator `M=pi^(-1)[z^A]P^K` is a translation average at this conductor,
and `Tr(M)=Qall`. Fixed-sum sparsity gives
`D||Mf0||2>2^(101A/200-3/2)` for `A>=200` in the deep strip.
Thus even its exact norm is too large for the particular upper bound
`Qall<=1+D||Mf0||2`. This is a failure of that norm-to-point estimate,
not a lower bound on `Qall` or a failure of every signed coefficient
method. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/conditioned_syracuse_test|fixed-sum
support test]] likewise rejects a direct import of fine-scale mixing
after length conditioning, without refuting the source's original law.
Neither change of representation supplies the open arithmetic estimate.

## Unit precision and adaptive packets share the full-carry addresses

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/return_precision|return-precision
argument]] distinguishes an error alphabet from its multiplicities.
[[theory/g0_cycles/L900_crossing_return_precision_tail/_index|L900]]
proves that, on the original crossing law at `(A,K)=(24n,14n)`,
`E[2^r]>=7*2^(A/2)/(48A)`. Return probabilities alone therefore
cannot pay the exponential cost of the proposed unobserved return edge.
The claim does not lower-bound overlap conditioned on an actual location.

The two-sided unit construction uses
`X=3^(K-j)S(u) mod D`, `Y=-2^m S(v) mod D` at its full
length-`m` cut. On a crossing word the left block is `0u1`, so
these are twice the divided-carry crossing addresses. Its exact common
affine maps include every offset. Under `5(W-1)<D`, forward and
backward observations of the same word force `2^t3^h` to divide
the initial difference; `h` is the actual past weight. No independence
after survival conditioning follows. These are precisely the full-carry
coordinates in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/mixed_capacity|mixed-capacity
endpoint]], so the folds and initial coarse cells agree when the same
cut and width are used.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/adaptive_radix_packets|adaptive
construction]] refines a class `C=I intersect (r mod q)` using the
original weight `omega=lambda Dq f(C)g(C)/W`. A block selects among
`B_e=2^e3^(b-e)` locally, preserving all children of the selected
partition and every equal-address pair. Its exact active weight is

\[
 \mathcal W'=\sum_C\omega_C\min_e m_e(C)
       \le\min_e\sum_C\omega_Cm_e(C).
\]

For one digit, `Wcal'=(U2+U3-V)/2`, with
`V=sum_C omega_C |m2(C)-m3(C)|`. The credit over a common choice
is `(V-|U2-U3|)/2`. This is a usable local identity on paired
conditional laws, rather than a norm of either margin alone.

If the construction proceeds with generic representative labels until
each branch first has `q>=W`, it preserves
`Qatom<=Wcal_terminal<=3^b Qatom`. The lower inequality is the
one used by its consumer, so a bound on the complete terminal weight
pays no additional `3^b`. Frozen classes remain in every later weight.
All exceptions retain their later multipliers. The simplified prefix
and suffix fold formulas are available only for `t<=m` and
`h<=K-j`; beyond these ranges generic residue labels must retain
the extra carry terms. This full terminal construction and the fixed
`q_star` endpoint of mixed_capacity are alternative stopping rules.
Variable local precisions do not automatically satisfy that page's
fixed-precision budget.

Two exact tests decide the automatic contraction proposals. At
`(40,23)`, starting precision 24, every common four-digit plan grows
by at least `24/23`, while local choices separate all pairs. At
`(48,28)` the complete local four-digit scores are
`62902,936,1152,0`, so local choice itself can grow by `16/13`.
Both cells lie in the positive deep strip but outside the stronger
`K/A>5/8` minimum fence. They refute unrestricted automatic suppliers;
they establish no sign or rate within that narrower fence.

The surviving interface is the original-mass variation or propagated
block-error budget. L893's bound with an unrestricted full right factor
does not control the conditional paired laws after arbitrary common
classes have been selected. L894's operator norm does not supply their
located variation either. These are the precise unproved joins between
the analytic estimates, adaptive choices and the explicit integer
consumer. The source theorem and the finite eventual zeros supply none
of them.

## Why this composition has not supplied the arithmetic estimate

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|folded-root
test in the main sketch]] decides the proposed small-loss cover on
the actual crossing product. At polynomial width its full root is
already norm-flat for the proposed source parameters. A cover that stops
on norm-flat packets therefore has no structured contribution and no
unclassified mass: its whole obligation is the located term `D Fflat`.
Improving (2) on this empty structured forest gives no count gain.
The elementary incidence lemmas remain valid, but this particular
source-cover supplier does not advance the closing estimate.

The failed alternatives are scoped as well.
[[theory/g0_cycles/L897_located_overlap_not_monotone/_index|L897]]
refutes nonpositive signed increments in the actual full mixture and
central fiber. [[theory/g0_cycles/L898_common_grid_shift_not_enough/_index|L898]]
refutes repair by one common grid origin at its stated finite cell.
[[theory/g0_cycles/L899_crossing_flux_scalar_obstruction/_index|L899]]
refutes a fixed real combination of the two crossing profiles. Exact
crossing transport retains more information, but its persistent nonclosing
coarse orbit shows that repeated returns at one scale need not separate
the addresses. None is a no-go theorem for every phase method.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|repetition
consumer]] already supplies an explicit threshold and an explicit even
repetition covering every original cycle cell, provided its total-count
estimate is proved. There is no separate finite remainder in that
implication. The unresolved link is the estimate itself, including every
located remainder and repeated word. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/mixed_capacity|mixed
precision endpoint]] supplies another conditional consumer, with its
stronger density fence and exact unresolved precision cost; it supplies
no block covariance bound. That construction doubles the crossing
addresses. It preserves equality modulo `D` but changes the coarse cells,
so its coarse quantities must be recomputed. Restating either terminal requirement as a
recurrence does not fill it. Further progress needs a new arithmetic
estimate with a complete consumer, or an independent exclusion argument.

The retained evidence reconstructs the actual balanced weights, coarse
laws and named integer witnesses. Positive trivial closures, translation
of `{1,2,4}` modulo five, and the negative `(11,7)` cycle remain explicit
controls. These finite checks support the stated interfaces and failures;
they do not prove an all-cell phase bound or promote their standing.
