---
name: theory/g0_cycles/L2160_bounded_weight_gap_rounding/_proof
desc: >-
  Proves the coefficient-step saturation lemma for every division modulus
  and applies it to exact ordered transport rows of the 306-state fixture.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:17:24Z
---

# theory/g0_cycles/L2160_bounded_weight_gap_rounding/_proof

## Coefficient-step lemma

Use the notation in the [statement](_index.md). Fix $d\ge2$ and put
$r_j=a_j\bmod d$ and $s=b\bmod d$.

If $d\le B$, a nonzero $r_j$ gives
$\sum r_jx_j\ge B\ge d-1\ge s$. If every $r_j$ vanishes,
write $x_j=N_j/D$ and multiply $a\cdot x=b$ by $D$.
It gives $d\mid bD$. The assumed coprimality gives $d\mid b$,
so $s=0$ and the inequality again holds.

Suppose $d>B$. If every coefficient lies in $[0,d)$, then
$\sum r_jx_j=a\cdot x=b\ge0$, and $b\ge b\bmod d$.
Otherwise the sequence $a_0,\ldots,a_{n-1},a_n=0$, whose steps have
absolute size at most $B$, has one of the following entries:

- If some entry is negative, follow it to the first nonnegative entry.
  The last negative entry belongs to $[-B,-1]$.
- If no entry is negative and some entry is at least $d$, follow that
  entry to the first entry below $d$. The latter belongs to
  $[d-B,d-1]$. It is not the appended terminal zero, since $d>B$.

In either case an actual coefficient has residue at least $d-B$.
Its contribution alone is at least $B(d-B)\ge d-1$, because

\[
 B(d-B)-(d-1)=(B-1)(d-B-1)\ge0.
\]

All other contributions are nonnegative. This proves the lemma for every
$d$, with no upper bound on the coefficients themselves. $\square$

## Transport specialization

Let $my_i+c=2^{e_i}y_{\pi(i)}$, with $m,c$ odd, $m>0$, and
$\pi$ a permutation of $0,\ldots,K-1$. In ordered gap coordinates put

\[
 y_i=2x_0+2i+1+2\sum_{j=1}^{i}x_j.
\]

The exact row $A_i x=b_i$ has

\[
 A_{i0}=2^{e_i}-m,\qquad
 A_{ij}=2^{e_i}\mathbf1_{j\le\pi(i)}-m\mathbf1_{j\le i}\quad(j\ge1),
\]

\[
 b_i=(m+c-2^{e_i})/2-\sum_{j=1}^{K-1}A_{ij}\in\mathbb Z.
\]

For integer multipliers $w_i$, the aggregate coefficient $a_j$ is the
suffix sum, starting at $j$, of the coefficients in the unshifted rank
variables $(y_i-1)/2$. Consequently, with $a_K=0$,

\[
 a_j-a_{j+1}=2^{e_{\pi^{-1}(j)}}w_{\pi^{-1}(j)}-mw_j.
\]

If $|w_i|\le W$ and $e_i\le E$, the absolute size is at most
$(2^E+m)W$. Thus the lemma applies simultaneously to every such multiplier
vector when its common hypotheses hold with $B=(2^E+m)W$.
The aggregate right side is integral. The proof permits negative multipliers
because the inputs are equalities, not one-sided inequalities.

## The exact fixture

Take the exponent list in the statement and reconstruct its rational cycle
by the affine recurrence. The
[[research/g0_cycles/ordered_gap_transport/evidence/_index|exact fixture checker]]
checks its literal rows and 306 distinct positive states, which establish
least period 306. After sorting, it certifies

\[
 72058<y_0<72059,\qquad
 163<\min_{j\ge1}(y_j-y_{j-1})<164,
 \qquad 80<\min_jx_j<81.
\]

The common reduced denominator $D>1$ is coprime to every integer from 2
through 81. These are finite, exact integer comparisons and gcd checks;
the denominator and states are recomputed, not loaded as success data.
There are only exponents 1 and 2. For $W=11$ choose
$B=(4+3)11=77$. Every hypothesis of the lemma holds, proving the stated
infinite family of passing cuts.

The rational coordinate construction is only a witness for this obstruction.
It is not proposed as an integer-cycle exclusion. In particular, full-cycle
elimination with very large multipliers isolates the noninteger coordinate
and yields a violated cut; the evidence exercises that boundary separately.
