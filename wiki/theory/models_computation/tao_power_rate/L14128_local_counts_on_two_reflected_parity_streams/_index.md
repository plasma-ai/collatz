---
name: theory/models_computation/tao_power_rate/L14128_local_counts_on_two_reflected_parity_streams
desc: |
  Count both parity words locally at an early fixed date.
  The two-sided interval estimate allows a separate choice
  of starting intercept for each low ternary residue.
tags: []
sources: []
id: L14128
statement: |
  Assume the finite-place rational Subspace Theorem. Fix
  0<u<v<1/2 and ud<t<=vd. On the two parity streams from
  (d,A) in L14123 with arbitrary positive A, prescribe both
  final words of length a=o(t). The joint probability of
  these words and any exact pair of odd counts equals 4^(-a)
  times the product of two normal densities of variance t/4
  at the centered counts before the words, up to o(4^(-a)/t).
  For the difference alone use variance t/2 and error
  o(4^(-a)/sqrt(t)). Under the size assumption of L14127
  its interval deficit bound holds with absolute error and
  the supremum over all allowed starts inside the trit sum.
  The individual residue estimate includes a gap correction.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13786, L13794, L14102, L14123, L14124, L14127]
created: 2026-12-19T19:42:55Z
updated: 2026-12-19T19:48:06Z
---

# theory/models_computation/tao_power_rate/L14128_local_counts_on_two_reflected_parity_streams

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14128_local_counts_on_two_reflected_parity_streams/_proof|_proof]]: Separate the terminal runs and count the candidates still
distinct halfway through. Use both invariant labels in the
predicted lower bounds.

***

**At a specified early date the two counts have local normal
laws even with the last two words prescribed.** The effect of
each word on its count must be retained.

## Statement

Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Take $T(2n)=n$, $T(2n+1)=3n+2$ and write $J_t$ for the number
of odd departures in $t$ steps. Fix $0<u<v<1/2$. For $d\to\infty$
take $ud<t\le vd$, an arbitrary positive integer $A$, a uniform
integer $1\le Y\le2^t$ and $X=A+3^d(2^t-Y)$. Denote the departure
words through $t$ by $e,b$ respectively for $X,Y$. They give
the reflected process from $(d,A)$ of [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|L14123]].

For any two words $U,V$ of length $a=o(t)$ let $E$ specify that
$e$ ends in $U$ and $b$ ends in $V$. Put $n=t-a$ and
$$
 h_t(x)=\sqrt{2/(\pi t)}\exp(-2x^2/t),\qquad
 g_t(x)=\exp(-x^2/t)/\sqrt{\pi t}.
$$
Uniformly in these data and integers $i,j,k$,
$$
 \begin{aligned}
 \Pr(E,J_n(X)=i,J_n(Y)=j)
     &=4^{-a}\big(h_t(i-n/2)h_t(j-n/2)+o(1/t)\big),\\
 \Pr(E,J_n(X)-J_n(Y)=k)
     &=4^{-a}\big(g_t(k)+o(1/\sqrt t)\big).
 \end{aligned}
$$
For counts at $t$ subtract the numbers of ones in the respective
words before using these formulas. Given central counts at $n$,
within any fixed multiple of $\sqrt n$ of their means, the next
pair has probability $(1+o(1))4^{-a}$ for every choice of words.
Given equality of counts at $t$ this last estimate holds uniformly
over the words exactly for $a=o(\sqrt t)$. See proof §6.

## Real intervals and individual ternary classes

Use the notation of [[theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts/_index|L14127 (1)]]. A cut $C_t$ has equal counts
at $t$ and $b_t=1$. Let $A_t$ be the intercept of the reflected
process and $p$ the ordinary density of starts reaching one.
Write $M_{A,t,z}(I)$ for the joint probability of a cut, $A_t$
missing one, $A_t\equiv z\bmod3^m$ and $A_t/3^d\in I$.

Restrict to $1\le A\le3^d2^{a_d}$ for any given $a_d=o(d)$,
$a_d\ge0$. For $B>0$ fixed, $d^{-B}\le w\le1$ and $0\le m=o(d)$,
$$
 \sum_{z\bmod3^m}\sup_A\sup_{|I|\le w}
     \left|M_{A,t,z}(I)-\frac{(1-p)\lambda_m(z)}{2\sqrt{\pi t}}
                          \int_I\psi\right|=o(w/\sqrt t).
$$
Here $\lambda_m$ is the geometric gap law modulo $3^m$ and
$\psi$ the real offset density after a final one. Proof §7
retains one prescribed first-row word even for the miss test.
Proof §8 gives the individual error $o(\lambda_m(z)w/\sqrt t)$
after weighting the gap law by $\exp(-(m-H_m/2)^2/t)$, where
$H_m$ is the total of the first $m$ gaps. For $m=o(\sqrt t)$
one can omit this weight uniformly on the support. At
$m=O(\sqrt t)$ the weighted probability is still comparable to
$\lambda_m(z)$. Thus on intervals with $\int_I\psi\gg w$ the
conditional hit probability tends to $p$ even at one specified
unit residue in this latter range.

## Scope and inputs

Paper proof at author standing on the stated inputs. The count
estimates use the joint weak limit of L14123, proof §2 from
[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102 (1)]], the meeting estimate [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]], and the sparse
approximation in [[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]] and [[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_index|L14124]]. The interval application
uses the bounded density in [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]] and adapts the predicted
lower estimate of L14127 to both invariant labels.

The formulas do not determine $p$. Their additive errors need
not be small relative to the main terms far from central counts.
A prescribed pair of initial words on the original inputs can
even be impossible.

## How to verify

Check which frequencies involve a terminal run in §2. In §§3
to 5 retain the actual joint law of the earlier indicators.
The averaged parameter is an internal boundary, never the
observation date. In §§7 and 8 keep the probability of every
prescribed first word on both the main term and the error.

## Roadmap

- [ ] Obtain relative estimates for prescribed counts outside
  the central range.
