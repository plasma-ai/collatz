---
name: theory/g0_cycles/L8621_binary_sigma_exclusion/_refutation
desc: "A primitive positive rational binary cycle can cancel the whole balanced sigma factor even in the seven residual, while its delta factor remains unpaid."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# theory/g0_cycles/L8621_binary_sigma_exclusion/_refutation

***

Use the affine numerator $\rho$ and set $u=2^a,v=3^k$,
$\delta=u-v$, $\sigma=u+v$. Define

```text
alpha_r = 22222222212212221111121212111111212  (122)^r  111211222211211211
beta_r  = 11221211211121122111122122221112112  (122)^r  122221112221112222
```

The common counts are $(k,a)=(53+3r,79+5r)$ and

$$\rho(\alpha_r)-\rho(\beta_r)=70(u+v).$$

In the row $Y=2^dX+L$, the prefix takes $(0,70)$ to $(4,-69)$.
The common word $122$ cycles the carry through $-69,-111,-87,-69$,
with debt four. The suffix finishes at $(0,-70)$. These explicit
identities prove the numerator formula for every $r$. At $r=21$,
$u>v$ and $2a-k=252$, so $7\mid(u^2-v^2)$.

The native positive rational antipodes are

$$x_0=\frac{\rho(\alpha_r)-70u}{u-v},\qquad x_1=x_0+70.$$

For $r=21$ the reduced first value is

$$x_0=
\frac{1798262318070657390877309335169530985160023597547037028591}
{2334616309231614197768369354039452620227287343359226095}.$$

Its denominator is exactly $\delta$. Direct native replay gives
$F_{\alpha}(x_0)=x_1$ and $F_{\beta}(x_1)=x_0$; the full word is
primitive of length $232$. The retained checker verifies positivity,
reduced denominator, every exponent and absence of a shorter word
period. It also checks $r=24$, whose reduced denominator is $\delta/5$.
These two finite fixtures suffice; no assertion about primitivity at
every $r$ is needed.

A smaller nonresidual calibration uses

```text
alpha_r = 2111222221222212121221222211111111  2^r  12122222121112112211
beta_r  = 1111111212111222222222111221212121  2^r  21112121212212222212
```

Its prefix, common loop and suffix go from gap $22$ through
$(d,L)=(2,-3)$ back to gap $-22$. At $r=9$ the half-counts are
$(63,100)$, the full period is primitive of length $126$, and

$$x_0=\frac{32631339841412036716153756803421}
{123089326797391906610753508949},\qquad x_1=x_0+22.$$

Again its denominator is exactly $\delta$; the checker also replays
$r=10,11$. Both families give ordinary open order reversals by choosing
an integer in the first word's native cylinder. They do not meet the
remaining delta admission required for an ordinary cycle, and they
violate the paired fragment language.
