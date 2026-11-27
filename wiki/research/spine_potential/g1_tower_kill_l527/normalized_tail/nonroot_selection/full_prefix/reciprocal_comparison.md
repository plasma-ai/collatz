---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/reciprocal_comparison
desc: "Primitive reciprocal clearing and full contact-ray costs at the same original bank expose an old-prefix factor and a fixed-ray precision limit."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/reciprocal_comparison

***

The two constructions below use the same original source and bank.
Their image lattices and cost functions are not identified.
The interpolation identity is derived here; the numerical comparisons
are exact finite author checks with logarithms only as diagnostics.

## Primitive interpolation with every divisor retained

Let \(Q_0,\ldots,Q_{k-1}\) be distinct rational poles, and let
\(G\in\mathbb Z[M]\) be primitive with degree at most \(k-1\).
Put
\[
 r_i=\frac{G(-Q_i)}{\prod_{j\ne i}(Q_j-Q_i)},\quad
 L=\operatorname{lcm}_i\operatorname{den}(r_i),\quad
 h=\gcd_i(Lr_i),\quad c_i=Lr_i/h,\quad\kappa=L/h.
\]
For a nonzero \(G\), the residue vector is nonzero, so \(h>0\).
Then
\[
 \sum_i\frac{c_i}{M+Q_i}
   =\frac{\kappa G(M)}{\prod_i(M+Q_i)}.                \tag{1}
\]
Indeed after multiplication by the denominator, both polynomials
have degree at most \(k-1\) and agree at the \(k\) points
\(-Q_i\). The denominator lcm is the least positive integer
multiplier clearing all raw residues, and division by \(h\) makes
the integral vector primitive. The primitive multiplier
\(\kappa\) can be rational. Neither odd content nor the reduced
denominator of the final value is discarded.

For a reset \(Y=2^{d_0}M\), the full original-source poles are
\(Q_i=S_i/2^{d_0}\), taken at every distinct source deposit of
the specified window, including \(Q_0\). Transforming a direction
\(uY+v\) to a primitive polynomial in \(M\) also divides
\(\gcd(2^{d_0}u,v)\). Its even valuation is paid separately.

## The packet direction is an old-prefix factor

Use the complete positive-three source
\[
 f=3q+4q^n+8q^{n+1}\pmod{q^{2n}},
\]
and extend the finite word with its next deposit at ordinal
\(2n+1\). Compute the least admissible positive integer realizer
of that entire word and replay every letter. Its initial depth is
one, so \(Y=2M\). The short contact direction \((1,2)\)
becomes \(G(M)=M+1\).
The full original-reset poles are
\[
 Q_0=0,\quad Q_1=1,\quad
 Q_2=1+\frac{2^{n+1}}{3^n},\quad
 Q_3=Q_2+\frac{2^{n+3}}{3^{n+1}}.
\]
Thus \(G(-Q_1)=0\). It cancels the old prefix pole \(Q_1\),
and leaves a three-residue circuit. It is not a fresh numerator.

Writing \(A=2^{n+1}/3^n\) and \(C=2^{n+3}/3^{n+1}\), the
nonzero raw residues are
\[
 r_0=1/(Q_2Q_3),\qquad r_2=-1/(Q_2C),\qquad
 r_3=1/(Q_3C).
\]
Their valuations are \(0,-n-3,-n-3\), respectively.
Hence \(v_2(\kappa)=n+3\).
The complete finite-word gaps give
\[
 (v_2(M+Q_i))_{i=0}^3=(0,n+1,n+3,2n+4).
\]
Equation (1) therefore has exact image valuation \(-2n-4\).

[[theory/g1_tower/L3378_prefix_contact_cancellation/_index|L3378's complete packet lift]]
gives the saturated ray \(2^{n+2}(1,2)\); its odd factor three
is removed in the complete saturation. Uniform contact precision
is \(E=2n+2\). Dividing the ray and then the reset factor two
leaves conservative uniform precision \(n-1\), whereas the exact
primitive value \(M+1\) has valuation \(n+1\).
Even division has not preserved the original \(E\).
At the following three orders the exact lattice calculation also
verifies that the displayed ray multiplier is minimal.

| \(n\) | Verified reset bank \(M\) | Contact primitive one-norm log | Primitive residue maximum bits | Reciprocal paid-price log |
| --- | --- | --- | --- | --- |
| 6 | 1407 | 1.551 | 12 | 36.99 |
| 12 | 1664114687 | 1.755 | 21 | 109.18 |
| 24 | 11228356188045311 | 1.806 | 40 | 198.24 |

The reciprocal price here is the largest absolute primitive residue
times the outside part of the reduced denominator of (1), after
removing factors two and three. These numbers compare two explicit
lifts; they are not a norm equivalence.

## One unchanged actual bank prices a fixed ray

Now keep the actual source from seed \(27\): \(Y=28\),
\(d_0=2\), \(M=7\). The same direction becomes
\[
 Y+2=2(2M+1),\qquad G(7)=15,\qquad v_2(G(7))=0.
\]
More generally, at any fixed actual bank with \(Y+2\ne0\),
uniform precision implies
\[
 m(1,2)\in\Lambda_E
 \ \Longrightarrow\ v_2(m)\ge E-v_2(Y+2).             \tag{2}
\]
Thus dividing this fixed ray cannot create increasing primitive
precision at that bank.

The exact tests retain every source coefficient and distinct
original pole through ordinal \(2n-1\).

| \(n\) | \(E\) | Minimal contact multiplier valuation | Uniform precision after ray and reset division | \(v_2(\kappa)\) in (1) | Primitive residue maximum bits |
| --- | --- | --- | --- | --- | --- |
| 8 | 18 | 21 | -4 | 40 | 81 |
| 16 | 37 | 41 | -5 | 176 | 641 |
| 24 | 58 | 64 | -7 | 990 | 7031 |

Negative conservative precision means no positive dyadic precision
is certified by that division. The primitive polynomial value stays
the same odd number \(15\). This prices a fixed numerator, not all
source-selected varying numerators.

The signed-three packet gives \(M-1\), whose root \(M=1\)
must remain admissible. Five gives direction \((5,6)\) and
primitive polynomial \(5M+3\), with \(Y=2M\equiv1\bmod3\).
All three controls run through (1), the contact lift and the full
content calculation. No positive-three asymptotic estimate is
transported solely from interpolation.

The comparison leaves a precise repair: vary the nonroot numerator
with the unchanged source and jointly estimate its actual precision,
contact lift, primitive reciprocal clearing and outside denominator.
No such cofinal estimate is proved. The original guard
\(\Delta(s)=9(s-7)/4096\) and its root \(M=1,Y=8,s=7\)
belong to their original family and remain unchanged.
