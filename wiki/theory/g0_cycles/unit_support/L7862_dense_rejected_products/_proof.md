---
name: theory/g0_cycles/unit_support/L7862_dense_rejected_products/_proof
desc: |
  Author proof with exact hypotheses, witnesses and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7862_dense_rejected_products/_proof

***

All three source equations are literal positive ordinary equations:

\[
 3\cdot31+1=2\cdot47,\quad
 3\cdot47+1=2\cdot71,\quad
 3\cdot71+1=2\cdot107.
\]

Their support, fixed before generating anything, is
$S=\{2,3,31,47,71,107\}$. Every $\rho_i$ has $2$-valuation $1$ and
$3$-valuation $-1$. The displayed $h$ has sum one, so its product retains
these valuations. In particular it is never $1$.

Modulo $7$ the ratios are $(5,2,6)$. For $h_*=(0,3,-2)$ their product is
$1$, and all nonzero residues have sixth power $1$. Consequently
$R_h\equiv1\pmod7$. No source numerator or denominator contains $7$, so
the reduced denominator $Q$ is invertible modulo $7$ and $7\mid P-Q$.
If $R_h>1$, the gap is a positive multiple of $7$. Since
$\gcd(Q,P-Q)=1$, the number $Q/(P-Q)$ is not an integer.

It remains to prove the density, not infer it from a finite sample. Put
$\alpha=\rho_0/\rho_1$ and $\beta=\rho_1/\rho_2$. Their valuations satisfy

\[
 v_{31}(\alpha)=-1,\quad v_{31}(\beta)=0,\quad v_{107}(\beta)=-1.
\]

If $\alpha^u\beta^v=1$ for integers $u,v$, the first prime forces $u=0$
and the last forces $v=0$. Hence $\log\alpha/\log\beta$ is irrational.
For completeness, if $x/y$ is irrational, pigeonholing the fractional
parts of $0,x/y,\ldots,Nx/y$ into $N$ equal intervals gives a nonzero
element of $\mathbb Zx+\mathbb Zy$ with absolute value at most $|y|/N$.
Multiples of such arbitrarily small elements approximate any real
number to arbitrarily small error. Thus this additive group is dense.

Now

\[
 \log R_h=\log R_{h_*}+6a\log\alpha+6b\log\beta
\]

is a translate of a dense subgroup. It contains values in every
interval $(0,\varepsilon)$, proving the assertion. The base witness is

\[
 R_{h_*}=\frac{3608458702}{3566008581},\qquad
 P-Q=42450121.
\]

The source is one positive integer orbit segment, not a family of
rational or $2$-adic words. It is not periodic. Therefore the theorem
refutes a small-log supplier under ordinary-path and valuation
hypotheses, not a supplier consuming additional cyclic incidence.
No integer-neighbor counting theorem is used.
