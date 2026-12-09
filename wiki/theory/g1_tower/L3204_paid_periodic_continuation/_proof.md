---
name: theory/g1_tower/L3204_paid_periodic_continuation/_proof
desc: "Author-recorded proof of a literal periodic continuation yields a positive primitive form after the complete prefix, with an explicit gain bound."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L3204_paid_periodic_continuation/_proof

***

Use the carry series $f(q)=\sum c_jq^j$, with $c_0=2^{E_0}-1$ and
$c_j=2^{E_j}-2^{E_{j-1}}$ for $j>0$; $E_j$ counts even letters before
odd ordinal $j$. Continue the stated prefix periodically with $V$.
For this continuation $f_{\rm per}$, the coefficients obey
$c_{j+p}=2^e c_j$ once $j>O$. Consequently

$$P(q)=1-2^eq^p,\qquad B(q)=P(q)f_{\rm per}(q),\qquad \deg B\le O+p=n.$$

At $\theta=2/3$, the hypothesis says $P(\theta)=1-1/\lambda>0$.
The nonnegative series $f_{\rm per}$ converges there. Define

$$a=3^nP(\theta),\qquad b=3^n(P(\theta)+B(\theta)).$$

Both are positive integers and $a$ is odd. Thus $g=\gcd(a,b)$ is odd,
and the primitive form has a negative root. Its weighted coefficient cost is

$$\frac{D_n(P)}g=\frac{3^n(1+1/\lambda)}g<2\,3^{O+p}.$$

For completeness, the original source of a parity word is
$M=-1-f(2/3)$ in $\mathbb Z_2$. This follows by iterating the affine
shortcut recurrence: each even-letter deposit is a power of two divided by
an odd power of three, and the unused tail has valuation tending to infinity.
Equivalently, induction on the number of shortcut steps proves that a binary
word of length $H$ specifies exactly one residue of $M$ modulo $2^H$.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
The periodic rational source $-1-f_{\rm per}(\theta)=-b/a$ belongs to that
residue. The actual prefix and the periodic continuation share their first
$H$ letters, so $aM+b$ is divisible by $2^H$ for every integer realizing
the prefix. Division by the odd $g$ retains this divisibility. Combining it
with the displayed cost proves the gain bound.

This is a form at the original source, not a restarted bank. It makes no
claim that all H1 words have repetitions long enough to pay this prefix.
