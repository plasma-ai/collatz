---
name: theory/g0_cycles/L1116_repeated_prefix_overflow/_proof
desc: "Opposite extensions of one long parity prefix force a canonical factor above the height window, uniformly for a structured three-block family."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L1116_repeated_prefix_overflow/_proof

***

Let R be the canonical starting residue for u modulo \(2^{\ell}\).
The two lifts R and \(R+2^{\ell}\) have the same first ell parities.
If u has t odd bits, their endpoints after ell steps differ by \(3^t\),
which is odd. Their next parities are therefore opposite. The canonical
residues of u0 and u1 are exactly these two lifts. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) An actual positive
integer start is its canonical residue plus a nonnegative multiple of
\(2^{\ell+1}\); hence the larger lift cannot occur below B if
\(2^{\ell}\ge B\).

For the structured family, put \(L=r+h\), \(A=(3/2)^r\) and
\(\alpha=3^r/2^L<1\). Its primitive word is V^3 followed by one
extra zero. The unique longer zero run proves primitivity. Minimality
of h gives \(h\le r-1\) for r>=3, hence N<2K, and
\(D/2^N=1-\alpha^3/2>1/2\). Thus

\[
U=\frac{A^3-1}{1-\alpha^3/2}<2(A^3-1),\qquad
B\le U+1<2A^3<9^r<2^{2L}.
\]

The middle strict comparison is \(2<(8/3)^r\). The word has the
two proper factors \(V^2 1\) and \(V^2 0\), of common length
\(2L+1<N=3L+1\), at phases 0 and L. The first part of the theorem
therefore gives the overflow.

The choice is constructive. Compute the canonical residue R for
\(V^2\), and let epsilon be the parity of \(T^{2L}(R)\). Select
\(V^2(1-\mathrm{epsilon})\). Its canonical residue is
\(R+2^{2L}>B\). This uses only one prefix recurrence and one
next-parity calculation. No test of full D-divisibility is required.

For r=3,4,8,16,32 the resulting lengths are 11,15,27,53,103.
They need not be shortest overflowing factors: the separately checked
minimal lengths are 6,8,15,28,55. The uniform proof is independent
of either finite list and uses no logarithmic-forms input.

The parity-prefix lifting argument also holds for odd multipliers and
either unit forcing sign, with the appropriate actual height interval.
The literal controls do not have a repeated prefix long enough for
the asserted positive-height exclusion. Its usefulness comes from the
specific repeated structure of V^3 0, not a universal sign distinction.
