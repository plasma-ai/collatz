---
name: theory/g0_cycles/L9063_full_divisor_edit_isolation/_proof
desc: "A distinct same-cell local edit between two ordinary words must carry the full closing divisor."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9063_full_divisor_edit_isolation/_proof

***

For w=(e_0,...,e_(K-1)), write s_i=sum_(j<i)e_j and
N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^s_i. Then
N(UV)=3^K(V)N(U)+2^A(U)N(V), and
2^e_0 N(rotation(w))=3N(w)+D(w).
Thus the full gcd with D is unchanged by rotation. For the empty word,
K=A=N=D=0. Every nonempty positive-exponent word has odd numerator and
conductor prime to six. At a closed rational point the successive odd
states have exactly the prescribed valuations.
Expanding at the common prefix and suffix gives

    N(t)-N(w)=2^A(P)*3^K(S)*(N(u')-N(u)).

The prefactor is a unit modulo D, so full ordinary closure gives
the asserted divisibility. At fixed length and total the numerator
uniquely determines the word: the two-adic valuation of
N-3^(K-1) gives the first exponent, and recursion determines all
but the last, which the fixed total supplies. At K=1 the total
already specifies the word. Hence the difference is nonzero.
Positive numerators give the strict upper inequality.

This is a bound on one contiguous window containing the changes,
not on the number of changed positions. Injectivity from length
alone would be false: words1 and2 both have numerator1. No theorem
here requires a supplier to be finite-state or controls the target
walk height of an arbitrary local edit.
