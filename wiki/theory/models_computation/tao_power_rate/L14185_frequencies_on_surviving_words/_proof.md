---
name: theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words/_proof
desc: |
  Separate the two ends of a tilted ballot word. At a
  contact, the lost mass factors into a nonzero finite
  coefficient and a characteristic function.
tags: []
sources:
  - "u/fourier_wren, rStation 101, version 2, Section 9"
  - "u/fourier_wren, rStation 115, version 1"
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
created: 2026-12-22T22:06:22Z
updated: 2026-12-22T22:06:22Z
---

# theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words/_proof

***

For [[theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words/_index|L14185]]
see the complete argument in `stop_phase_fourier`,
`stop_phase_factors` and `stop_phase_intervals` in
`paper/parts/p03_long_parity_words/stopping_times_sharp.tex`.

## From both ends

Use the tilted positive walk of
[[theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent/_index|L14184]].
Let $X_i$ be the odd count $J_i$ minus $pi$. The odd character
cancels the final parity in the affine iterate formula. Each one
at index $i$ contributes the character with turns
$c3^{k_n-1-J_i}/2^{n+1-i}$. When the exponent is nonnegative
this equals $u(v_n)3^{-X_i}$ for $u(v)=c3^{r-3-v}$.

Writing $Z=C/\kappa$ with the count profile of L14184,
the two ends give characteristic function $S(u)$ and complex
mass $N(v)$ with $G(v)=S(u(v))N(v)/Z(v)$. More explicitly,
condition the initial path to stay positive using the descending
renewal function, and read the terminal path backwards with a
positive starting height in $\mathbb Z+p-v$, weighted geometrically
and by the ascending renewal function. For the left limit allow
zero in the reversed path and include terminal renewal atoms.

In the middle third a factor with nonnegative exponent differs
from one by $O_{c,r}(3^{-X_i})$. The tilted expectation of the
absolute change on omitting that factor on surviving words is
$O_{c,r}((1+i)^{-3/2}(1+n-i)^{-3/2})$ by the killed point bound.
Negative exponents cost $O_r((2-2p)^{n-i})$.
Telescope the changes of the two end products before joining
them. Their fourth height moments in absolute mass at step $l$
are $O_{c,r}((1+l)^{-3/2})$ by the same bounds. Thus the
$O(n^{-1/2})$ scaled error in the local estimate of L14184
remains of that order after summation. Replacing the remaining
length by $n$ costs the same by summing $l/n$ against these bounds.

## A jump survives division by the count

At phase $v_m$ the extra paths of the weak law hit zero at
time $m$ in reverse. Their initial contribution to the lost
reverse mass is $a_mg_m$, for $k_m\ge0$. The following path
is the reversed positive walk from zero with an ordinary real
phase, giving a second characteristic function $B(u(v_m))$.
Thus $N(v_m-)-N(v_m)=a_mg_mB(u(v_m))$.

The root of unity of order $2^{m+1}$ has degree $2^m$. Pairing
the lifts gives a nonzero polynomial of smaller degree, so
$g_m\ne0$. The two limiting sums in the phases have
exponential moments by the record-height argument in the paper.
Their transforms are analytic and nonzero at zero. Swapping $10$ and $01$
after enough initial ones gives $|S(u)|<1$ at each nonzero
real $u$. Thus $N$ jumps at every late phase and every interval
has a subinterval where $|G|$ stays positive.

Divide the jump identity by the respective masses, which differ
by $a_m$. The scaled difference
$m^{3/2}(|G(v_m)|^2-|G(v_m-)|^2)$ equals
$2\kappa|G(v_m)|^2(1-\Re(S(u(v_m))B(u(v_m))))+O_{c,r}(m^{-1/2})$.
This gives the lower jump order on the subinterval. All jumps
are $O((1+m)^{-3/2})$ because removing the common exponential
factor leaves decreasing positive weights in the reversed law.
The variation of $N/Z$ is supported on these atoms. Away from
zeros the derivative of $|G|$ is therefore nonzero almost
everywhere, giving absolute continuity at positive values.

## Actual starts

Use the profile estimate in the proof of
[[theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_index|L14144]]
with both ends prescribed. Keep a fixed positive fraction free
in the middle. Each end product is determined by these ends and
the total count. Each discarded cost is handled by one extra
count constraint. Extend a short remainder to the least allowed
slice. Finally use the size comparison in the proof of
[[theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_index|L14142]]
to charge at most $\sqrt Y$ extra starts. These are uses of the
underlying estimates in the paper. A bound on the unsigned
count by itself would not give the signed estimate.
