---
name: theory/g0_cycles/unit_support/L7864_offset_homogenization/_proof
desc: |
  Author proof with exact hypotheses, witnesses and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7864_offset_homogenization/_proof

***

Composition of the raw equations yields

\[
 DN_0=c(C+B).
\]

All weights are positive, so $D$ is nonzero and has the sign of $c$.
The unit-offset word has the unique fixed point $x_0=cC/D$.
Rotating the same calculation to every phase proves
$0<x_i\le N_i$. If some $g_i>1$, the rotated offset excess is positive
at every phase, so every inequality is strict. This holds for either
sign; positivity alone supplies no sign separator.

The reduced denominator of $cC/D$ is
$|D|/\gcd(|D|,C)=|D|/\gcd(|D|,B)$ because
$C\equiv-B\pmod D$. Since $\gcd(D,2m)=1$, rotation multiplies the
unit-word numerator modulo $D$ by a unit, so this denominator is the
same at every phase. If just one offset is $g>1$, then
$B=m^u2^v(g-1)$ for nonnegative integers $u,v$, and its weight is
invertible modulo $D$. This proves the single-offset criterion.

## Fixed-chord winding

Suppose the raw loop consists of one accepted chord with offset $g>1$
and ordinary portions of an actual unit source cycle of length $k$ and
exponent total $A$. Insert $t$ complete source periods at a source
vertex. The new conductor is

\[
 D_t=2^{E+tA}-m^{r+tk}.
\]

There is still exactly one exceptional offset, so integrality requires
and is equivalent to $|D_t|\mid g-1$. For $c=1$,

\[
 D_{t+1}=2^A D_t+m^{r+tk}(2^A-m^k)>2^A D_t>0.
\]

For $c=-1$ both conductors are negative, and

\[
 |D_{t+1}|=m^k|D_t|+2^{E+tA}(m^k-2^A)>m^k|D_t|.
\]

Therefore only finitely many $t$ have $|D_t|\le g-1$, a necessary
condition for integrality. There are none when $|D_0|>g-1$.
This is not a prohibition of a useful accepted value among the finite
possibilities, of another chord, or of several exceptional offsets.

## Ordinary-source counterexample to the automatic repair

The raw loop exhibited by
[[theory/g0_cycles/unit_support/L7863_endpoint_contraction/_index|L7863's
actual endpoint contraction]] has

\[
 N=(143,215,323,485,91),\quad e=(1,1,1,4,1),\quad
 g=(1,1,1,1,13).
\]

Here $D=13$, $C=323$, $B=1536$, and its unit-offset rational cycle is

\[
 (323,491,743,1121,211)/13.
\]

The raw support including $2,3$ is
$\{2,3,5,7,11,13,17,19,43,97\}$. The new numerator primes
$59,211,491,743$ lie outside it, even though the denominator prime
$13$ was already present. Thus rational descent alone preserves neither
ordinary integrality nor prime support. Clearing denominators restores
integer offset $13$, not offset $1$.

For the separate offset-$47$ control, $N=(65,121,205,331)$,
$e=(1,1,1,4)$, $g_i=47$, $D=47$, and $B=2990$ give the common
denominator $47$. Every integer unit control instead has $B=0$ and
retains its original cycle. No control cycle is excluded by these
identities.
