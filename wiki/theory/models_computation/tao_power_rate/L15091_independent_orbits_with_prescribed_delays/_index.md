---
name: theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays
desc: |
  For independent uniform starts, the first date
  of agreement after prescribed delays has a limit
  law determined by cycle masses and periods.
tags: []
sources: []
id: L15091
statement: |
  On positive integers use T(2x)=x and T(2x+1)=3x+2.
  Let x be uniform on the integers through X. Write
  v=log_2 X, theta=log_2 3, gamma=1-theta/2,
  s=theta sqrt(v/gamma)/(2 gamma), a(n)=Phi((n-v/gamma)/s)
  with Phi standard normal, P_n(y)=Pr(T^n x=y).
  For a cyclic component C let d_C be its natural
  density and l_C its least period. Put D_r equal
  to the sum of d_C^r l_C^(1-r) over cyclic components.
  Uniformly at all integer dates n>=0, P_n restricted
  to periodic sites differs in sum norm by o(1)
  from a(n) times the measure giving mass d_C/l_C
  to each cycle site of C. All nonperiodic atoms
  are O(1/sqrt v). For fixed r>1 the rth power sum
  is D_r a(n)^r+o(1). For fixed integer r>=2 and
  independent copies x_i the chance all T^(t+h_i)x_i
  agree is D_r times the product of a(t+h_i), plus
  o(1) as X tends to infinity, uniformly in integer
  t>=0 and nonnegative integer delays prescribed
  before sampling. The chance of ever agreeing is
  D_r+o(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14129, L14130, L14158]
created: 2026-12-25T03:57:51Z
updated: 2026-12-25T03:57:51Z
---

# theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays/_proof|_proof]]: Sum the local first visit law on each progression.
A finite restart bounds the largest atom off the
cycles. Independence then gives the product.

***

**The delays may grow with the sampling interval.**

## Statement

Take $r$ independent uniform starts through $X$ for
fixed integer $r\ge2$. Let $\tau$ be the first $t\ge0$
at which $T^{t+h_i}x_i$ all agree. With the notation
above,
$$
 \Pr(\tau\le t)=D_r\prod_{i=1}^r a(t+h_i)+o(1).
$$
All delays zero give the maximum of $r$ independent
standard normals as the conditional limit for the
centered and scaled date, given eventual agreement.
The limiting probability $D_2$ of eventual agreement
of two paths equals $1/2$ exactly when all starts reach
one.

## Standing

[[../library/freund_2026_delayed_parity/information|Freund]] states the meeting law in
`trace/MEET` and the power sums at positive multiples
of $v$ and later in `trace/LATE`. The proof below
uses the first visit law and the restart at a finite
stage. The power sum holds at every date.

## How to verify

See `walk_atoms` and `walk_agreement` in
`paper/parts/p01_one_random_start/fair_walk_coupling.tex`.

## Roadmap

Choosing delays after observing the starts gives
a different test. A common site then means membership
in one component. This includes escaping components.
