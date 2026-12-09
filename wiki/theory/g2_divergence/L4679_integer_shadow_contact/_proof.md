---
name: theory/g2_divergence/L4679_integer_shadow_contact/_proof
title: The integer chart and its height bound
desc: Actual integer coordinates supply parity and integrality; opposite real signs prevent a vanishing binary contact numerator.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-12-09T08:21:53Z
---

# The integer chart and its height bound

***

The actual pair gives

$$
N=43(x+1)-64\,3^h(y+1),\qquad q=(N-43)/43.
$$

This proves integrality and $N\equiv x+1\pmod2$, hence the stated
input parity. Substitute the actual branches into these two coordinates.
With $h'=h+\epsilon-\eta$, the result is

$$
N'=\begin{cases}3N/2&N\text{ even},\\(N+43)/2&N\text{ odd}\end{cases}
-32(1-\eta)3^{h'}.
$$

No new source or clock is introduced. At each output-odd step, $q$
follows the same branch as $x$, and their parities agree. This also
follows directly from $q=x-(y+1)/a$: during $K$ output odds the
difference is divisible by $2^{K+6}$ in the odd-denominator rationals.
Consequently a center sharing the actual input's $K$ parities is congruent
to $q$ modulo $2^K$. The parity-cylinder bijection for these rationals
follows by the same induction as for integers: each branch divides by
two and multiplies by an odd number. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

If $\xi=-u/v<0<q$, clearing the odd denominator $43v$ gives
$M=v(N-43)+43u>0$ and $2^K\mid M$. Since $N=64\,3^hc$,

$$
M\le64\,3^hBv+43u
\le(64B+43)3^h(u+v).
$$

This proves the claim. The numerator cannot vanish because of the
opposite real signs; the upper bound uses the full primitive height,
including the odd denominator. Neither sign supplies an upper bound on
that height as the center changes. The inequality itself has analogues
for control maps and excludes no native cycle without an additional
original-source continuation hypothesis.
