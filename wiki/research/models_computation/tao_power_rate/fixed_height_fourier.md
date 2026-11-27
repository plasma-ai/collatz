---
name: research/models_computation/tao_power_rate/fixed_height_fourier
title: Fixed-height Fourier decay and the global staircase gap
desc: "Exact composition windows retain the mixing target; polynomially probable overlapping long triangles rule out a local exponential overlap charge."
tags: []
sources: []
created: 2026-10-24T23:46:32Z
updated: 2026-10-25T02:14:24Z
---

# Fixed-height Fourier decay and the global staircase gap

***

The target is a positive power bound for the upper logarithmic density of
odd starts whose Syracuse minimum exceeds K. It remains open. The
[[theory/models_computation/tao_power_rate/L1178_fixed_height_fourier_window/_index|fixed-height equivalence]]
reduces the required joint Fourier estimate (H) to a uniform primitive
Fourier bound on some composition window $s_0n\leq h\leq Rn$, where
$1<s_0<2<R$. The
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|conditional density theorem]]
then supplies the power rate. This reformulation is equivalent to (H)
as an existence-of-positive-rate statement; it is not an established
weakening of the density target.

## The exact fiber and marked majorant

Let $e_i=h-A_{n-i}$ for $0\leq i<n$. Then $e_0=0$ and the remaining
heights form a uniform subset of $\{1,\ldots,h-1\}$. The correct
numerator-frequency formula is

$$e(\xi X_n/3^n)=\prod_{i=0}^{n-1}e(u2^{e_i}/3^{i+1}),\qquad
 u=\xi2^{-h}\pmod{3^n}.$$

The frequency relabeling is essential for individual coefficients and is
permitted for their full supremum. For Tao's pair coordinates the exact
dictionary is $i=n-2j+1$, $e=h+1-l$. Thus the paired process lies on
ranks spaced by two. Black triangles have upper edge of slope
$\sigma=\log_2 3$ in these coordinates.

Conditioning on the pair sums leaves independent uniform internal splits,
also after fixing total height. Only pairs of sum three are used in the
elementary cosine contraction. With

$$W=\sum_j\boldsymbol1_{b_j=3}
       \boldsymbol1_{|\theta(j,B_j)|>\epsilon},$$

one therefore has

$$|f_{n,h}(\xi)|\leq\mathbb E_{n,h}e^{-\epsilon^3W}.$$

For odd n condition also on the last unpaired letter. This is the
conditional factor argument underlying the
[[../library/tao_2019_almost_all_orbits/proposition_7_3|source positive majorant]],
not an assertion that its unconditioned polynomial bound applies to every
fiber. Counting all white points would be false: a pair of sum two is
deterministic even when its point is white.

## Local slopes and predictable marking

For any compact window $1<s_0\leq h/n\leq R$, condition independent
geometric letters with parameter $p=n/h$ on total h. This gives exactly
the uniform fiber law. For fixed $s'<s_0$, the chance that an ell-letter
block has average below $s'$ is at most $e^{-c\ell}$, uniformly in the
window. Given a bad-block fraction rho, choose ell sufficiently large.
Partitioning sliding blocks into ell disjoint-block classes, applying
binomial Chernoff in each, and then conditioning on h yields an
exponentially small probability of a bad-block fraction exceeding rho.
The conditioning probability is at least $n/[h(h+1)]$ by the binomial
mode argument in L1178's proof. Only a polynomial is lost.

There is also a marking repair that retains predictability. Under the
tilted iid law set

$$I_j=\boldsymbol1_{|\theta(j,B_{j-1}+3)|>\epsilon},\quad
 U=\sum_jI_j,\quad W=\sum_jI_j\boldsymbol1_{b_j=3}.$$

The mark probability is $p_3=2p^2(1-p)>0$. For $\lambda>0$ let
$c_p=-\log(1-p_3(1-e^{-\lambda}))$. Conditional expectation before
pair j shows that
$\exp(-\lambda W+c_pU)$ has mean one. Hence

$$\Pr(U\geq un,\ W\leq wn)\leq e^{-(c_pu-\lambda w)n}.$$

Conditioning on the exact height again costs only a polynomial. This can
turn a lower bound for predictable white opportunities into a marked
lower bound. It does not prove that there are linearly many opportunities.
The opportunity path $(j,B_{j-1}+3)$ differs from the realized pair path.

## The local overlap route fails

If two points of a triangle of rank width V are t ranks apart and their
height rise is at least $s't$, then $t\leq\sigma V/s'$. This useful
single-triangle bound does not control a chain of overlapping triangles.
Separation also gives no deterministic white-mark charge: a path may jump
across a white region, or cross it only at unmarked points.

The stronger proposed repair charged every overlap of o columns an
exponential probability cost. It is false by
[[theory/models_computation/tao_power_rate/L1179_polynomial_overlap_entry/_index|the actual central-fiber successor family]].
At one frequency two deep black triangles overlap in a positive fraction
of the conductor, yet the event of reaching the second has probability
comparable to $n^{-1/2}$. Imposing typical local slopes preserves this
order. This is a path-measure counterexample, not merely an average over
frequencies or a model with incompatible frequency digits.

The two depths nevertheless sum to $\sigma n-O(1)$, so the construction
does not refute the full staircase estimate. It identifies the double
count in assigning fresh information to each overlap: an inexpensive
overlap can still fit inside the original total conductor budget.

## Exact remaining input and next test

A sufficient global input is the following. For some window
$1<s'<s_0<2<R$, constants $w,\rho,c>0$, and a fixed block length
large enough for the local-slope estimate, require uniformly in primitive
frequency and height in the window

$$\Pr_{n,h}(W\leq wn\text{ and at most a }\rho\text{ fraction of
 blocks have average below }s')\leq Ce^{-cn}.$$

Removing the bad-block event, applying the marked majorant, and then L1178
and L1150 gives the target. This input is open. An exponential lower tail
for U is an alternative sufficient input by predictable marking.

Equivalently for the positive majorant, a useful estimate would lower-bound
the whole-fiber variational quantity

$$-\log\mathbb E_{n,h}e^{-\lambda W}
 =\inf_Q\{D_{\rm KL}(Q\Vert\operatorname{UnifComp}(n,h))
                  +\lambda\mathbb E_Q W\}$$

by a positive multiple of n. The identity follows by tilting the uniform
law by $e^{-\lambda W}$ and nonnegativity of relative entropy. It is not
a proved lower bound. Conditioning on the local successor event in L1179
costs only $O(\log n)$ relative entropy; the remainder of that path must
supply any linear cost.

The [[research/models_computation/tao_power_rate/overlap_continuation|exact continuation after two long entries]]
retains a central tail and an exponentially growing quotient core after
$\sigma n-O(1)$ depth has been spent. Its finite later-white counts do
not supply the required uniform tail estimate. The
[[research/models_computation/tao_power_rate/quotient_core_bounds|endpoint-preserving restart]]
narrows this conditional complex question to a single-height band, with
finite integer certificates but no uniform rate. A separate
[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/_index|inside-shadow return family]]
defeats local white-fraction contraction, so a positive argument must
control the entire compatible chain. The
[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|fixed-entry budget]]
does not make its bounds uniform when the number of continuations grows.
A weighted global budget or the
[[theory/models_computation/tao_power_rate/L1177_composition_window_balance/recursion|actual complex Pascal recurrence]]
may supply a replacement. Neither has a positive rate here. Negation
preserves the construction and its probability. Base five lacks the
inequality $2>\log_2 5$ needed for this slope mechanism. Positive-integer
orbit information enters later through L1150, not through these word laws.
