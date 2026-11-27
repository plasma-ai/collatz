---
name: theory/g0_cycles/L2009_unrestricted_signed_arc_bound/_refutation
desc: "An explicit admissible pair has common signed divisor 423367 and claimed upper bound 288."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2009_unrestricted_signed_arc_bound/_refutation

***

Take $H=2$ and the two blocks
$\alpha=(3,1,3)$, $R=\{0\}$ and
$\beta=(3,3,1)$, $R'=\{1\}$. Both have signed numerator $-31$,
length three, total seven and twisted fixed point $-1/5$.
Their positive numerators are respectively $49$ and $97$.

Now use

$$
\begin{aligned}
\alpha&=(3,1,3,3,1,3,3,1,3),& R&=\{0,3,6\},\\
\beta&=(3,3,1,3,1,3,3,1,3),& R'&=\{1,3,6\}.
\end{aligned}
$$

Both signed numerators are $-423367$; $t=9$, $a=21$, and
$M=2116835=5\cdot423367$. Choose $N=423367$.
The changed positions are $0,1,2$, the cumulative shift range is two,
and the arc from after position two through position zero has
$L=7$, $S=17$. The asserted upper bound is

$$
2^3\,3^2\,2^{(21-17)-(9-7)}=288<423367=N.
$$

All reversal letters exceed $H$, both reversal counts are odd, and
$D=2^{21}-3^9>0$. Thus every stated hypothesis is met.

Structurally, the normal block $(3)$ and the block $(3,1)$ reversed
at its first position both fix $-1/5$ as twisted affine maps.
Affine maps with the same fixed point commute. Their signed return
map therefore survives exchange, although their positive sum maps do not.

[[theory/g0_cycles/L2010_positive_arc_bound/_index|The repaired arc bound]]
uses the positive numerator, or retains a nonzero signed difference as
an explicit hypothesis. Here $N$ is a common divisor allowed by the
proposed assertion, not $M/\gcd(M,2^H-1)$, so this example says nothing
by itself about a forcing-one source in the residual class.
