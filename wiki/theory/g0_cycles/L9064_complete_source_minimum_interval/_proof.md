---
name: theory/g0_cycles/L9064_complete_source_minimum_interval/_proof
desc: "A complete finite minimum interval enumerates all same-cell targets whose numerator contains a fixed full gcd."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9064_complete_source_minimum_interval/_proof

***

For w=(e_0,...,e_(K-1)), write s_i=sum_(j<i)e_j and
N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^s_i. Then
N(UV)=3^K(V)N(U)+2^A(U)N(V), and
2^e_0 N(rotation(w))=3N(w)+D(w).
Thus the full gcd with D is unchanged by rotation. For the empty word,
K=A=N=D=0. Every nonempty positive-exponent word has odd numerator and
conductor prime to six. At a closed rational point the successive odd
states have exactly the prescribed valuations.
The identity D z=delta N(t) shows that G|N(t) is exactly integral
closure for the native 3z+delta map. Since N(t) and G are odd,
every phase z=N(t)/G is odd; the rotated identity transports the
whole source. Conversely an exact native closed path gives this
identity. For minimum m, the product of its K equations gives

    log(2^A/3^K)=sum_i log(1+delta/(3z_i))<delta K/(3m).

Since log(2^A/3^K)>=D/2^A, we have 3Dm<delta K2^A.
Integer arithmetic gives the stated B. Every target necklace has
a cut at its minimum, so the algorithm finds it. Rejecting a
smaller state cannot discard that cut. Earlier closure is allowed
and repeated for all K steps. Finally N(t)=Gm at that cut, so
gcd(N(t),D)=G*gcd(m,delta).

For a fixed original ordinary source delta=1. For rational tests
the actual delta is retained: clearing it does not make a unit
ordinary source. The 22 retained binary controls have complete
target intervals in13 (K,A,delta) cells, largest cap21845; every
one has a nonbinary exact-G target and a smaller-minimum target.
The input list came from a bounded discovery and is not an
exhaustive source census. The construction itself proves no target
nonemptiness beyond the original source.
