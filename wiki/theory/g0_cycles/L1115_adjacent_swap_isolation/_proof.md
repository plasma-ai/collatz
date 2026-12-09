---
name: theory/g0_cycles/L1115_adjacent_swap_isolation/_proof
desc: "A narrow integer interval can contain no two bounded parity paths related by one cyclic adjacent swap."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L1115_adjacent_swap_isolation/_proof

***

Let a and b have opposite adjacent bits at positions j,j+1, first with
\(0\le j\le N-2\). Their first j parities agree, so
\(2^j\mid a-b\). Since they are distinct and \(|a-b|\le W\),
\(j\le L\). Write s for the common prefix weight and t for the
common suffix weight after the swapped pair; then \(K=s+1+t\).
The affine numerator difference for u10v versus u01v is
\(-f2^j m^t\). Subtracting the two integer endpoint formulas and
dividing the congruence by the odd factor \(m^t\) yields

\[
2^N\mid m^{s+1}(a-b)\mathbin{\pm}f2^j.
\]

This integer cannot vanish: m divides its first term but not
\(f2^j\). Yet its absolute value is at most

\[
m^{s+1}|a-b|+2^j\le m^{L+1}W+2^L<2^N,
\]

a contradiction. Literal unit forcing is used in both the nonvanishing
argument and this size bound. Oddness of m supplies the parity-prefix
bijection and permits cancellation modulo a power of two. (In the (3, +1) shortcut case, this is the parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

For a swap at the last/first pair, T(a) and T(b) share their first N-2
parities. Both lie in I, so they are congruent modulo \(2^{N-2}\)
and differ by at most W. The second hypothesis forces equality. Their
remaining last parity must then agree, contrary to the swap. This is
where an intermediate height constraint, rather than only endpoint
heights, is needed.

At (35,20), \(W=3698,L=11\) and

\[
3^{12}3698+2^{11}=1965270866<34359738368=2^{35},
\qquad3698<2^{33}.
\]

The theorem therefore applies to the entire bounded cell. Exact
enumeration gives 192 starts and no cyclic adjacent-swap edge. The
specific 2290-to-242 word has 20 distinct neighboring words, none
admissible. These are direct operation checks, not a uniform cycle claim.

The positive 3x-1 control through 5 has two admissible swapped words,
both rotations. Its control through 17 has none; negating it gives
the same result for negative 3x+1. The 5x+1 controls through 13 and
17 each have one admissible nonrotated neighbor. None satisfies both
isolation hypotheses. The trivial 3x+1 control is retained as well.
