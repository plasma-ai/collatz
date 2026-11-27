---
name: theory/models_computation/pair_trace/L7820_guarded_refund_comparison/_proof
desc: "Proof of L7820 with complete source, interval and standing qualifications."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7820_guarded_refund_comparison/_proof

***

## Complete donor words

Write \(4z+1=a3^k\), with \(a\) odd and coprime to 3. For
\(1\le j\le k\), set \(u_j=2^ja3^{k-j}-1\) and lift it by the least
power \(2^{m_j}\) reaching \(4z\). Its source lies in \([4z,8z)\).
The actual word \(0^{m_j}1^j00\) halves to \(u_j\), rises through \(j\)
odd steps to \(4z\), then halves twice. It never exceeds its source.
Both affine coordinates are retained:

\[
h_j=\frac{3^j}{2^{m_j+j+2}},\quad
b_j=2^{m_j}(3^j-2^j),\quad
2^{m_j+j+2}z=3^jy_j+b_j.
\]

Omit any word hitting \(z\) earlier. Distinct \(j\) have distinct odd
parts, since \(v_2(u_j+1)=j\), and a kept odd part cannot be that of
\(z\). Each kept family's dyadic ancestors contribute exactly
\((4/3)h_j^2\), disjointly from each other and from the dyadic family of
\(z\). All these sources have discount one under any record-only scheme.
At a noncyclic odd predecessor they belong to the sibling contribution:
an earlier visit to that predecessor would give an earlier hit of \(z\),
and a later visit would make the predecessor cyclic.

For \(k\ge 6\) an early hit inside the odd block would require

\[
a3^{k-i}(2^{i+2}-3^i)=3.
\]

For \(i<k\), divisibility forces \(a=1,i=k-1\), but then
\(2^{k+1}-3^{k-1}=1\), impossible for \(k\ge 6\). For \(i=k\) the
left factor is negative. Initial halvings exclude at most one odd part.
Since \(y_j<8z\) and
\((3/2)^ju_j=(4z+1)-(3/2)^j\ge(4z+1)(1-2^{-k})\),
each kept \(h_j>(1-2^{-k})/8\). This proves the lower bound.

For \(k\ge 3\), take \(z=2^{3^{k-1}-2}>2\). Factoring
\(v^3+1=(v+1)(v^2-v+1)\) shows by induction
\(v_3(2^{3^{k-1}}+1)=k\). These are noncyclic power-of-two endpoints,
so the lower budgets are unbounded even where Bellman is required.

## The rich part sees only a shallow cohort

If \(z\equiv 2\) or \(5\pmod 9\), then \(x=(2z-1)/3\) is \(1\) or
\(0\pmod 3\), so its only predecessor is \(2x\ge z\). A source first
recording \(z\) cannot enter \(x\) from there. Thus its complete old
source set is \(\{x\}\), and \(W_x=1\),
\(U_z=13/4\), \(U_{g,z}=1+(9/4)g_z^6\).
The equality case \(z=2\) also fails the first-record guard.
If \(v_3(4z+1)\ge 2\), then \(z\equiv 2\pmod 9\), so the rich class is
shallow. Every remaining target is \(z\equiv 8\pmod 9\), where \(k=1\)
and the sole donor has \(u_1=(8z-1)/3\), \(m_1=1\), clock \(3/16\).
Consequently \(R_*=4/3+(4/3)(9/256)=265/192\).

## Uniform comparison

Set \(R=265/192\), \(a=(9/4)(15/16)^6=102515625/67108864\),

\[
c=\frac{a-R}{1+(13/4)(a-1)}=\frac{118696940}{2186170047},
\qquad d=1-\frac{13}4c=\frac{1800404992}{2186170047}.
\]

Then \(c,d>0\) and \((a-1)d=R+c-1\). At non-record targets
\(W=U_g=1\); at shallow targets \(W\ge 1\), \(U_g\le 13/4\).
At a deeper target \(z\ge 8\), induction and the mandatory odd parent give

\[
W_z-cU_{g,z}
 \ge g_z^6\sum_{S(n)=z}\kappa_n^2(W_n-cU_{g,n})+1-R-c
 \ge ad+1-R-c=d.
\]

L7819's sourcewise product argument gives \(U_g\ge\exp(-2K)U\).
Thus the unbounded supplier has not escaped a positive unaged comparison.
This does not refute coercivity, whose truth would exclude divergent
sources. It identifies a failure of this particular proposed escape.
