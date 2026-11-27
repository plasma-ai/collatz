---
name: theory/g0_cycles/L9069_bounded_cyclic_carry_descent/_proof
desc: "A closed bounded integer carry constructs a strict same-cell target from a complete binary source."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9069_bounded_cyclic_carry_descent/_proof

***

For w=(e_0,...,e_(K-1)), write s_i=sum_(j<i)e_j and
N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^s_i. Then
N(UV)=3^K(V)N(U)+2^A(U)N(V), and
2^e_0 N(rotation(w))=3N(w)+D(w).
Thus the full gcd with D is unchanged by rotation. For the empty word,
K=A=N=D=0. Every nonempty positive-exponent word has odd numerator and
conductor prime to six. At a closed rational point the successive odd
states have exactly the prescribed valuations.
Since X_0 is odd, the finite seed set is4,8,...,2(X_0-1).
At each phase the source exponent determines the next carry
uniquely; reject nonintegrality, nonpositivity or residue2 modulo4.
Closure is checked after exactly the original K steps.

Because p_0=p_K=0, sum f_i=A. For e_i=1, p_i=0 cannot give
p_(i+1)=1: c_i is divisible by4 and3c_i/2 is even. Therefore
every f_i>=1. If p_i=0, Y_i=X_i-c_i/2 is odd integral; if
p_i=1, Y_i=2X_i-c_i is odd integral. Positivity propagates from
0<c_0<2X_0, using the actual source equation:

    2^e_i(2X_(i+1)-c_(i+1))
      =3(2X_i-c_i)+delta*(2-p_i)>0.

Substitution gives3Y_i+delta=2^f_i Y_(i+1). Thus the entire
target is closed, with exact valuations and positive odd integer
phases. At the minimum cut Y_0=X_0-c_0/2<X_0.

A binary source has b=A-K. Any positive-exponent same-cell target
has b<=A-K. A target exponent3 lowers b; otherwise its smaller
value at this cut lowers its actual minimum. A shorter primitive
target root lowers E first. This is a strict lexicographic comparison
on the original primitive source, with minima divided by the same
delta. Only when delta=1 is it a well-founded rank on ordinary
positive integer cycles.

The target fixed-point equation yields N(f)=G Y_0, so its gcd is
G*gcd(Y_0,delta). For the converse, write the target prefix totals
as s'_i=s_i-p_i. Substituting
c_i=2X_i-2^(1-p_i)Y_i into the two complete orbit equations gives
the carry recurrence. Smaller value gives c_0>0; positivity of
delta propagates that inequality. Odd Y_i gives the stated parity
restrictions, and positive Y_i gives c_i<2X_i. Closure is retained.

Native positive3x-1 has negative forcing, so this positive-carry
propagation does not apply. Positive binary5x+1 words have
2^A<=4^K<5^K and cannot be positive sources. Negative3x+1 fails
the positive source domain. The positive unit and its word22
presentation have X_0=1 and an empty nonzero seed set.

The missing input is existence of a nonzero closed carry, or an
ordinary contradiction, on a globally least nontrivial ordinary
binary source. It must use delta=1 and all rows of that one source.
Neither this construction nor the finite successes proves that input.
