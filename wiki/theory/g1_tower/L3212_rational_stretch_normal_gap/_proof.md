---
name: theory/g1_tower/L3212_rational_stretch_normal_gap/_proof
desc: Low-degree rows exclude interior balance; cross determinants and coprimality force balance at both endpoints.
tags: []
sources: []
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T13:27:35Z
---

# theory/g1_tower/L3212_rational_stretch_normal_gap/_proof

***

Use the [claim's notation](_index.md). For \(2r<N\le K\), the row \((P,B)\)
belongs to \(M_N\) and has degree \(r<N/2\). For \(K<N<2(K-r)\), the row
\(q^{N-K}(P,B)\) belongs to \(M_N\) and has degree
\(N-K+r<N/2\). Predictable degree excludes normality in both cases.

At \(N=2r\), suppose \((A,C)\in M_N\) has degree below \(r\). Its cross
determinant \(AB-PC\) has degree below \(2r\) and order at least \(2r\):

$$
AB-PC=P(Af-C)-A(Pf-B).
$$

It is therefore zero. Since \(P,B\) are coprime, \((A,C)=h(P,B)\) for
a polynomial \(h\), impossible for a nonzero row of degree below \(r\).
The sum of the two reduced degrees is \(2r\), so both equal \(r\).

At \(N=2(K-r)>K\), suppose a nonzero row in \(M_N\) has degree below
\(K-r\). The same cross determinant has degree below \(K\) and order at
least \(K\), hence is zero. Again the row is \(h(P,B)\). Its discrepancy
has order \(K+\operatorname{ord}_q h\), so membership in \(M_N\) forces
\(\operatorname{ord}_q h\ge N-K=K-2r\). Its degree is consequently at least
\(K-2r+r=K-r\), a contradiction. The degree sum now forces both reduced
degrees to be \(K-r\). This proves both endpoint and interior assertions.
