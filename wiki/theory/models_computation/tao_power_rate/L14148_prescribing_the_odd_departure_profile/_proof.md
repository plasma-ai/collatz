---
name: theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_proof
desc: |
  Smooth the profile and sample distinct words from the window
  law. Bound conditional entropy on a suffix to obtain the
  converse and the sharp cap.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_proof

***

For [[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
we use the single-time case of `ph_window_laws` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
This gives the marginal assertion of `ph_profiles`.
Write $f(p)=H_2(p)-\theta p$. It is strictly concave, vanishes
at zero and $p_*$, is positive between them and negative above
$p_*$. In particular $\theta p_*=H_2(p_*)<1$. At exponent
$s=0$ in `ph_strict_arrival` the cap is therefore $p_*$ and
the earlier height test is exactly $T^ix>y$.

## The input for interior profiles

For a fixed closed interval $J\subset(0,p_*)$ and $\epsilon>0$,
take $b_i\in J$ summing to the integer $n$. Put
$E'=\sum_i f(b_i)$. For every sufficiently large $H$ and
every unit $y$, `ph_window_laws` with window length one
gives a probability law $\mu$ on words $W$ of strict arrivals
from units with exactly $n$ odd steps and
$$
  \max_w\mu(w)\le2^{-E'+\epsilon H},\qquad
  \sum_{i<H}|\Pr_\mu(W_i=1)-b_i|\le\epsilon H.
$$
The second expression uses total variation for a single bit.
The threshold depends only on $J$ and $\epsilon$.

This is the estimate proved there from `ph_menu_threshold`
by testing the window laws and minimizing squared distance.
The positive minimum of $f$ on $J$ gives the required alphabet
sizes after rounding block counts. The uniformity in targets
uses `ph_most_targets` and `ph_one_step_bounds`. In the former,
at terminal length $D\to\infty$ take $t=\lfloor D/2\rfloor$.
For every invertible residue modulo $3^t$ choose a positive
odd lift $z$. Since $|D-2t|\le1$, dropping the height test in
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
gives $\gg2^D/(3^t\sqrt D)$ words at $z$. Each start has a
different word because the word and endpoint recover the
start. By Stirling's formula $\binom Dt\ll2^D/\sqrt D$.
Dividing by this word count gives the required mass $\gg3^{-t}$
per class under the uniform word of that count.

## From a law to a uniform set

Fix an integer $k\ge2$, put $\xi=1/k$ and take
$b_i=(1-\xi)a_i+\xi n/H$. Their sum is still $n$. Since
$n/H\in C$, for fixed $k$ they lie in one closed interval
$J\subset(0,p_*)$ independent of the profile. Thus
$d=\min_J f>0$ gives $E'\ge dH$, even if $E=o(H)$.
Also $|E'-E|\le H\omega(\xi)$ for a modulus of continuity
$\omega$ of $f$ on $[0,1]$.

Take $\epsilon=\min(d/4,k^{-2})$ and apply the estimate above.
Delete the times with marginal error against $b_i$ larger than
$\sqrt\epsilon$. There are at most $\sqrt\epsilon H$ of them.
Put $K=\lfloor2^{E'-\epsilon H}\rfloor$. Select each word
independently with probability $K\mu(w)\le1$. The total number
selected has mean $K$. For each $i$ the number with a one at $i$
has mean $K\Pr_\mu(W_i=1)$. Each variance is at most $K$ by
independence. Chebyshev's inequality and the union bound give
failure probability at most $(H+1)K^{-1/3}$ for deviations
exceeding $K^{2/3}$ in any count. This tends to zero uniformly
at fixed $k$ since $K\ge2^{3dH/4}-1$.

Take a successful choice and adjust it to exactly $K$ words by
adding or removing at most $K^{2/3}$. There are at least $K$
words in the support by the atom bound. The uniform law on
this set has marginal error against $a_i$ at most
$\xi+\sqrt\epsilon+2K^{-1/3}$ outside the deleted times.
Each selected word gives a distinct unit start by
`ll_words_progressions` in
`paper/parts/p04_backward_tree/inverse_words.tex`.
Choose increasing integer thresholds $H_k$ so all steps work
for $H\ge H_k$ with $2K^{-1/3}\le1/k$, uniformly in the data.
Use the largest $k$ with $H_k\le H$. Then
$|\log_2 K-E|\le H(\omega(1/k)+\epsilon)+1=o(H)$ and both
marginal errors vanish as required.

## A suffix bounds the entropy

Take any family in the converse. Let $Y$ be uniform on the
least positive odd lifts of the $2\cdot3^{n-1}$ invertible
classes modulo $3^n$ and then choose $x$ uniformly in
$\mathcal X_Y$. Put $W=(e_i(x))_{i<H}$ and $q_i=\Pr(W_i=1)$.
The uniform bounds on the errors give
$$
 \sum_i|q_i-a_i|
   \le\mathbb E\sum_i|\Pr(W_i=1\mid Y)-a_i|=o(H).
$$
Indeed at each target the excluded times contribute at most
their number, even if the exclusions differ across targets.

Write $\mathcal H$ for entropy in bits. Use the chain rule,
the entropy bound by the log of the support size and the
decrease under conditioning in `lem_probability_entropy` of
`paper/parts/p07_machinery/probability_and_analysis.tex`.
For a suffix $I$ of the times put $r=\sum_{i\in I}W_i$.
The affine map of the suffix sends its initial site $z$ to
$Y=3^r2^{-|I|}z+U(W_I)$. Hence $W_I$ fixes $Y\bmod3^r$
and leaves at most $3^{n-r}$ possible lifts in the sample,
also when $r=0$. Since $\mathcal H(Y)=\theta n+1-\theta$,
$$
 \begin{aligned}
 \mathcal H(W_I\mid Y)
  &=\mathcal H(W_I)+\mathcal H(Y\mid W_I)-\mathcal H(Y)\\
  &\le \sum_{i\in I}H_2(q_i)-\theta\mathbb E r+\theta-1\\
  &=\sum_{i\in I} f(a_i)+o(H).
 \end{aligned}
$$
For the last step use uniform continuity of $f$. At any fixed
positive tolerance only $o(H)$ coordinates exceed it in
$|q_i-a_i|$. This is `prescribed_histories_suffix` in the
profile proof. Taking the whole word, the left side is
$\mathbb E\log_2\#\mathcal X_Y$ by recovery of $x$ from $Y,W$.
The minimum over all unit targets is at most this mean.

For any proposed cap $p'>p_*$ choose $p_*<a\le\min(p',1)$.
We can take $n=\lfloor H/4\rfloor$ and $C=[1/5,1/4]$ for
all sufficiently large $H$. Set the last
$L=\lfloor\alpha H\rfloor$ entries to $a$ and all earlier
entries to $(n-aL)/(H-L)$. For small fixed $\alpha>0$ the
earlier value stays in $(0,p_*)$ by compactness of $C$.
The suffix bound uses only marginal accuracy and applies
unchanged. Its right side is $Lf(a)+o(H)<0$, contradicting
nonnegative conditional entropy. This proves sharpness.
