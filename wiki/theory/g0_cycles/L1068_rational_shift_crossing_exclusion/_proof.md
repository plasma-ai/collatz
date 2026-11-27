---
name: theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_proof
desc: "Nonvanishing, multiplicative balance around shift orbits, and a small odd residual at a transported crossing."
tags: []
sources: []
created: 2026-10-24T21:48:31Z
updated: 2026-10-24T21:48:31Z
---

# theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_proof

***

Set $E_j=\sum_{i<j}e_i$ and
$\rho(w)=\sum_{j<K}3^{K-1-j}2^{E_j}$. Both $\rho_k$ and
$\Delta$ are odd, and

$$
2^{e_k}x_{k+1}=3x_k+1.
$$

Thus every $x_k$ is a nonzero rational of 2-adic valuation zero,
and $e_k=\nu_2(3x_k+1)$. No assumption of integer closure is used here.

Since $S_{k+1}-S_k=e_{k+\tau}-e_k$, direct subtraction gives

$$
2^{e_k}R_{k+1}=3R_k+1-2^{h_k}. \tag{1}
$$

If $R_k=0$, comparison of 2-adic valuations first gives $h_k=0$.
Then $x_k=x_{k+\tau}$. The deterministic valuation rule propagates
this equality and gives $e_j=e_{j+\tau}$ for all $j$, contrary to
the hypothesis. Hence every comparison is nonzero.

Write $g=\gcd(K,\tau)$ and $d=K/g$. For each orbit
$k,k+\tau,\ldots,k+(d-1)\tau$ of the shift, each exponent of
the word occurs $\tau/g$ times in its $d$ arcs. Therefore

$$
\sum_{j=0}^{d-1}h_{k+j\tau}
 =\frac{\tau A}{g}-\frac{Kc}{g}=0,
\qquad
\prod_{j=0}^{d-1}2^{h_{k+j\tau}}=1. \tag{2}
$$

The comparisons on this orbit cannot all be positive: chaining
$x_i>2^{h_i}x_{i+\tau}$ would give $x_k>x_k$. They cannot all
be negative either. This reasoning uses only positive scales and
also works when the cycle values are negative. Consequently the
cyclic sequence $R_0,\ldots,R_{K-1}$ has both signs and, since it
has no zeros, a positive-to-negative crossing in consecutive time.

At such a crossing, (1) gives

$$
0<3R_k<2^{h_k}-1.
$$

Thus $h_k\ge1$. Under the size hypothesis $h_k\in\{1,2\}$,
so $0<R_k<1$. Its numerator over the full conductor is
$\rho_k-2^{h_k}\rho_{k+\tau}$, an odd integer. If the original
cycle were integral, $R_k$ would be an odd integer, a contradiction.
This is the only use of integer closure in the exclusion.

## Relation to half shifts and controls

For a half shift, $h_{k+t}=-h_k$, so the one-sided condition
$\max h\le2$ is also $|h_k|\le2$. L1066 has
$h_i=1+d_1(i)-d_0(i)\in\{0,1,2\}$ on one half and its
negative on the other; its unequal half totals ensure non-invariance.
No primitiveness assumption is needed for this application.

For a primitive word, an eligible shift exists exactly when
$\gcd(K,A)>1$: take $\tau=K/\gcd(K,A)$. This does not
force its discrepancy to be small. For instance, the half shift is
only one of the choices when the common divisor is even.

The primitive negative $3x+1$ cycles through $-1,-5,-17$ have
$(K,A)=(1,1),(2,3),(7,11)$, respectively. All have coprime
totals, so none has an eligible proper shift. Negation gives the
positive $3x-1$ controls. The $5x+1$ controls through 13 and 17
have $(K,A)=(3,7)$, also coprime; that map also changes the
multiplier in (1). Repeating any coprime control word introduces
eligible shifts only at periods of the repeated word, where the
non-invariance hypothesis fails and $R$ vanishes. Thus repetition
does not make the theorem exclude a control.
