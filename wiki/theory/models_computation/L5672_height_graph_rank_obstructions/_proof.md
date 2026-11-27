---
name: theory/models_computation/L5672_height_graph_rank_obstructions/_proof
desc: "Unbounded ternary-height excursions and rigidity of continuous scale-normalized scalar ranks."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/models_computation/L5672_height_graph_rank_obstructions/_proof

## Literal integer excursions of arbitrary finite length

Fix \(N\ge1\). Put \(E_j=\lfloor\log_2(3^j)\rfloor\),
\(e_j=E_{j+1}-E_j\in\{1,2\}\), and
\(B_0=0\), \(B_{j+1}=3B_j+2^{E_j}\). The formal iterate is
\(n_j=(3^j n+B_j)/2^{E_j}\). For \(M=2^{E_N+1}\), impose
\[
3^N n+B_N\equiv2^{E_N}\pmod M,\qquad n\equiv2\pmod9.
\]
The first congruence has one odd solution class because 3 is a unit modulo
\(M\), and CRT combines it with the second into one class modulo \(9M\).
For \(j<N\), reducing the final affine numerator modulo \(2^{E_j+1}\)
leaves its prefix and just the forcing term \(3^{N-j-1}2^{E_j}\).
It follows that \(3^j n+B_j\equiv2^{E_j}\pmod{2^{E_j+1}}\).
Thus every \(n_j\) is odd and integral and the exponents are exactly \(e_j\).

Choose \(H=2\cdot3^t>\max(36M,4N)\), and the member of the CRT class
in \([H,H+9M)\). Then \(b=(2n-1)/3\) is odd, integral, coprime to
three, and \(1<b<H\), with \(C(b)=n\). For \(j>0\),
\[
1\le\frac{3^j}{2^{E_j}}<2,\qquad
0<\frac{B_j}{2^{E_j}}<\frac{2j}3.
\]
The second estimate follows by expanding \(B_j\) and bounding its \(j\)
summands by \(3^{j-1}\). Consequently
\[
n<n_j<2n+2j/3<(8/3)H<3H.
\]
This supplies one positive integer orbit for each specified horizon. No
2-adic limiting orbit or density premise is used. The prefixes have negative
conductor; the theorem does not exhibit a closed positive-conductor word.

## Continuous scalar ranks

Fix \(e\ge1\) and \(x,3x/2^e\in(0,3)\). Integers of exact valuation
\(v_2(3n+1)=e\) lie in a fixed class modulo \(2^{e+1}\). Combine this
with \(n\equiv1\pmod3\). At arbitrarily large allowed heights choose a
member of the resulting CRT class with \(n/H\to x\). Continuity gives
\[
f(3x/2^e)\le f(x).
\]
On any \([a,2a)\subset(0,3)\), choose \(e=1\) below \(4a/3\) and
\(e=2\) above it. This is multiplication by \(3/2\), normalized back
into the interval by powers of two. In logarithmic coordinates it is rotation
by \(\log_2(3/2)\) modulo one. This angle is irrational, since a rational
angle would equate a positive power of 3 with a power of 2.

For completeness, forward irrational rotation orbits are dense. Pigeonhole
among arbitrarily many multiples gives a positive iterate with displacement
arbitrarily close to zero from one side modulo one. Successive positive
multiples of that iterate move in steps of this arbitrarily small size, in one
of the two directions, and approximate every point. Along the corresponding
orbit, \(f\) is nonincreasing. A subsequence returns to its starting interior
point; continuity returns the function values to the initial value, forcing
equality at every intermediate step. Density makes \(f\) constant on the
interval. Such intervals overlap and cover \((0,3)\), giving the conclusion.

For a finite expansion, first take the height limit to prove \(f_0\)
constant. Its contribution cancels from each edge inequality. Multiply by
\(H\), repeat for \(f_1\), and continue finitely many times.

## Exact limits of the obstruction

Numerical endpoint order already fails on genuine excursions:
\(43\to65\to49\) at \(H=54\). Even following the old lower graph
to its next exit does not repair it: at \(H=162\),
\[
143\to215\to323\to485\to91\to137\to103\to155
\]
returns at 91 and then reaches the larger exit port 155.
All these coordinates are coprime to three.

The first theorem excludes only a horizon bounded independently of height.
The second concerns continuous scalar ranks satisfying every bounded integer
edge inequality. Neither excludes discontinuous arithmetic information,
nonuniform height dependence, or a full ordered-word invariant. The limiting
rotation argument also applies to `3x-1` and `5x+1` scalar ranks; it loses
the additive unit in the limit and does not exclude their actual cycles.
