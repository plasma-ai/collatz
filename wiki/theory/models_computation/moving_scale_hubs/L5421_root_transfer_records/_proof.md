---
name: theory/models_computation/moving_scale_hubs/L5421_root_transfer_records/_proof
title: "Quantified path-record consequences of selected-energy bounds: argument"
desc: "Exact argument, quantifiers, and limitations for the claim."
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# Quantified path-record consequences of selected-energy bounds: argument

***


## 1. Moving the root and retaining the box domain

Halve \(m\) to its odd part \(u\), and put \(b_m=(3u+1)/2\).
All earlier values are at most \(m\), while
\(b_m\equiv2\pmod3\) and \(b_m\le2m\). Thus
\(M(m)\ge4A>m\) implies that \(b_m\) reaches \(4A\).
A finite supremum of ordinary integer orbit values is attained; an infinite
supremum also supplies a finite crossing.

With \(X=(A-1)/2^{40}\ge64b_m\), the
[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|selected floor]]
gives, with an absolute \(c_2>0\) for sufficiently large \(A\),

\[
U(A)+U(2A)\ge
 c_2\frac{A^p}{b_m^p(\log A)^2}.                                \tag{1}
\]

Comparison with the assumed upper bound forces
\(b_m\ge c_3 A^{\delta/p}(\log A)^{-2/p}\).
Choose \(c_1<c_3/2\). For \(m\) below the theorem's threshold,
the inequality contradicts \(b_m\le2m\).
Since \(\delta/p<1\), these \(m\)'s are \(o(A)\);
both \(4A>m\) and \(X\ge64b_m\) hold uniformly eventually.

Every fixed \(m\) lies below the increasing threshold at arbitrarily
large controlled heights, proving boundedness. If all sufficiently large
dyadic heights are controlled, choose the least admissible dyadic \(A\)
at which the threshold exceeds \(m\). Then
\(A=m^{p/\delta+o(1)}\), proving the eventual record statement.
For cofinal heights alone, this last inversion gives records only along a
cofinal sequence of starting cutoffs, not an all-cutoff polynomial bound.

## 2. Conditional tail, unit-pair and distance consequences

Write \(\alpha=\log_3 4\). If an estimate gives
\(U(A)=O(A^\alpha\log A)\), comparison in (1) yields

\[
b_m\ge c_4 A^\kappa(\log A)^{-96/41},\qquad
\kappa=1-\frac{32\alpha}{41}>0.
\]

Inverting this threshold gives, for every \(\eta>0\), the eventual
bound \(M(m)<m^{\gamma+\eta}\), where

\[
\gamma=\frac{41}{41-32\alpha},\qquad 66<\gamma<67.
\]

The exact comparisons
\(3^{2665}<2^{4224}\) and \(2^{4288}<3^{2706}\) check the range.
The open
[[theory/models_computation/moving_scale_hubs/L5415_actual_weighted_entrance_tail/_index|weighted-tail criterion]]
would give this hypothesis by summing its tails; it is not being assumed
as a proved premise.

The
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|direct unit-pair floor]]
has the same \(b_m^{-p}\) dependence, so
\(J(A)=O(A^{81/64})\) would give exponent \(82+\eta\).
For the
[[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|distance floor]],
take \(w\) to be the odd part of \(b_m\). Then \(w\le2m\);
its initial halving segment cannot contain a large crossing. Since
\(R_0<2^{17}w\) and \(\delta_0\ge1/R_0\), that floor has uniform
lower order

\[
\frac{A^p}{w^{p+1}(\log A)^2}
\]

in its stated box domain. Thus \(Z(A)=O(A^{p-\delta})\) would give
record exponent \((p+1)/\delta+\eta\). At \(\delta=1/128\),
this is \(292+\eta\). These are consequences, not prerequisites.

## 3. Little-o upper bounds and strict floor slack

Suppose, along an unbounded set of dyadic heights,

\[
Q(A)=\frac{(V_A+V_{2A})(\log A)^2}{A^{2\theta}}\longrightarrow0,
\qquad \theta=41/64.
\]

By the
[[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_index|subcritical diagonal bound]],
the same normalization of \(U(A)+U(2A)\) tends to zero.
Use instead the boxed exponent
\(\theta'=20993/32768\) from
[[theory/models_computation/moving_scale_hubs/L5417_boxed_floor_slack/_index|the strict certificate perturbation]]
in the identical selected inverse construction.
Comparison with an eventual upper bound
\(A^{2\theta}/(\log A)^2\) on those heights forces

\[
b_m\ge c_5 A^{1-\theta/\theta'}.
\]

Hence \(Q\) gives a cofinal record bound with exponent
\(\theta'/(\theta'-\theta)=20993\).
Without a strict uniform boxed exponent increase, a logarithmic saving
alone need not yield a power saving in the starting cutoff.

## 4. Persistence filters and inherited events

For \(\lambda>0\), let \(U_\lambda(A)\) retain only upper labels
\(a\) with \(M(a)\ge A^{1+\lambda}\).
To apply (1) simultaneously at \(A\) and \(2A\), a sufficient root
crossing is

\[
M(b_m)\ge Y_A=\max(4A,(2A)^{1+\lambda}).
\]

Both relevant upper labels occur before or at that crossing, so their
futures meet their respective thresholds. An adjacent power saving
\(\delta\) for \(U_\lambda\) therefore gives record exponent
\((1+\lambda)p/\delta+\eta\), not \(p/\delta+\eta\).
For a general prescribed threshold \(F(A)\), the resulting record bound
depends on \(F\); a superpolynomial \(F\) gives no polynomial conclusion
by this argument alone.

Maximum events have the correct backward inheritance: if \(b\) reaches
\(Y>X\), every boxed predecessor of \(b\) below \(X\) lies in
\(\{n\le X:M(n)\ge Y\}\). Thus a bound of order
\(X^{\theta-\varepsilon}\), \(0<\varepsilon<\theta\), on this set
excludes \(b\) below a small constant times \(X^{\varepsilon/\theta}\),
provided \(X\ge64b\). Whole-target exclusion needs cofinal \(X\), not
one isolated pair \((X,Y)\).

The event that the entire future minimum exceeds \(K\) is not structurally
backward-inherited. On the \(5x+1\) control,
\(5\to13\), and
\(13,33,83,208,104,52,26,13\) is a cycle with minimum \(13\).
For \(K=5\), the root satisfies the event and its predecessor does not.
This refutes a map-independent inheritance argument, not a claim of
quinary divergence or an actual ternary counterexample.

An implication from an upper estimate to polynomial records is no converse,
no impossibility theorem for arithmetic counting, and no reason by itself
to stop pursuing that upper estimate. The finite first tests also do not
certify asymptotics: with \(b_m\ge2\), (1)'s original box domain is
empty at dyadic \(A\le2^{47}\). Inferring an exact later threshold from
the power of \(A\) alone would discard constants and logarithms.
