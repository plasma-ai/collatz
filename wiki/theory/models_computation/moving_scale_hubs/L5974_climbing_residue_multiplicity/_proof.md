---
name: theory/models_computation/moving_scale_hubs/L5974_climbing_residue_multiplicity/_proof
title: "Climbing parity residues have unbounded ordinary first-hit multiplicity \u2014 proof"
desc: "Common inverse-word residues can contain arbitrarily many distinct positive first hitters, even when the word multiplier is expanding."
created: 2026-10-27T08:45:00Z
updated: 2026-12-09T08:21:53Z
---

# Climbing parity residues have unbounded ordinary first-hit multiplicity — proof

***

For a word of length \(t\) and odd count \(o\), write its exact affine
formula as \(2^t v=3^o n+c\). The
[[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_index|finite parity bijection]]
ensures that an integer \(n\) satisfying its residue modulo \(2^t\)
realizes the word. In particular a positive integral solution of this affine
equation realizes that word, because \(3^o\) is invertible modulo \(2^t\). (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

For a prescribed \(m\), put \(t_0=2m-1\). The \(m\) words with their
single odd bit at position \(2i\), \(0\le i<m\), have constants
\(c_i=4^i\), all congruent to 1 modulo 3. Append \(s\) odd bits, large
enough that \(3^{s+1}>2^{t_0+s}\). The new constants are

\[
c'_i=3^s4^i+2^{t_0}(3^s-2^s).
\]

They are distinct and congruent modulo \(3^{s+1}\). The resulting words
have common \(t=t_0+s\), \(o=s+1\). Choose arbitrarily large positive
\(v\) satisfying \(2^tv\equiv c'_i\pmod{3^o}\). Then
\(n_i=(2^tv-c'_i)/3^o\) are distinct positive ordinary integers less than
\(v\), realizing the required words. For any premature time \(j<t\),
the equality \(T^j(n_i)=v\) is an affine equation in \(v\) with nonzero
linear coefficient: its remaining nonempty suffix cannot have multiplier
one, since \(3^a\ne2^b\) for positive suffix length \(b\). Excluding
these finitely many endpoints makes every terminal hit the first hit.

For the quantitative assertion, fix even count \(e\). At base odd count
\(o\), pigeonhole over the \(3^o\) residues yields multiplicity at least
\(a_o=\binom{e+o}{e}/3^o\). The generating-series identity gives

\[
\sum_{o\ge0}a_o=(3/2)^{e+1}.
\]

For \(o\ge2e\), \(a_{o+1}/a_o=(e+o+1)/(3o+3)<1/2\). Hence the
whole sum is at most \((2e+2)\max_{0\le o\le2e}a_o\). Choose that
\(o\) and a residue attaining at least its average. Append enough odd
bits to make the multiplier expanding, without changing the even count.
Congruences are preserved because the constants are multiplied by \(3^s\)
and acquire the same appended term. Distinct fixed-length words have distinct
constants: equal constants would give equal input residues modulo \(2^t\),
contradicting parity bijectivity. The same large-endpoint construction and
finite premature-hit exclusion therefore give the claimed number of distinct
ordinary first hitters.

Negating constants gives the corresponding ternary-minus construction. For
multiplier five, use one-odd positions \(4i\), because \(2^4\equiv1\pmod5\),
and append enough odd bits in the same way. The retained finite controls
check these variants. None is an infinite divergent-orbit assertion.
