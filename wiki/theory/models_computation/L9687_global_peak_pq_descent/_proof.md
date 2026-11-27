---
name: theory/models_computation/L9687_global_peak_pq_descent/_proof
title: "Proof of L9687"
desc: "Affine block identities, the largest-cut argument, complete charges and ordinary native realization."
tags: []
sources: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T06:46:00Z
---

# Proof of L9687

***

For a positive exponent word $a=(a_1,\ldots,a_m)$ write

$$
F_a(x)=\frac{3^m x+N_a}{2^{A}},\qquad
N_a=\sum_{j=0}^{m-1}3^{m-1-j}2^{a_1+\cdots+a_j},\qquad
A=\sum_i a_i.
$$

The word prescribes divisions after each production $3x+1$. Its complete
charge is the largest such production, including every intermediate phase.
For positive native inputs this also bounds every subsequent halving.

Put $f=211/13$, $g=-3443/139$, and

$$
F(u)=\frac{243u+211}{256},\qquad
H(u)=\frac{2187u+3443}{2048}.
$$

Direct expansion gives

$$
F_P=F,\quad F_Q=H,\quad
F_W(2u-3)=2F(u)-3,\quad F_G(2u-3)=2H(u)-3.
$$

P and W have type $(5,8)$; Q and G have type $(7,11)$. The following
are complete charges for $u\geq f$:

| Source word at $u$ | Source charge | Target word at $2u-3$ | Target charge |
|---|---|---|---|
| P | $(243u+211)/16$ | W | $(81u-79)/8$ |
| Q | $(27u+19)/4$ | G | $9u-11$ |

For completeness, these finite identities can be checked without native
iteration. Starting with an input $su+t$, append the production line
$(3s)u+(3t+1)$, then replace $(s,t)$ by
$(3s/2^a,(3t+1)/2^a)$ for the next exponent $a$. Each displayed maximum
occurs in its list. Its difference from every other line has nonnegative
slope and nonnegative value at $f$. This verifies the table on the whole
half-line; the retained exact checker performs these comparisons directly.

In a positive mixed cyclic P/Q cover all cuts exceed $f$. At a minimum
cut $v\leq f$, a Q predecessor is impossible because $H(t)>t$ for
$t>0$. An F predecessor $t\geq v$ gives $F(t)>v$ if $v<f$.
If $v=f$, equality requires $t=f$; propagation backwards reaches a Q
predecessor and contradicts minimality. Thus every cut exceeds $f$.
Here $F$ decreases and $H$ increases, so the largest cut $U$ starts P.

All four charge functions increase, and

$$
\frac{243U+211}{16}-\frac{27U+19}{4}
 =\frac{135U+135}{16}>0,
\qquad
\frac{81U-79}{8}-(9U-11)=\frac{9U+9}{8}>0.
$$

The P at $U$ therefore attains the largest source charge, and its W
replacement attains the largest target charge. Hence

$$
M_{\rm source}=\frac{243U+211}{16},\qquad
M_{\rm target}=\frac{81U-79}{8},\qquad
M_{\rm source}-M_{\rm target}=\frac{81U+369}{16}>0.
$$

For a Q block the local difference in the opposite direction is
$9u-11-(27u+19)/4=(9u-63)/4>0$. The global maximum proof therefore
does not rely on local descent.

For an ordinary source the cut $2u-3$ is a positive odd integer. Each
target word joins such endpoints by the displayed affine identity. A
positive word joining odd integer endpoints is native: write its numerator
as $3^{m-1}+2^{a_1}N_{\rm tail}$. Divisibility of the endpoint equation
forces $3y_0+1$ to have valuation exactly $a_1$ when a tail remains,
because $N_{\rm tail}$ is odd; for a single step the odd endpoint gives
the same conclusion. Divide and repeat. All intermediate labels remain
positive. The target blocks thus join into one ordinary cycle.

The total n and E are unchanged, and each source block has $E<2n$.
A terminal target would have all exponents two, contrary to this strict
inequality. The whole-height conclusion follows. Pure P has only the cut
$f$, which is not integral; pure Q has no positive fixed point.

The rational assertion is an affine periodic-word statement, not an
integer descent contradiction. For a full positive word with
$2^E>3^n$, its rational periodic point $N_a/(2^E-3^n)$ and all rotations
have positive odd numerator and odd denominator, and the native valuations
are exact by the same numerator recurrence. This applies to both mixed
words. Ordinary integrality, needed for an ordinary target and the
well-ordered minimum, is not supplied by rational closure.
