---
name: theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_proof
desc: |
  Reverse the free and stopped transitions of the count difference.
  Recover the law of two mark vectors from scalar covariances, then
  use nested projections for uniformity over the block sizes.
tags: []
sources: []
created: 2026-12-20T04:58:39Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_proof

***

For [[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|the joint law in L14136]]
we use the two-sample limit and Brownian reversal in
`paper/parts/p02_two_starts/erased_digits.tex`. Local labels below
refer to that file. Put $\theta=\log_2 3$.

## 1. The scalar loss

The union of the defect sets of a finite vector is finite.
Thus `landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
applies to the vector, or to an injective bounded real encoding
of its countable range. It gives a probability law $\mu$ in total
variation. The same result for $f,f^2$ gives $\operatorname{Var}f(x)\to V$.
Exchanging $2^n$ for zero in the sample costs at most $2^{-n}$
in total variation.

Let $P_E f$ be the conditional mean given the digits outside
$E_n$. Given these digits the two starts are independent with
the same law. Consequently, as in `lem_erasure_monotone`,
$$
 \operatorname{Cov}(f(x),f(x'))=\operatorname{Var}(P_E f),\qquad
 \tfrac12\mathbb E|f(x)-f(x')|^2
      =\operatorname{Var}f(x)-\operatorname{Var}(P_E f).
$$
The projection variance decreases when more bits are erased.

First take a nonempty list ending below one. Merge touching
and overlapping intervals. This preserves $E_n$ and $U$ since
$0<\gamma<1$. Run a process $Y$ from zero, using independent
Brownian increments on successive intervals cut out by the
endpoints of $U$. It runs freely on $U$. Elsewhere stop at the
first zero until the next free interval, including an immediate
stop if the initial value is zero. The hypotheses of
`prop_two_sample_limit` now hold for this fixed union, the
uniform cube and the bounded mark. It gives
$$
 \tfrac12\mathbb E|f(x)-f(x')|^2\longrightarrow V\Pr(Y_1\ne0).
$$

Choose $\delta>0$ in this comparison
with every right endpoint below $1-2\delta$. In shortcut time
$t$ the first $\lfloor an\rfloor$ parities are unchanged by
refreshing $[a,b)$. At the central multiplier $2^{-\gamma t}$
the effect on the scaled argument is exponentially small once
$\gamma t$ exceeds $bn$ by a fixed fraction of $n$. These
boundaries give $(\gamma a,b)$ in time $\gamma t/n$. The proof
in `lem_rounded_terminal_mark`, `lem_low_degree_expansion`
and `lem_shared_words` expands the
transition indicators while keeping the final mark. At fixed
grids and omitted strips the selected words have total length
$O(m^{-1/4}n)$ for $m$ cells per interval. Thus the positive
margins from the strips suffice for `lem_sparse_input_words`
at large fixed $m$. Its second case with empty sign applies
conditionally on the retained digits to each refreshed copy.
Its first case supplies the common words conditional on the
high bin. See `eng_separation` (a),(b), `eng_subspace_theorem`
and the proof of separation following `rem_subspace_theorem_form` in
`paper/parts/p07_machinery/separation_lemmas.tex`. The number
of selected words is fixed as $n$ grows. The forms are coordinate
forms with one replaced by a fixed combination having nonzero
coefficient there, so independence holds at each place.

For centered counts $j_1,j_2$ of odd departures, scale the
difference by $z=\sqrt{2\gamma/n}(j_1-j_2)$. Independent fair
words of length $l$ add variance $\gamma l/n$ by the binomial
law. The scaled increment is asymptotically Gaussian by the
central limit theorem. On a common word the initial intercept
is zero, so `lem_stopped_brownian_pair` gives the stopped transition for
each positive limiting duration. At the even time $t_*$ nearest
$(1-\delta)n/\gamma$ the two final marks use the same real
argument. On bounded scaled grids their lower log height is
$b=n-\gamma t_*+\theta\min(j_1,j_2)\sim\delta n$ and
$|j_1-j_2|=O(\sqrt b)$. Thus `prop_two_marks_one_argument`
gives terminal loss $V(2\Phi(|z|/\sqrt\delta)-1)+o(1)$, with
$\Phi$ the standard normal distribution function. This includes
the final shared duration $\delta$ by Brownian reflection.
The comparison takes $n\to\infty$ before increasing $m$ and
then removes the grid and strip errors.

## 2. Reverse the intervals

To see `lem_kernel_duality`, use $|Y|$. Its free intervals
now reflect and its stopped intervals absorb. Test the endpoint
against $H(u,v)=1_{\{u\ge v\}}$ for $u\ge0$, $v>0$, and put
$H(u,\partial)=1$ at a cemetery state. Over duration $t>0$ the
forward expectations from $u$ under reflection and absorption
are respectively
$$
 \Phi((u-v)/\sqrt t)+\Phi((-u-v)/\sqrt t),\qquad
 \Phi((u-v)/\sqrt t)-\Phi((-u-v)/\sqrt t).
$$
Starting at $v$, integrating the reflected Gaussian density
over $[0,u]$ gives the second expression. Integrating the killed
density there and adding the death probability $2\Phi(-v/\sqrt t)$
gives the first. These are the reflection formulas proved in
`lem_reflection_zeros` in
`paper/parts/p07_machinery/probability_and_analysis.tex`.

Compose in reverse order, keeping death permanent. Since
$Y_0=0$, the only reverse endpoint counted by $H(0,\cdot)$
is death. Thus $\Pr(|Y_1|\ge v)$ is the probability that
$v+W_s$ hits zero while $1-s\in U$. The finitely many positive
endpoints have no Brownian zero almost surely. On each interval
the maximum and minimum have no atom at zero by reflection.
Hence as $v\downarrow0$ the hit indicators converge almost
surely to those for level zero. Taking complements gives
$\Pr(Y_1=0)=\Psi(E)$, so the covariance tends to $V\Psi(E)$.

For one interval ending below one, Lévy's last-zero law in
`lem_reflection_zeros` (ii) gives the probability that the last
zero by $1-\gamma a$ occurs before $1-b$. This is
$(2/\pi)\arcsin\sqrt{(1-b)/(1-\gamma a)}$. If $[a,1)$ occurs,
immediate recurrence makes $\Psi(E)=0$. The projection variance
is bounded above by that for $[a,1-\epsilon)$ whenever
$0<\epsilon<1-a$. Its limiting upper bound tends to zero with
$\epsilon$. For the empty list $x'=x$ and $\Psi(E)=1$.
This proves `thm_erased_digits` (1) for all the stated unions.

## 3. The joint law and the block profile

For each vector value $s$ let $g_s$ indicate that value on the
positive integers and extend by zero. Apply the covariance
formula to the marks $g_s,g_t,g_s+g_t$. Exchangeability makes
the two cross terms equal. With $w=\Psi(E)$ this gives
$$
 \mathbb E[g_s(x)g_t(x')]
    \longrightarrow w\,\mathbf 1_{\{s=t\}}\mu(s)+(1-w)\mu(s)\mu(t).
$$
Zero inputs cost at most $2^{1-n}$. On any finite square
sum these atom estimates. Off it the two marginal tails bound
the error for each law, and they can be made arbitrarily small
by the convergence in §1. This proves the total variation
assertion of `erased_digits_joint_law` in this case.

For $0<u<1$ take $E=[0,1-u)$. Retaining
$n-\lfloor(1-u)n\rfloor=\lceil un\rceil$ high bits makes
$P_E f$ the mean on the corresponding consecutive block. Hence
$\mathcal V_n(\lceil un\rceil)\to V(2/\pi)\arcsin\sqrt u$.
The endpoints give zero and $\operatorname{Var}f(x)$ respectively.
By nested conditioning $\mathcal V_n(j)$ increases weakly in $j$.
For any sequence $j/n\to u$ squeeze between fixed proportions
on either side, using the exact endpoints when needed. Continuity
gives the same limit. A subsequence violating uniform convergence
would have a further subsequence with $j/n$ convergent, which
this excludes.
