---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain
desc: |
  The actual folded product already has explicit norm decay at polynomial
  width. A necessary upper bound on the inverse theorem's epsilon makes
  the small-loss source cover stop at its whole norm-flat root. A signed
  labelled kernel retains the two exact closing addresses.
tags: []
sources: []
created: 2026-10-21T01:19:07Z
updated: 2026-10-21T01:19:07Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/folded_root_gain

***

This is Plasma AI's author-recorded continuation of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/_index|conditional
flattening sketch]]. It settles which branch of the proposed
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/full_pair_cover|full
source cover]] occurs on its large central inputs. It does not bound
their literal closing count.

## The actual folded norm gain

Use `A=2a`, `j=floor(K/2)`, `D=2^A-3^K`,
`alpha=3^(K-j)` and the strip and deep-conductor hypotheses of
that cover. Form the actual residues

\[
 f(u)=\alpha T(u)\bmod D,\qquad
 g(v)=-2^aT(v)\bmod D,\qquad 0\le f,g<D.
\]

The centered offset is retained in each `T`. Put `w=2^t>=2`,
`M=2^m`, `L0=wM>2D`, `y=(-g) mod L0`. The source coordinates
are `floor(f/w)/M` and `floor(y/w)/M`, with circle convolution.
Only this second, padded circle wraps the coarsened convolution;
it does not replace reduction at `D`.

Let `U` be any nonempty collection of left words, including a
singleton, and keep all `Nv=binom(a,K-j)` right words. With
`J=floor(Smax/D)+1`,
[[theory/g0_cycles/L893_folded_conditional_coarse_gain/_index|L893 proves]]

\[
 \frac{\|\mu_U*\nu\|_q}{\|\mu_U\|_q}
 \le\left(\frac{2wJ}{N_v}\right)^{1/q'}
 <[6w(a+1)2^{-3A/40}]^{1/q'}.                         \tag{1}
\]

This follows by counting at most `J` labelled pairs at each physical
difference `f-g` and at most `2w` such differences at each coarse
circle output. It is a bound on the folded law itself. There is no
unproved transfer from an unfolded estimate, and no invocation of an
inverse theorem in its proof.

For `A>=1024`, `w<=A`, and the cover's block-aligned choice

\[
 m=b\left\lceil\frac{A+1-t}{b}\right\rceil,
 \qquad A\ge2b,
\]

equation (1) gives

\[
 \|\mu_U*\nu\|_q
 \le2^{-A/(20q')}\|\mu_U\|_q
 \le2^{-m/(30q')}\|\mu_U\|_q.                        \tag{2}
\]

All left prefixes and their exact word weights are included in this
statement. It does not allow the dense right factor to be replaced
by an arbitrary thin restriction.

## A necessary constraint on the source parameters

The inspected primary statement of
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin
Theorem 2.1, arXiv v3, Section 2, pages 19-21]] implies the following
necessary condition on any valid constants:

\[
             0<\delta<1\quad\Longrightarrow\quad
                    \epsilon\le\delta/q'.            \tag{3}
\]

Here `b` is the source's tree block length and `m=b ell`. To
prove (3), suppose instead that `epsilon*q'>delta` and choose
`delta<s<min(epsilon*q',1)`. At arbitrarily large allowed `m`,
let `mu` be a single atom and `nu` the uniform law on
`N=ceil(2^(sm))` distinct grid points. Such a set fits in the
`2^m`-point grid. For all sufficiently large `m`,

\[
 \|\mu*\nu\|_q=N^{-1/q'}\ge2^{-\epsilon m}
                        \|\mu\|_q.
\]

The source's selected first support is nonempty and remains one
point after translation. It therefore has branching one at every
level, strictly below `2^((1-delta)b)`. The structured alternative
forces branching one for the selected second support at every level
as well. At depth `m` this support is a singleton. But its mass
is `1/N<2^(-delta*m)`, contradicting the source's retained-mass
clause. This proves (3) directly from the statement; no source proof
step or additional theorem is used.

This is a necessary upper bound, not a formula supplying the theorem's
constants or sufficient values of them. The source card remains
claims-checked and proof-unverified.

## Consequence for the complete source cover

Take `delta=1/400`, as required by the cover's stated small-loss
consumer. Equations (2)-(3) show that its norm-heavy hypothesis is
false on the entire root for every valid source `epsilon`, once

\[
       A\ge\max(1024,\,2b(\ell_0+1)).                \tag{4}
\]

This range ensures `A>=2b` and the source's large-`ell` threshold
for `w=2^floor(log_2 A)`. More generally the conclusion holds
for any `delta<1/30` with the same range. It does not depend on
deliberately weakening a particular source constant.

Under the precise stopping rule in `full_pair_cover.md`, the complete
forest consists of the single root declared norm-flat. Thus

\[
 \sum_{\rm structured}\lambda_c=0,\qquad b_d=0,
 \qquad F_{\rm flat}=P_{F,G}.                         \tag{5}
\]

There are no source shifts, extracted structured rectangles or
one-child incidence means to estimate in this construction. Its
general loss recurrence is still correct, but on these inputs it
reduces to `Qc<=D P_(F,G)`. It has moved none of the located
root charge into the structured part.

The failing hypothesis is specifically the source's nonflattening
antecedent on this polynomial-width root. Neither the inverse theorem
nor its structured conclusion has been refuted. The argument does
not forbid a different normalization, a different localized measure,
or a construction that builds structured packets without this
antecedent. Each would need its own proof and losses. Pursuing numerical
source constants or source-grid choices in this particular cover
cannot repair (5).

## Exact addresses and a signed operator interface

Retain the source output and the sum of its two low remainders:

\[
 z=(\lfloor f/w\rfloor+\lfloor y/w\rfloor)\bmod M,
 \qquad r=(f\bmod w)+(y\bmod w)\in\{0,\ldots,2w-2\}.
\]

Let `K_U(z,r)` be their joint law on the original independent word
product. Then, exactly,

\[
 Q_U=D[K_U(0,0)+K_U(M-1,w)],\qquad
 P_{U,V}=\sum_r[K_U(0,r)+K_U(M-1,r)].                  \tag{6}
\]

Indeed `f=g` is equivalent to `wz+r=0 mod L0`, and the only
possibilities in the stated ranges are the two displayed addresses.
The address `(0,w)` is forbidden at the zero target even though
it lies in the same coarse output as `(0,0)`.

Each refined row `(z,r)` now fixes `f-g` modulo `L0`, hence
fixes it as an integer in `(-D,D)`. It has at most `J` labelled
preimages. The same Holder argument as L893 proves the stronger
refined operator bound

\[
 (\mathcal K_\theta h)(z,r)=\frac1{N_v}
       \sum_{u,v:(z(u,v),r(u,v))=(z,r)}h(u)\theta(u,v),
 \qquad
 \|\mathcal K_\theta h\|_q
       \le(J/N_v)^{1/q'}\|h\|_q,\quad |\theta|\le1.   \tag{7}
\]

The input norm is on original left-word labels. The phases may depend
on both original binary words, their fold indices and their exact
remainders. Thus (7) is available to a signed construction on the
same labelled product, not merely to its positive marginal. In
particular, for any signed test function `psi` on the joint rows,
Holder gives

\[
 |\langle\psi,\mathcal K_\theta h\rangle|
 \le(J/N_v)^{1/q'}\|h\|_q\|\psi\|_{q'}.               \tag{8}
\]

Equations (6)-(8) specify a consumable analytic input. Setting `h`
to the uniform left law and `psi` to the two-entry closing mask
does not yield the required small count. No contraction for that
signed projection is supplied, and no independent low-remainder
distribution may be inserted. The source forest's phase hypothesis
cannot simply be reused: by (5) it has no structured mass here.

## The explicitly offset crossing product

The counting argument also applies to the following different
specified product, without any assertion about selecting it by
rotation. For `A=2a`, put `j=floor(K/2)-1`, `k2=K-j`,
take tails of lengths `a-2,a` and weights `j,k2-1`, and use

\[
 C(u,v)=3^{k_2}S(u)+2^{a-1}S(v)+2^{a-2}3^{k_2-1}
                       =S(0u1v)/2.
\]

Set `f=(3^k2 S(u)+2^(a-2)3^(k2-1)) mod D` and
`g=-2^(a-1)S(v) mod D`. Now `f-g=C mod D`. The integer
`C` is injective on labelled pairs and lies in `[0,Smax/2]`.
Consequently the proof applies with
`J_cross=floor(Smax/(2D))+1<=J`. Its full right count is still
`binom(a,ceil(K/2))=Nv`, so (1)-(5) hold unchanged for every
left restriction of this product. The offset is retained throughout.

The exact kernel (6) and signed bounds (7)-(8) use these new `f,g`
when this product is used. A rotation-cover multiplier, if supplied
separately, stays outside its normalized product law. Repeated words
and singleton left restrictions have not been removed.

## Post-mortem and replacement under test

The proposed use of the inverse theorem was to leave an analytically
small flat charge and move the important arithmetic into a structured
forest. The actual folded gain defeats that premise: the entire law
belongs to the flat charge, even after arbitrary left conditioning.
The inference from relative norm decay to negligible located mass was
the missing step, and is not furnished by extracting source structure.

The direct gain replaces the source as an unconditional analytic
input. A different address mechanism is still needed to use it.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/rotation_band_filter|rotation-band
filter]] tests one such mechanism: literal binary rotations eject every
nonzero small residual after logarithmically many steps, with an exact
signed parity recurrence. Its tempting one-half retention bound fails
on a retained actual central example. The deterministic filter and
complete recurrence survive, but no count contraction follows yet.

The supported route choice is to stop spending on the structured
branch of this small-loss cover and work with the joint labelled
addresses, or supply a genuinely different localized packet
construction. Neither (7) nor the rotation identity is presented as
a renamed proof of the remaining signed estimate. L526 stays open.
