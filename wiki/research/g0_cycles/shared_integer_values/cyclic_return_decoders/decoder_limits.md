---
name: research/g0_cycles/shared_integer_values/cyclic_return_decoders/decoder_limits
desc: "Complete localized numerator tests, fixed-chart padding stabilization, and finite-catalogue limits on an actual mixed source."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T15:40:29Z
---

# research/g0_cycles/shared_integer_values/cyclic_return_decoders/decoder_limits

For a word of length $k$ and sum $B$, its literal unit numerator is
$N=\sum_{i<k}3^{k-1-i}2^{S_i}$. Given $N,k,B$, subtract
$3^{k-1}$. If a word exists with $k>1$, the result is
$2^{e_0}$ times the odd numerator of the remaining word. Therefore
$e_0=v_2(N-3^{k-1})$ is forced, is positive, and the remainder
is decoded recursively. The final numerator must be one and the
unused exponent sum must be positive. These conditions are sufficient
by reconstruction as well as necessary.

Since $S_i\ge i$, the minimum possible numerator is
$3^k-2^k$. It is attained when the first $k-1$ letters are one.
Since $S_i\le B-k+i$ for $i\ge1$, the maximum is

$$3^{k-1}+2^{B-k+1}(3^{k-1}-2^{k-1}),$$

attained by putting all excess exponent into the first letter.
For a closed source anchor $X=C/D$, $D=2^B-3^k>0$, a centered
target $\alpha(X+1)-1$ must have
$N+D=\alpha(C+D)$. Hence $\operatorname{core}_6(C+D)\mid N+D$
is exactly the localized-coefficient condition. Enumerating this
finite progression and applying the inverse decoder is exhaustive.
It refutes [[theory/g0_cycles/L8682_centered_half_decoder/_index|uniform
centered coverage]] even in the primitive gcd-two minimum-five class.

A translation $s=u/v\in\mathbb Z[1/6]$ changes the congruence to
$vN+uD\equiv0\pmod{\operatorname{core}_6(C+D)}$ and the coefficient
to $\alpha=(N+sD)/(C+D)>0$. The retained 75 target words repair the
four centered failures. In particular, at return rotation one,

| padding | $\alpha$ | $s$ | target minimum |
|---|---|---:|---|
| $(0,4,4)$ | $331/96$ | 0 | $777023461/62167915$ |
| $(0,5,3)$ | $527/192$ | 0 | $11078334409/808182895$ |
| $(1,4,3)$ | $131/96$ | 0 | $7532990417/808182895$ |
| $(1,3,3,3,3)$ | $65/48$ | 0 | $35626773526400783/3448138688185469$ |

The target has half the original row count and exponent sum in each
case. These exact words, not a saved success banner, are inputs to the
evidence. Their common source denominator clears both sides with the
same physical forcing.

For one fixed centered coefficient and actual return
$R(X)=(3^lX+C)/2^B$, put
$T=\alpha(C+2^B-3^l)-2^B$. Padding by $a$ loops yields prospective
numerator $N_a=3^{l+a}+2^aT$. An odd reduced denominator in $T$
cannot be cleared. If $T=0$, decoding fails at the final residual.
Otherwise for $a>1-v_2(T)$ the first exponent is exactly one and
the residual is $N_{a-1}$. Thus checking
$0\le a\le\max(0,1-v_2(T))$ decides every padding for this fixed
coefficient. This is an exact stabilization reduction.

Among the 37 retained actual simple odd-exchange returns with
$1\le t\le6$, $|z|\le127$, length at most six and $\sum b\le16$,
nine admit an unpadded localized centered decoder. For
$\alpha=59/24$, exactly the five paths in
[[theory/g0_cycles/L8680_cyclic_division_fold/_index|the cyclic division
fold]] admit any amount of single-return centered padding. All first
succeed at padding three. The other 32 are excluded for this fixed
coefficient and representation, not for all translated or composite
decoders. The shortest unpadded failure is $R_B=(4,8,83)$:
$C+2^B-3^l=258=6\cdot43$, and none of its 35 literal targets
satisfies the necessary congruence.

Two-return compositions often decode because an even number of
exchanges follows one original sheet. An odd half traversal cannot
be partitioned entirely into such pairs. Those successes do not give
strict descent without an actual shorter joined traversal. Odd
compositions and changes of cut do repair explicit cases; the suffix
conjugation in [[theory/g0_cycles/L8681_translated_return_folds/_index|L8681]]
turns such a repair into uniform cyclic languages.

A concrete mixed source has padding
$$(0,4,1,4,2,4,3,4,3).$$
Its actual positive unit word is primitive, has $K=122,E=194$, gcd two,
and minimum

$$\frac{733322040104076920946669082483}{31282850202880064644204601069}>23.$$

The retained input contains its word and a fixed catalogue of 111
localized $(\alpha,s)$ pairs. At all 122 actual values none gives a
literal half-length target with the same half exponent sum. This is
only a finite-catalogue failure. The complete 42-chart calculation of
[[theory/g0_cycles/L8683_common_five_padding_chart/_index|L8683]] proves
the separate one-chart/five-block obstruction, not unrestricted
absence on this source.

This source is covered by
[[theory/g0_cycles/L8684_uniform_padding_fold/_index|the uniform chart
$(40X-3)/43$]]: its half closure denominator is prime to 43.
The finite catalogue failure remains valid and illustrates why catalogue
absence is not universal absence. The
[[research/g0_cycles/shared_integer_values/closed_padding_folds/_index|remaining
supplier gap]] concerns the exact 43 branch outside the compatible languages.
Choosing independently successful charts at neighboring blocks still leaves
unmatched values. Actual-return grouping and compatible changes of cut give
tested repairs, without proving the unrestricted supplier.
