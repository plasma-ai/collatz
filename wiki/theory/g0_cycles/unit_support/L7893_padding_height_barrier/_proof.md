---
name: theory/g0_cycles/unit_support/L7893_padding_height_barrier/_proof
desc: |
  An integral fixed-row padding requires an exponentially large source height because an unchanged ordinary arc carries an even gap.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7893_padding_height_barrier/_proof

***

Let $k,A,B$ be the original length, exponent sum and positive number of
inserted 2s. By L7892, original-phase defects are positive and an integral
output is nontrivial. Therefore every output state is at least $M$.

Let $H$ be the number of distinct locations with padding. They partition
the original circle into $H$ nonempty unchanged arcs, with $1\le H\le B$.
Across an arc of length $\ell$ and exponent sum $E$, source and candidate
follow identical affine branches. Their positive differences satisfy

\[
 \delta_{\rm end}=3^\ell\delta_{\rm start}/2^E.
\]

Both endpoints in both cycles are odd integers. Since 3 is odd,
$2^{E+1}\mid\delta_{\rm start}$. Thus
$N\ge M+2^{E+1}$. The arc exponent sums add to $A$, so one has
$E\ge A/H\ge A/B$.

Put $l=\log_2 3$ and $c=\log_2(3+1/M)$. Source positivity and the
output minimum give $A>kl$ and $A+2B\le c(k+B)$. Since $c>l$ and
$c<2$, substituting $k<A/l$ into the latter gives

\[
 A/B>\frac{l(2-c)}{c-l}=T(M).
\]

The chosen integer $E$ is therefore at least $\lfloor T(M)\rfloor+1$,
which proves the claim. The even positive integer gap is where ordinary
integrality of both aligned paths is indispensable.

## Exact numerical consequences

The short paths in L7892 prove the hypothesis for $M=17$. To bound the
logarithms with rational arithmetic, for $x>1$ put $z=(x-1)/(x+1)$ and use

\[
 \log x=2\sum_{h=0}^{q-1}\frac{z^{2h+1}}{2h+1}+R_q,\quad
 0<R_q\le\frac{2z^{2q+1}}{(2q+1)(1-z^2)}.
\]

This follows by integrating the geometric series for $1/(1-z^2)$.
The retained code uses 100 terms for 2 and 3, and 8 for
$(3M+1)/(3M)$, propagating lower and upper rational bounds through $T$.
It proves $21<T(17)<22$ and
$2849784<T(2083335)<2849785$.

For the larger hypothesis, the evidence independently iterates every odd
start $3\le n\le2083333$ until its first value below $n$. All 1,041,666
starts pass, with at most 141 odd steps to first descent. Induction on $n$
then proves convergence for every odd start below 2083335. The calculation
is part of this author-recorded numerical consequence; the symbolic theorem
uses only its explicitly stated convergence hypothesis.

The exponent modulus cannot be uniformly increased for finite ordinary
paths. For any word numerator $C$ and exponent sum $E$, choose the odd
residue $r$ with $3^\ell r+C\equiv2^E\pmod{2^{E+1}}$.
The positive starts $r$ and $r+2^{E+1}$ follow the same exact word and
their terminal gap is $2\,3^\ell$. The evidence checks four instances.
The restriction above comes from combining this sharp path congruence with
the unit-3 mean and minimum, not from claiming a stronger path congruence.
