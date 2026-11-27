---
name: theory/spine_potential/L10876_tilted_even_resolvent_domination/_refutation
desc: "Author argument for L10876 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10876_tilted_even_resolvent_domination/_refutation

***

Put beta=7/5, A=5/2. For n>=3 choose c_n=5 when n is odd and 7
when n is even, and set y_n=(3^n c_n+1)/8, m_n=(2y_n-1)/3.
These are positive integers; y_n=2 mod 3 and
4m_n+1=3^(n-1)c_n. The i=0 odd predecessor and the j=2 term
inside U(m_n) contribute at least c A^(n-1)y_n^(-beta) to K U(y_n),
with c>0 independent of n.

In contrast U(y_n)<=C' y_n^(-beta) uniformly. To see this, write

```text
8(2^j y_n+1)=2^j 3^n c_n+2^j+8.
```

For 0<=j<J_n=3+3^(n-1), the valuation of 2^j+8 is below n,
so it equals v_3(2^j y_n+1). The cases j=0,1,2 have valuations
2,0,1. For j>=3 it is zero when j is odd, and is
1+v_3(j-3) when j is even, by the elementary factorization of
2^(j-3)+1. Thus it grows at most logarithmically in j. The normalized
terms before J_n are bounded by a fixed summable geometric sequence
times a fixed power of j+3.

For j>=J_n use A^v_3(x)<=x^a, a=log_3 A<beta. The tail divided by
y_n^(-beta) is at most
C y_n^a rho^J_n, rho=(10/11)2^(a-beta)<1, which is uniformly bounded
because y_n is of order 3^n whereas J_n is exponential in n. This proves
the upper bound for U. The ratio K U(y_n)/U(y_n) is therefore unbounded.

The local homogeneous mean is nevertheless below one: the power-profile
estimate is at most 272/275. That mean does not control this exact
valuation spike. Exact fifth-root enclosures give ratios greater than
3 at n=6, 19 at n=8 and 30000 at n=16.

**Verification record.** Complete author refutation, tier 0. The enclosure
routine includes its infinite even tail; a finite truncation alone is not
used as an upper bound for U. This refutes the stated local profile only.
