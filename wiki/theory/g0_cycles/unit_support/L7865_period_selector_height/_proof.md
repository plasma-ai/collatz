---
name: theory/g0_cycles/unit_support/L7865_period_selector_height/_proof
desc: |
  Author proof with exact hypotheses, witnesses and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7865_period_selector_height/_proof

***

Multiplying the actual cycle equations gives
$\prod_i\rho_i=2^A/3^k$. Hence

\[
 R_{h_0+qw_j}=R_{h_0}
 \left(\frac{\prod_i\rho_i}{\rho_j^k}\right)^q,\qquad
 \tau_j=2^{A-ka_j}(n_j/n_{j+1})^k.
\]

If $\tau_j=1$, oddness of the two states first forces $A=ka_j$
and then $n_j=n_{j+1}$. The deterministic cycle would have period one,
contrary to primitivity and $k\ge2$.

For $q>0$, the denominator of $\tau_j^q$ contains the odd factor
$n_{j+1}^{qk}$. Adjacent source states are coprime, so in the product
with $P_0/Q_0$ this factor can cancel only against $P_0$.
The reduced denominator is at least $n_{j+1}^{qk}/P_0$.
For $q<0$ the same argument uses $n_j^{|q|k}$. If the reduced ratio
is $1+1/T$, its denominator is exactly $T$, proving the stated weaker
symmetric bound.

For any fixed $h_0,j$, the real window $1<R_{h_0}\tau_j^q\le2$
is a finite interval of integer $q$. Its endpoints can be found with
rational comparisons, doubling brackets and integer bisection; no
floating logarithms are required. The shared evidence performs this
complete interval test for the specified coordinate and signed-triple
bases on the sign and multiplier controls and a balanced noncycle.

This height bound does not prove absence of accepted products and does
not classify all whole-cycle-dependent selectors. The finite null
tests likewise do not exclude a selector acting only on an unknown
positive nontrivial unit cycle.
