---
name: theory/g0_cycles/L2101_excursion_affine_boundary_equation/_proof
desc: "Exact returning-height forcing defect and affine boundary transport, with a conditional closed-target integrality criterion. Argument and limits."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2101_excursion_affine_boundary_equation/_proof

***

## Block identity and the changing-value boundary

Let $A_j=\sum_{i<j}\alpha_i$. Direct unrolling gives
$2^AS_n=3^nS_0+F$. Since the prefix sums for $\beta$ are
$A_j+H_j-H_0$, in fact

$$F=\rho(\alpha)+2^{H_0}\rho(\beta)$$

for every block. When $H_n=H_0=b$, the words have the same total, and
comparison with the literal $\alpha$ trajectory from $S_0/(1+2^b)$ gives
the claimed source-independent defect. For a nonreturning block, with
$Q_i=1+2^{H_i}$, the complete comparison is instead

$$
\delta=\frac{3^nS_0}{2^A}(Q_0^{-1}-Q_n^{-1})
       +\frac{\rho(\alpha)-F/Q_n}{2^A}.
$$

Its first term cannot be discarded.

Substitute $Z_0=(2^dS_0-c)/N$ and $Z_n=(2^{d'}S_n-c')/N$ into
$2^BZ_n=3^nZ_0+\rho(v)$. Matching the coefficient of $S_0$ and then
the constant term yields exactly

$$d'=d+A-B,\qquad 2^Bc'=3^nc+2^dF-N\rho(v).$$

The returning case gives the stated offset equation. This is a
coefficientwise identity; it does not force $c=0$.

## A nonzero offset on an ordinary integer excursion

Take

$$
\alpha=(1,2,1,1),\quad \beta=(2,1,1,1),\quad
H=(3,4,3,3,3),\quad v=(1,1,1,2).
$$

Here $F=909$, $\rho(v)=65$, and
$909=17\cdot65+(32-81)\cdot4$. The correction has
$N=17$, $d=(0,0,1,1,0)$ and $c=(4,2,3,5,4)$.
It is realized by these positive odd integer local paths:

| Phase | $x$ | $y$ | $S=x+2^Hy$ | $Z$ |
|---|---:|---:|---:|---:|
| 0 | 8027 | 1001 | 16035 | 943 |
| 1 | 12041 | 751 | 24057 | 1415 |
| 2 | 9031 | 1127 | 18047 | 2123 |
| 3 | 13547 | 1691 | 27075 | 3185 |
| 4 | 20321 | 2537 | 40617 | 2389 |

The exact source exponent lists are $\alpha,\beta$, and the target list is
$v$. The unchanged average would require numerator $909/9=101$; the four
positive length-four, total-five numerators are $65,73,85,103$.
Thus the example repairs a changed-value boundary and does not contradict
the unchanged-average obstruction in
[[theory/g0_cycles/L1078_common_one_padding_obstruction/_index|L1078]].
That claim is a scope comparison, not a premise of this proof.

This particular repair does not close by simply retaining the source letters
on a constant-height-three complement followed by a reversal $3\to-3$.
On that complement $d=0$, $N=17$, and
$c'=(3c-8)/2^e$ for $e\ge1$. Starting at $c=4$ gives $c'\le2$, and
$c<4$ implies $c'<4$. A nonempty complement therefore cannot return to 4.
This rules out that gluing prescription, not all corrections.

## Closed denominator criterion and primitive period

At a closed half boundary set $B_S=DS_0$. The transport equation reads

$$2^{d_0}B_S=N\rho(v)+Dc_0.$$

Consequently the target starting value $\rho(v)/D=(2^{d_0}S_0-c_0)/N$
has reduced denominator dividing both $D$ and a power of two times $N$.
Since $D$ is odd and $\gcd(D,N)=1$, it is an integer.
Each rotation has positive odd numerator and denominator $D$, so the
rational cycle is positive. Starting from an integer, the recurrence and
odd denominators make every rotation an odd integer with exactly the stated
valuation. Its primitive odd period is at most $t$.

For a nontrivial positive integer source cycle, every value exceeds 1.
Multiplication of its $2t$ equations gives

$$2^{2a}=\prod_{i<2t}(3+1/x_i)<4^{2t},\qquad a<2t.$$

An integer target containing 1 must stay at 1 under the accelerated map,
so its word would consist of $t$ letters equal to 2, contrary to $a<2t$.
Thus the decrease is below the original primitive length $2t$, with no
nontrivial target lift through 1.

## Remaining selection obligation

The criterion consumes a closed correction and a positive target word;
it does not select them. If $N$ and $D$ share an odd factor, it yields only
$D\mid N\rho(v)$ after clearing powers of two. The missing valuation of
$\rho(v)$ is not licensed by division. No local boundary identity supplies
that valuation or compatibility around the source.
