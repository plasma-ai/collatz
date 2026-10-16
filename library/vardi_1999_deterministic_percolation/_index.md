---
name: vardi_1999_deterministic_percolation
title: "Vardi (1999): Deterministic percolation"
desc: |
  The graph of coprime integer pairs, sites joined at distance 1, has a unique
  infinite component, and it has a positive asymptotic density, proved by an
  almost-everywhere sieve. Context for positive-density convergence: the same
  statement shape as the component of 1 in the Collatz graph.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T17:47:53Z
---

# Vardi (1999): Deterministic percolation

[[_index|..]]

[[vardi_1999_deterministic_percolation/lemma_7_1|lemma_7_1]]: Vardi's lemma that the infinite component of the coprime lattice points
contains the points (m,1) with m > 0, the points (p,n) with p prime and
p > n, and the points (m,q) with q prime, q < m < (q/2)^(20/11) and q not
dividing m.

[[vardi_1999_deterministic_percolation/proposition_3_1|proposition_3_1]]: Vardi's elementary proposition that the set R of coprime integer pairs in
the whole plane, two sites joined when at Euclidean distance 1, has exactly
one infinite component.

[[vardi_1999_deterministic_percolation/theorem_3_2|theorem_3_2]]: Vardi's main theorem that the infinite component of the set of coprime
integer pairs under distance-1 adjacency has an asymptotic density, taken
over the squares max(|m|,|n|) < R.

[[vardi_1999_deterministic_percolation/theorem_3_3|theorem_3_3]]: Vardi's theorem that the asymptotic density of the infinite component of
the coprime integer pairs under distance-1 adjacency, which exists by
Theorem 3.2, is positive.

[[vardi_1999_deterministic_percolation/theorem_3_4|theorem_3_4]]: Vardi's theorem that for any function f(R) increasing to infinity, every
point of the square B(R) outside a set of zero asymptotic density is
surrounded by a rectangle of perimeter less than f(R) whose edges lie in
the infinite component of the coprime lattice points.

***

Ilan Vardi, Deterministic percolation. Communications in Mathematical Physics
207 (1999), 43-66, DOI 10.1007/s002200050717. The copy read for this card is an
author-hosted copy of the publisher's version, which prints "© Springer-Verlag
1999" on its first page, every other right reserved.

Vardi poses percolation questions for the deterministic set R = {(m,n) in Z^2 :
gcd(m,n) = 1}, sites joined when at Euclidean distance 1, and records (p. 44)
that the connectivity of R was posed as a problem in Erdős, Gruber and Hammer,
*Lattice Points* (1989), p. 109. Densities are taken over the squares
B(R) = {max(|m|,|n|) < R} (pp. 47-48). Proposition 3.1 (p. 50) proves
elementarily that R has a unique infinite component C_infinity: the line
{(m,1) : m >= 1} meets every prime column {(p,n) : 1 <= n <= p-1}, so any
infinite component in the region {m > n} crosses one of them, and the eight
lines {(+-1,+-k)}, {(+-k,+-1)} are joined at (+-1,+-1) or through (+-1,0) and
(0,+-1), with gcd(1,0) = 1. The main results are that C_infinity has an
asymptotic density (Theorem 3.2, p. 51, proved in Section 8, pp. 64-65) and
that this density is not zero (Theorem 3.3, p. 51, proved on p. 63);
preliminary computations reported on p. 51 suggest about 96% of open sites lie
on it, and the same page proves the upper bound (1 - 1/144) 6/pi^2. Both rest on
Theorem 3.4 (p. 51): for any f increasing to infinity, every point of B(R)
outside a set of zero asymptotic density is surrounded by a rectangle of
perimeter less than f(R) whose edges lie in C_infinity, matching de Gennes'
picture of a mesh with small holes. Theorem 3.2 needs only the weaker Lemma 7.3
(p. 59): all but O(R^2/(log log R)^3) pairs of B(R) are surrounded by such a
rectangle of perimeter O((log log R)^36). Lemma 7.1 (p. 58) supplies the
starting sets: the line {(m,1) : m > 0}, the prime columns {(p,n) : p > n},
and, through the Heath-Brown–Iwaniec theorem on primes in intervals of length
y^{11/20}, the horizontal corridors {(m,q) : q < m < (q/2)^{20/11}, q not
dividing m} at prime heights q. The engine is an 'almost everywhere' sieve of
Friedlander (Theorems 5.1-5.2, p. 55), extended to intervals of general short
length in the paper's Proposition 5.1 (p. 56), together with Watt's result that
almost every interval of length y^{1/14+epsilon} contains a prime.

Source: <https://www.lix.polytechnique.fr/Labo/Ilan.Vardi/>.

**Results.**

- [[vardi_1999_deterministic_percolation/proposition_3_1|Proposition 3.1]]
  (p. 50): R has a unique infinite component.
- [[vardi_1999_deterministic_percolation/theorem_3_2|Theorem 3.2]]
  (p. 51): the infinite component of R has an asymptotic density.
- [[vardi_1999_deterministic_percolation/theorem_3_3|Theorem 3.3]]
  (p. 51): that asymptotic density is not zero.
- [[vardi_1999_deterministic_percolation/theorem_3_4|Theorem 3.4]]
  (p. 51): for any f(R) increasing to infinity, all points of B(R) outside a
  set of zero asymptotic density are surrounded by a rectangle of perimeter
  less than f(R) whose edges lie in the infinite component.
- [[vardi_1999_deterministic_percolation/lemma_7_1|Lemma 7.1]]
  (p. 58): the line at height 1, the prime columns and the corridors at prime
  heights q with q < m < (q/2)^{20/11}, q not dividing m, lie in the infinite
  component.

Read status: claims checked for the five results above, statements read clause
by clause against the print; proofs of Proposition 3.1 and Lemma 7.1 read, the
others not checked.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result.
[[../wiki/research/frontiers|The frontier map's section on positive-density convergence]]
concerns the set of starts that reach 1, the component of 1 in the Collatz
graph: [[mazur_2026_positive_density_log_time/_index|Mazur]] gives it a
positive lower natural density, and the same author's
[[mazur_2026_positive_lower_density_predecessors/_index|predecessor-density note]]
makes the starts that never reach 1 either none or of positive lower density.
Vardi proves a statement of the same shape for another deterministic
arithmetic graph: the coprime lattice points under distance-1 adjacency have a
unique infinite component
([[vardi_1999_deterministic_percolation/proposition_3_1|Proposition 3.1]])
of positive asymptotic density
([[vardi_1999_deterministic_percolation/theorem_3_2|Theorem 3.2]],
[[vardi_1999_deterministic_percolation/theorem_3_3|Theorem 3.3]]), by an
almost-everywhere sieve that surrounds all points outside a zero-density set
by short rectangles inside the component
([[vardi_1999_deterministic_percolation/theorem_3_4|Theorem 3.4]]). The graph
is not a Collatz graph and nothing transfers directly. The paper is a model of
a positive-density argument for the infinite component of an arithmetic graph,
and no lead or claim consumes it.
