---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/full_pair_cover
desc: |
  A conditional inverse-theorem cover of every central cross pair keeps
  both translated integer grids after actual conductor folding. It states the
  full extraction recurrence, terminal-width loss and located flat
  charge. At polynomial width the large actual central inputs stop
  at their whole norm-flat root, as the direct folded gain proves.
tags: []
sources: []
created: 2026-10-21T00:11:47Z
updated: 2026-10-21T00:11:47Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/full_pair_cover

***

This is a conditional supplier for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|central
flattening sketch]]. The elementary covering and scale arguments are
author-recorded by Plasma AI. The use of
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin
Theorem 2.1]] is conditional on its stated conclusion with fixed
parameters; the primary statement and definitions have been inspected,
but its proof is unverified here. No source decay, favorable incidence
mean or charge for the norm-flat remainder is assumed to be proved.

The point of a full cover is that one norm-heavy source rectangle
does not account for all pairs. Repetitions and all singleton remainders
must remain in the count. The construction below does this, while
exposing the exact missing inputs to a closing estimate.

For the actual central input at polynomial width, the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain|folded
gain and necessary source-parameter bound]] give a more specific
disposition: with `delta=1/400` and
`A>=max(1024,2b(ell0+1))`, the stopping rule below declares
the entire root norm-flat. There are no structured packets in that
construction, and its located flat charge is the whole root charge.
The general cover and recurrence below remain a conditional
metatheorem, not a useful reduction of that charge on these inputs.

## Actual factors, a coarse grid and the global conductor

Take an even central cell `A=2a>=32`, `j=floor(K/2)`, in

\[
 4/7<K/A<\log_3 2,\qquad D=2^A-3^K\ge2^{A-1}.
\]

Set `alpha=3^(K-j)`, `beta=2^a`, and retain the original words
as labels of the residue sets

\[
 F=\{\alpha T(u)\bmod D\},\qquad
 G=\{-\beta T(v)\bmod D\},\qquad 0\le f,g<D.          \tag{1}
\]

Here `T(u)=2S(u)-3(2^a-3^j)`, with the corresponding right
weight in `T(v)`. Both centered offsets and actual dilations occur
before reduction. The probability laws are uniform on `Nu,Nv`
distinct points. Indeed, both half densities are in `[1/2,2/3]`
by L889, so each half carry is less than `2^(3a/2)<D`, using
`(3/2)^4<2^3`. Distinct half carries cannot differ by a multiple
of `D`. Multiplication by `2alpha` or `2beta` is invertible
modulo the odd conductor, proving residue injectivity.

Literal closure is `f=g`. Forming (1) performs the actual folding
at `D`, before any padding. Retain its integer fold indices and
original word labels. Choose an integer `t>=1`, width
`w=2^t`, and source block length `b>=1`, with `B=2^b`. Put

\[
 m=b\left\lceil\frac{A+1-t}{b}\right\rceil,\qquad
 \ell=m/b,\qquad L_0=w2^m\ge2^{A+1}>2D,              \tag{2}
\]

where `t<=A` so that `m>0`. For nonempty subsets `U` of `F`
and `V` of `G`, form the probability laws

\[
 \mu_U=\operatorname{law}\left(\frac{\lfloor f/w\rfloor}{2^m}\right),
 \qquad
 \nu_V=\operatorname{law}\left(
       \frac{\lfloor((-g)\bmod L_0)/w\rfloor}{2^m}\right).
                                                               \tag{3}
\]

These are `2^(-m)` measures in `[0,1)`, and their source
convolution is on the circle, as in Theorem 2.1. Its wrapping is
intentional. Before coarsening, `f+((-g) mod L0)=0 mod L0`
is equivalent to `f=g`, since `|f-g|<D<L0`. This padding has
not changed the arithmetic conductor. The source norm is the counting
norm. Equation (3) coarsens the folded residue sets; it is neither
the unfolded carry convolution nor its exact quotient law. The
rounding carry is retained in the terminal incidence test below.

## Both source translations after the actual conductor folding

Let the source translations have integer grid coordinates
`tau_mu,tau_nu`; their physical displacements are
`d_mu=w*tau_mu`, `d_nu=w*tau_nu`. Source regular subsets
pull back to integer interval grids on the circle of length `L0`,
with mesh

\[
 n_s=wB^{\ell-s},\qquad 0\le s\le\ell.
\]

The first grid has offset `theta_f=-d_mu`. Reflecting the second
grid back to the actual `g` gives offset `theta_g=d_nu+1`.
The `+1` is required by reflection of integer half-open intervals:

\[
 -\bigl([x,x+n)\cap\mathbb Z\bigr)
       =[1-x-n,1-x)\cap\mathbb Z.                     \tag{4}
\]

\[
 \theta_f=-d_\mu,\qquad
 \theta_g=d_\nu+1.                                    \tag{5}
\]

All grids below are cyclic modulo the padded `L0`, only after
(1) has formed the actual residues modulo `D`. Folding
`alpha T(u)` or `-beta T(v)` directly modulo `L0` would be
a different problem. There is one incidence forest, not two copies
of each component. If one instead starts with the positive residue
`h=beta T(v) mod D`, one must keep both targets `f+h=0,D`
and the corresponding additional shifts `0,D`; that is a different
source coarsening and is not the convention in (3).

The translated regular subsets are sets of occupied coarse bins,
with all original residues and words in each selected bin retained.
The offsets in (5) vary from packet to packet and must remain labels
of its incidence calculation. A favorable translation of just one
grid is not a legal phase normalization.

## Exact full cover and its loss recurrence

Fix source parameters `q>1`, `delta>0`, `epsilon>0`, `b` and
a threshold `ell0` for which Theorem 2.1 has its stated conclusion.
Assume `ell>=ell0`. At a nonempty product `U x V`, there are
two cases.

- If `||mu_U*nu_V||q < 2^(-epsilon*m)||mu_U||q`, keep the
  entire product as a **norm-flat packet**, with the located charge
  defined below. It is not discarded.
- Otherwise the source gives translated regular bin sets `X,Y`
  with restricted norm at least `2^(-delta*m)` of `mu_U`, mass
  at least `2^(-delta*m)` for `nu_V`, and comparable bin weights
  within a factor two. Let `U_X,V_Y` be their full original residue
  preimages. Emit `U_X x V_Y` as a structured packet and continue
  with the two disjoint products
  `(U minus U_X) x V` and `U_X x (V minus V_Y)`.

Every emitted rectangle retains the two source shifts and the exact
physical intervals. The rectangles, including norm-flat packets,
partition every original cross pair once. Their weights are

\[
 \omega_{U,V}=\frac{|U||V|}{N_uN_v},\qquad
 \sum_{\rm packets}\omega_{U,V}=1.                    \tag{6}
\]

This statement covers repeated words as well as all singleton factors.

Here is a uniform bound on the size of an emitted structured packet.
Each original residue has probability `1/|U|`, and a bin contains
at most `w` distinct residues. Thus

\[
 \max\mu_U\le w/|U|,\qquad
 \|\mu_U\|_q^q\ge |U|^{1-q}.
\]

The restricted-norm conclusion therefore implies

\[
 x:=\frac{|U_X|}{|U|}\ge2^{-q\delta m}w^{1-q},\qquad
 y:=\frac{|V_Y|}{|V|}\ge2^{-\delta m},\qquad
 xy\ge\kappa:=2^{-(q+1)\delta m}w^{1-q}.              \tag{7}
\]

For example, the first inequality follows by bounding the restricted
`q`th power by `(max mu_U)^(q-1)*mu_U(X)`. This is the
coarse-bin correction to the uniform atom-scale extraction fraction.
It must not be omitted.

After a structured extraction, the two remaining probabilities are
`1-x` and `x(1-y)`, whose sum is `1-xy`. If `b_d` is the
total unclassified original pair mass after `d` simultaneous layers,

\[
 b_{d+1}\le(1-\kappa)b_d,\qquad
 b_d\le(1-\kappa)^d\le e^{-\kappa d}.                 \tag{8}
\]

A norm-flat packet leaves the unclassified pool with its full mass,
but still belongs to the final cover. Let `N0=Nu*Nv`. Since a
nonempty unclassified set has mass at least `1/N0`, the explicit
number of layers

\[
 d_* =\left\lceil\frac{\ln N_0+1}{\kappa}\right\rceil  \tag{9}
\]

suffices for an empty remainder. At most `N0` nonempty final packets
can occur, since each contains a distinct original pair. There is
no logarithmic-depth assertion: for `q=2`, `delta=1/400`, the
bound (9) is of order `w*2^(3m/400)*ln N0`.

If the construction is stopped earlier, its unclassified mass costs
at most `D*b_d` in `Qc`. To make that error at most `P<D`,
one needs `d>=kappa^(-1)*ln(D/P)` from this bound. A small
retained-norm extraction is not a zero-incidence certificate.

The number of packets is not itself a multiplicative loss when every
conditional packet has a proved bound: (6) is an exact convex sum.
Comparable weights cost at most a factor four for each final packet,
paid once when its two bin laws are compared with uniform bin laws.
It is not four per tree level. Any bound that depends on a packet's
own state must instead be averaged with its actual `omega`.

## Incidence along the two regular trees

For one structured packet, write `F_s,G_s` for its
occupied-cell counts on the two grids, `r_s,v_s` for their regular
child counts, and `R_s` for the number of intersecting occupied
cell pairs. Define

\[
 W_s=\frac{D R_s}{n_s F_s G_s}.                        \tag{10}
\]

Every cell of one child grid meets at most two cells of the other.
Every intersecting child pair has an intersecting parent pair.
Consequently

\[
 R_{s+1}\le2\min(r_s,v_s)R_s,\qquad
 W_{s+1}\le\frac{2B}{\max(r_s,v_s)}W_s.                \tag{11}
\]

The source's structural alternative is: either `v_s=1`, or
`r_s>=B^(1-delta)`. In the second case (11) is at most
`2B^delta W_s`. The first case needs an arithmetic estimate
which is not supplied by the source. A universal estimate on each
selected piece is unnecessary and can be defeated by selection.

Use the complete weighted forest instead. For structured component
`c`, let `lambda_c` be its exact original product weight from (6),
and put

\[
 \omega_{c,s}=\frac{\lambda_c D}{n_s F_{c,s}G_{c,s}},
 \qquad \mathcal W_s=\sum_c\omega_{c,s}R_{c,s}.
\]

Write `O_s` for the components with `v_(c,s)=1`. The required
**unproved aggregate incidence hypothesis**, with `Gamma_s,e_s>=0`, is

\[
 B\sum_{c\in O_s}\frac{\omega_{c,s}R_{c,s+1}}{r_{c,s}}
 \le\Gamma_s\sum_{c\in O_s}\omega_{c,s}R_{c,s}+e_s.   \tag{12}
\]

Together with the proved near-full case, it gives
`Wcal_(s+1)<=g_s Wcal_s+e_s`, where
`g_s=max(2B^delta,Gamma_s)`. Thus

\[
 \mathcal W_\ell\le\frac D{L_0}\prod_{s=0}^{\ell-1}g_s
       +\sum_{s=0}^{\ell-1}e_s\prod_{u=s+1}^{\ell-1}g_u.
                                                               \tag{12a}
\]

The root bound uses `sum_structured lambda_c<=1` and one
occupied root cell per factor. Zero-incidence components remain
zero under refinement. Formula (12) is a defined input for these
exact weights and both shifts, not a theorem proved here. There
is no assumed estimate for each component and no contradiction
to the source's structured alternative. A successful use needs one
choice of source rectangles and translations satisfying (12) and the
located remainder bound below together. Separate existence assertions
for incompatible covers would not suffice. The source supplies admissible
individual rectangles, not this simultaneous choice.

## The coarse terminal width cannot be suppressed

The terminal mesh is `n_ell=w`, not one. Comparable normalized
bin weights are at most `2/F_ell` and `2/G_ell`. A true
closing pair must belong to one of the intersecting terminal cell
pairs. Thus the conditional packet functional obeys

\[
 Q_{U_X,V_Y}\le\frac{4D R_\ell}{F_\ell G_\ell}
             =4w W_\ell.                             \tag{13}
\]

The factor four can be omitted for uniform bin weights. The factor
`w` cannot be omitted without an additional within-bin incidence
estimate. It is sharp for single-point restrictions: in the actual
`(6,3)` central fiber choose `u=010`, `v=101`. Then `f=g=12`,
`D=37`. With padding `L0=256`, the reflected source atom is
`244`; at `w=8` the first cell `[8,16)` intersects the
reflected source cell `-[240,248)=[9,17)` modulo 256 on the integers. There
is one occupied cell per factor and one overlap, so `W_ell=37/8`
but the conditional closing functional is `37`. The original
hypergeometric mixture retains this trivial closing word.

This terminal loss distinguishes coarse overlap from exact point
incidence. For an exponential width `w=2^t`, it spends `t`
binary exponents in (13), before any other charge.

There is a polynomial-width repair. Take `w=2^floor(log_2 A)`
in (2), so `2<=w<=A`. Under the unproved aggregate hypothesis
(12) with `Gamma_s<=B^delta` and `e_s=0`, put
`eta0=delta+1/b`. Equations (12a)-(13), averaged over all
structured components, give

\[
 Q_{\rm structured}\le4w\,2^{\eta_0m}
 \le4\,2^{\delta b+1}w^{1-\eta_0}2^{\eta_0A}.          \tag{14}
\]

The second inequality uses `m<=A+b-t`. For `b>=400` and
`delta=1/400`, this is at most

\[
 C A\,2^{A/200},\qquad C=4\,2^{\delta b+1}.           \tag{15}
\]

This is a conditional bound for the entire weighted structured part,
including the terminal width. The source application is valid once its
`ell0` is reached; the explicit sufficient range
`A>=max(32,2b(ell0+1))` ensures it for this polynomial width.
The numerical source values `b,epsilon,ell0` are not extracted
here, and (12) remains open. The constant in (15) is explicit in
`b`, not an unconditional supplied numerical constant.

## The norm-flat leaves have a located charge

For a norm-flat packet let `eta_(U,V)` denote the convolution of
the two coarse laws (3), in their original unshifted integer grid
coordinates modulo `2^m`. Set

\[
 \mathcal L=\{0,2^m-1\},\qquad
 P_{U,V}=\sum_{z\in\mathcal L}\eta_{U,V}(z).           \tag{16}
\]

If `f=g`, the unrounded padded sum is zero or `L0`. Its
coarse sum modulo `2^m` is zero or `2^m-1`, according to
the actual remainder carry. Therefore

\[
 Q_{U,V}\le D P_{U,V}
 < 2^{1/q'}D\,2^{-\epsilon m}\|\mu_U\|_q,             \tag{17}
\]

where the strict upper bound uses norm-flatness and Holder. Retaining
the literal within-bin addresses can give a better bound than (16),
but no such improvement is assumed. Formula (16) is an explicit
located remainder, with the carry and full-conductor targets included.

Define `Fflat=sum_flat omega_(U,V)*P_(U,V)`. Combining the entire
cover, a possibly unclassified remainder of mass `b_d`, and the
aggregate recurrence, with `Gamma_s<=B^delta`, would yield only
the conditional statement

\[
 Q_c\le C A2^{A/200}
    +4w\sum_s e_s\prod_{u>s}g_u
    +D F_{\rm flat}+D b_d.                            \tag{18}
\]

The generic norm bound in (17) does not make `D*Fflat` fit the
consumer. In particular an individual conditioned `mu_U` may be
a singleton; one cannot replace its norm by the root factor's norm.
Finishing the full cover removes `b_d` by (9), but does not remove
the norm-flat term. A bound for that term with its located addresses,
or an exact zero certificate for those leaves, is still required.

For a finite control, the whole `(6,3)`, `j=1` factors in (1)
are `F={11,12,31}`, `G={1,7,12}`. With padding 256, the
second source set is `{244,249,255}`. At `w=8`, the coarse
laws have squared norms `5/9` each; their circle convolution has
masses `(4,1,2,2)/9` at `(0,1,2,31)` and squared norm `25/81`.
This real norm gain coexists with the literal closing probability
`1/9`, and (16) charges `2/3`. The small grid does not invoke
the asymptotic source theorem. It checks the folded object and the
need to retain the norm-flat charge.

The protected-prefix estimate L892 concerns a different law: an
unfolded conditional carry convolution at an exponential width.
It does not establish norm-flatness of the folded laws (3), and
cannot silently be substituted in (17). A use of both interfaces
must prove that transfer or retain them as alternative suppliers.

The general covering outcome is consequently precise: all cross pairs can
be accounted for, with actual conductor folding, both shifts and complete losses;
polynomial coarsening pays only a polynomial terminal factor. The
remaining phase obligations are aggregate (12) on the structured forest and
the located charge `Fflat`, with the source constants still to be
made numerical if this general supplier is used. For the actual
large polynomial-width central input, only the full located charge
remains, by the root-flat result above. Neither arithmetic estimate follows
from Theorem 2.1, from the direct protected-prefix gain, or from an
unqualified assertion that the source retained most of the measure.

The covering algebra needs only uniform original weights and injective
integer residue supports. Another actual word product with those
properties can use the same construction with its own two dilations
and affine offsets, keeping its outer rotation/count multiplier outside
the weights `lambda_c`. This transfers the analytic interface, not
an arithmetic estimate of (12) or `Fflat`.
