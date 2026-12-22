---
name: theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections
desc: |
  At gap slope two each ternary unit admits one probability
  on the inverse offsets with interval mass at most the length
  times a logarithm to any fixed power greater than one.
tags: []
sources: []
id: L14030
statement: |
  For positive gaps g_i with running sums H_i write
  Y_k=sum_(i=1)^k 3^(i-1)2^(-H_i). Fix a ternary unit v.
  Let E be the real closure of Y_k over all finite lists
  with H_i>=2i at every prefix and Y_k=v mod 3^k.
  There is a probability on E giving every interval of
  length 0<r<=1 mass at most C r m exp(C sqrt(log_2 m)),
  with m=1+log_2(1/r) and C absolute. The same probability
  gives the bound C_e r m^(1+e) for each e>0.
  The Hausdorff dimension is one. For every ordinary
  positive odd target prime to three the length is zero.
  [map: positive shortcut and its odd returns]
status: proved
tier: 0
depends_on: [L13814, L13826, L14006]
created: 2026-12-17T01:30:06Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections/_proof|_proof]]: Cut at the first large deficit with a strict continuation.
Reflect an interval of final counts there and concatenate
blocks of increasing lengths.

***

**One probability controls intervals of all lengths at the
critical slope, including at every prescribed integer address
prime to three.**

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Read the gaps between odd sites in reverse. For positive
integer gaps $g_i$ write
$$
 H_i=\sum_{j=1}^i g_j,\qquad
 w_i=3^i2^{-H_i},\qquad Y_i=\tfrac13\sum_{j=1}^i w_j .
$$
Take $H_0=Y_0=0$. Fix any ternary unit $v\in\mathbb Z_3^\times$.
Use finite lists of any length $k$, including zero, with
$$
          H_i\ge2i\quad(1\le i\le k),\qquad
          Y_k\equiv v\pmod{3^k}.
$$
Take the real closure $E(v)$ of the values $Y_k$. It is
contained in $[0,1]$ since $w_i\le(3/4)^i$. This is the
section of
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (1)]]
at $b=2-\log_2 3$. For an ordinary positive odd target
$v$, admission makes $(v-Y_k)/w_k$ an odd positive integer
reaching $v$ in $H_k$ steps with $k$ odd departures.

There is an absolute $C>0$ and for each $v$ a Borel
probability $\mu_v$ supported on $E(v)$ such that for every
interval $I$ of length $0<r\le1$, writing $m=1+\log_2(1/r)$,
$$
             \mu_v(I)\le C r m\exp(C\sqrt{\log_2 m}).           \tag{1}
$$
In particular the same probability works with right side
$C_\epsilon r m^{1+\epsilon}$ for every $\epsilon>0$.
Every countable cover by intervals of arbitrary lengths
in $(0,1]$ has the sum of the right sides of (1) at least
one. The bound implies Hausdorff dimension one. For ordinary
positive odd targets the section has length zero by L13826.

## Roadmap

The estimate concerns one measure across different scales.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
rules out the bound $C r m$ and gives a bound with a further
iterated logarithm. For the different case
of slopes strictly above two,
[[theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections/_index|L13913]]
gives a gauge at almost every address. Neither the interval
estimate here nor dimension one forces a forward orbit to
reach its prescribed target.
