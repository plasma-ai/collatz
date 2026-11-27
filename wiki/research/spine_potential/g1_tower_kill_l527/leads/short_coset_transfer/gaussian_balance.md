---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/gaussian_balance
desc: A sufficient Gaussian product budget, its corrected real estimate, and exact finite sign and coupled-denominator failures.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/gaussian_balance

***

The Gaussian product mechanism gives a useful sufficient budget, not a
necessary boundary for all primitive pairs. Its literal shallow-burst
specialization is the complete proof in
[[theory/g1_tower/L3448_shallow_burst_bank_exclusion/_index|L3448]]. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/positive_cosets|positive coefficient cone]] and
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images|integral evaluation image]] are other families; a failed
product calculation does not bound them.

## Product cancellation and a sufficient leading budget

Let $p,A,a$ be fixed positive integers, $r=2^a/3^A\in(0,1)$,
and let the fixed rational $\alpha_i,\beta_i$ have denominators supported
on two and three. Define

$$
 T(z)=\sum_{\ell\geq0}r^{\binom\ell2}z^\ell,\quad
 F(z)=\sum_{i=1}^p\beta_iT(\alpha_i z),\quad
 S(t)=\prod_{i=1}^p\prod_{k=m}^{m+n-1}(1-\alpha_ir^kt),
 \quad q_j=[t^j]S(t)\,r^{-\binom{j+1}2}.
$$

For $m\geq pn+2$, set $Q(z)=\sum_{j=0}^{pn}q_jz^j$ and let
$P$ truncate $QF$ below $m$. The contribution of ladder $i$
to coefficient $\ell$ is
$\beta_i\alpha_i^\ell r^{\binom\ell2}S(\alpha_i^{-1}r^{-\ell})$
when $\alpha_i\ne0$. Hence all coefficients
$m,\ldots,m+n-1$ vanish. A zero $\alpha_i$ gives a constant
ladder and causes no difficulty.

Termwise exponent counting gives conservative quantities

$$
 H=\binom{m-1}2+\frac{pn(n+1)}2,\qquad
 J=\binom{m+n}2-p\binom{n+1}2.
$$

There is an integer clearing all coefficients with
$\log_2 K\leq AH\log_23+O(n)$, and

$$
 v_2\bigl(K(Q(1)F_2(1)-P(1))\bigr)\geq aJ-O(n).  \tag{1}
$$

The constants depend only on the fixed ladders and on a fixed limiting ratio
$m/n$. In a product term for $P_i$, the nome exponent is
$\binom i2+\sum k-ij$. Maximizing over the chosen indices and
$i<m$ gives $H$. The extremal choices are checked by convexity in
$i$; at $i=m-1$, choosing all $pn$ factors gives precisely
$H$. The fixed rational ladder factors cost only $O(n)$.
In a remainder term of degree $\ell\geq m+n$, its nome exponent is
at least
$\binom\ell2+pnm+pn(n-1)/2-pn\ell$. Its minimum is $J$ at
$\ell=m+n$, and it subsequently increases. Fixed ladder valuations
cannot overcome this increasing slope for large $n$, giving (1).

A uniform bound $\sum_{j\geq1}|q_j|\leq4nr^{2n}$ is false in
this generality: the affine ladder, $n=10,m=16$, is an exact
counterexample. A valid replacement is obtained by putting
$C=\max_i|\alpha_i|$ and
$g=m-\lceil(pn+1)/2\rceil$:

$$
 \sum_{j\geq1}|q_j|
 \leq(1+Cr^g)^{pn}-1\longrightarrow0
 \quad\text{if }m/n\longrightarrow\mu>p.          \tag{2}
$$

Indeed a coefficient has at most $\binom{pn}j$ terms, each with
nome exponent at least $jg$. Real absolute convergence then gives
$Q(1)\to1$ and $P(1)\to F_R(1)$.

If $F_R(1)>0$ and $F_2(1)=-c$ for a fixed positive rational
$c$, positivity and the integer norm contradict that bank whenever

$$
 \frac aA\max_{\mu>p}
 \frac{(\mu+1)^2-p}{\mu^2+p}>\log_23.
$$

Differentiation gives
$\mu_p=((2p-1)+\sqrt{4p^2+1})/2>p$, with maximum
$1+1/\mu_p$. This is a sufficient leading-budget criterion. A negative
difference between an upper clearing cost and a lower error estimate cannot
prove failure. Necessity would require an upper error bound, a lower norm or
denominator bound, and complete evaluated common content. None is supplied for
all primitive product pairs here.

## Integer reduction does not preserve the first-row sign

The three primitive pairings of
[[theory/g1_tower/L3442_gaussian_pencil_height/_index|L3442's Gaussian pencil]]
at $m=2N$ can be reduced as an actual two-dimensional integer image,
retaining their rational multiplier lifts. At $N=3,4,6$, the first
Gauss-reduced row $(a,b)$ has exact real root
$-a/(243b)>1$. Thus that row cannot be certified nonzero at every real
bank $M\geq1$. These roots are not asserted to be integers, so they
do not refute integer-bank exclusion.

The first $N=3$ lift has signs $(+,-,+)$ in the three primitive
pairings, with integer combination coefficients of bit lengths 2084, 2178 and
2316. Positivity of unreduced multiplier coefficients is not preserved by that
combination. At $N=3,4,6$, the second reduced row has matching signs;
at $N=8,12$, the first row does. All these rows have positive finite
precision-minus-value-norm margins. They do not prove a cofinal positive
companion estimate. The absolute two-ladder tail bound used in this test fails
to certify either row throughout this grid; that is a failure of the bound,
not a counterexample to every sharper real certificate.

The finite replay rebuilds the actual generator pairs, Hermite transform,
Gauss inequalities, polynomial lifts, cancellations and bank residues. It
retains the full residual factor from L3442. No first-minimum estimate is
silently used as a second-minimum estimate.

## Coupled Padé failures have exact infinite error valuations

For the alternating two-ladder coefficients, $v_2(F_\ell)=8\ell^2+17\ell$.
Solve the unique tested degree-$N$, constant-one system canceling
orders $m,\ldots,m+N-1$, and truncate the numerator below $m$.
The leading surviving coefficient has an exact valuation. After a finite
checked cutoff, every individual term $q_jF_{\ell-j}$ has greater
valuation, increasing strictly with $\ell$. Thus the finite cutoff
certifies the entire infinite error, rather than sampling a few later terms.

Clear the two evaluated denominators and remove their complete gcd. The exact
finite results are:

| N | m | Primitive error valuation | Interval for e-log2(A+243B) |
| --- | --- | --- | --- |
| 4 | 6 | 810 | (-406,-405) |
| 8 | 13 | 3309 | (-2286,-2285) |
| 12 | 19 | 6967 | (-6330,-6329) |
| 16 | 26 | 12650 | (-13574,-13573) |
| 20 | 32 | 19156 | (-24497,-24496) |

Both coordinates are positive; their actual norm is too large. These tests
refute success of these particular constructions. They prove no all-order
superquadratic odd-factor law, and do not exclude growing families of free
parameters. The positive literal-burst proof in L3448 has its own exact error
and sufficient clearing bound and remains intact.

**Evidence.** The Gaussian sign grid, coupled systems, corrected bound (2) and
its counterexample are replayed by
`wiki/theory/g1_tower/L3449_paid_positive_coset/evidence/main.py`.
The general sufficient calculation has a written proof above; finite tests do
not establish its asymptotic scope. No unrestricted “if and only if” balance
or universal prohibition on primitive improvements is retained.
