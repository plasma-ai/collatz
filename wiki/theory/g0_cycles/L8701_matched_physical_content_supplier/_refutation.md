---
name: theory/g0_cycles/L8701_matched_physical_content_supplier/_refutation
desc: "A full matched rational source survives every proper physical segment comparison at threshold one."
created: 2026-10-28T23:06:56Z
updated: 2026-10-29T00:49:17Z
---

# theory/g0_cycles/L8701_matched_physical_content_supplier/_refutation

The exact padding word is the integer list
`matched_physical_counterexample` in
`wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/assets/fixtures.json`.
It has 179 entries and sum 508. No search is required to check it.

For a padding $a$, compose the canonical map

$$P_a(X)=\frac{3^{a+4}(X+1)+2^{a+1}}{2^{a+8}}.$$

The word gives $(\ell,e)=(1224,1940)$ and
$\Phi(X)=(3^\ell X+C)/2^e$. Set $D=2^e-3^\ell$ and $G=(C+D)/258$.
The exact computations give $D>0$, $43\mid D$, $43^2\nmid D$, and
$43\nmid G$. Thus the source is in the claimed exact branch.

Build its two physical halves by replacing the $i$th padding by $1^{a_i}$
followed alternately by $(3,1,2,1)$ and $(1,2,1,5)$, interchanging them
in the second half. Starting at $C/D$, these are literal unit rows
$2^{f_i}x_{i+1}=3x_i+1$ throughout. They close after 2448 odd steps,
with exponent sum 3880, and their 2448 values are distinct. At every
return boundary the two opposite values are $X,2X+1$. This checks the
actual matching, not merely the canonical return composition.

Writing the values as $n_i/q$ in one reduced denominator, the replay
checks that $q$ has 1925 bits and that

$$
1154<\min_i n_i/q<1155,\qquad
102354929810<\max_i n_i/q<102354929811.
$$

For completeness, form the affine prefixes of two whole physical laps:

$$
C_0=S_0=0,\quad C_{j+1}=3C_j+2^{S_j},\quad S_{j+1}=S_j+f_j.
$$

For every $0\leq i<2448$ and $1\leq r<2448$, the actual cyclic
segment has

$$
s=S_{i+r}-S_i,\quad
C_{i,r}=\frac{C_{i+r}-3^r C_i}{2^{S_i}},\quad
g_{i,r}=\gcd(C_{i,r},2^s-3^r).
$$

The numerator in the middle expression is divisible by $2^{S_i}$ by
affine composition. The executable replay checks the strict integer
comparison

$$
5|n_{i+r\bmod2448}-n_i|>6qg_{i,r}
$$

for all $2448\cdot2447=5990256$ ordered proper segments. Hence none
has $0<|x_{i+r}-x_i|<g_{i,r}$. The minimum ratio is attained at
$i=300$, $r=1265$, $s=2005$, $g=191$, and lies strictly between
$1216/1000$ and $1217/1000$. This also supplies an explicit index check
on the exhaustive coverage.

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|full replay]]
reconstructs the literal source, all domain conditions, and every
comparison from the retained word. It uses integer arithmetic and
explicit failure checks, including under Python optimization. Native
signed and changed-forcing cycles retain their own coefficients in the
same entry point.

This is a refutation of the rational supplier only. The segment-content
divisibility consumer for ordinary integers remains valid. Clearing this
source's denominator changes the full forcing to $q$ and does not create
a unit integer cycle.

The ratio interval also makes the scope explicit: this source does have
a segment with $0<|y-x|<2g_P$. The parity refinement and the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/coupled_segments|matched coupled repair]]
are not contradicted by this threshold-one refutation.
