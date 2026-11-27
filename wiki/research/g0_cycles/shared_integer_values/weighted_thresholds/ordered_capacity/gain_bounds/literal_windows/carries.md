---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/carries
desc: Exact signed overlapping-window carries expose the missing compatibility beyond local ranges, returns and cyclic excursions.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:45:01Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/carries

***

For cyclic windows of length $t$ put $r_i=r(V_i)$,
$M_i=2^{F(V_i)+1}$ and $P_i=M_i/2^{e_i}$. Their overlap in $t-1$
rows makes

$$
A_i=\frac{(3r_i+1)/2^{e_i}-r_{i+1}}{P_i}
$$

an integer. Since $0<r_i<M_i$ and
$0<r_{i+1}<P_i2^{e_{i+t}}$, it satisfies
$1-2^{e_{i+t}}\le A_i\le2$. With $\delta_i=y_i-r_i$, the two
literal incidences of each shared value give

$$
2^{e_i}\delta_{i+1}-3\delta_i=M_iA_i. \tag{1}
$$

Divide by $3u_i$ and telescope, using $u_{i+K}=\rho u_i$. The exact
identity is

$$
(1/\rho-1)\delta_0
 =2\cdot3^{t-1}\sum_{i=0}^{K-1}\frac{A_i}{u_{i+t}}. \tag{2}
$$

The carries can have both signs. Nonnegative $\delta_i$ makes the
right side nonnegative; no opposite uniform sign has been proved.

For an ordinary cycle, $\delta_i=M_i h_i$ with nonnegative integer
$h_i$, and (1) becomes

$$
2^{e_{i+t}}h_{i+1}-3h_i=A_i. \tag{3}
$$

At a record $n=y_0<H<M_0$, so $h_0=0$. A first birth from zero must
have $e_{i+t}=1$, $A_i=2$, $h_{i+1}=1$. A steep row also forces

$$
h_i>Q-1,\qquad h_i\ge\lfloor Q\rfloor,\qquad
Q=\frac{3^{t-1}n}{H-1}>H^{\log_2 3-1}n. \tag{4}
$$

Indeed steepness says $3u_i(H-1)>M_i3^t$, while $y_i\ge u_in$
and $r_i<M_i$. This is a necessary amplitude, not a bound on ordinary
orbit growth. All zero carries imply flatness but do not exclude flat
integer closure.

## Two exact failures of relaxed suppliers

The assertion that actual nonnegative window carries cannot leave zero
and return is false on an ordinary transient. At depth four on the orbit
from 31, phase five has $(y,r,M,h)=(121,121,128,0)$; phase six has
$(91,27,64,1)$. Carries remain positive until phase 30, where
$(y,r,M,h)=(3077,3077,8192,0)$. This uses literal overlapping windows,
but not periodic closure, and is not a counterexample to L10323.

Adding cyclicity, the correct record, and a large amplitude still fails
if the increments are treated as arbitrary integers in their ranges.
Take $W=(1^{32},21)$, with $(K,E,t)=(33,53,6)$. Its positive rational
unit cycle is above one and steep at its sole record, zero. The shifted
exponents in (3) are $d=(1^{26},21,1^6)$. Start $h_0=0$, set
$h_{i+1}=\lfloor(3h_i+2)/2\rfloor$ for the first 26 transitions,
then drop to zero and keep the final six transitions zero. Defining
$A_i=2^{d_i}h_{i+1}-3h_i$ gives a closed nonnegative integer sequence
with all required increment ranges and peak $h_{26}=61445$.
It exceeds $3^{t-1}H/(H-1)$, hence the amplitude in (4) for every
$n<H$. The analogous words $(1^{64},40)$ and $(1^{128},77)$ give
peaks 17673600661 and 1462120274412782355590.

These auxiliary carries are not the word's actual window carries.
For the first word, $r(1^6)=127>y_0$, so its actual starting carry is
negative. The construction refutes only the range/cyclicity relaxation.
The missing input is compatibility of the increments computed from the
actual overlapping windows. Neither a local return prohibition nor a
bound on freely chosen increments supplies it.
