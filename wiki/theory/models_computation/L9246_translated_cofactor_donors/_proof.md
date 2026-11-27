---
name: theory/models_computation/L9246_translated_cofactor_donors/_proof
title: "Proof: Translated relatives with exact original payment"
desc: "Reduced translated heads have an exact price test and three families of literal smaller donors for every normalized odd-unit cofactor."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Proof: Translated relatives with exact original payment

***

Write \(c=b_J-a_J\). Then \(D=c-e-k\), \(B=k-2\). For
\(D=2l\), \(R=2^{k-2+3l}\); for \(D=2l+1\),
\(R=2^{k+1+3l}/3\). Checking \(k=0,1,2\) shows that \(R<1\)
is exactly \(c\le e+1\).

For the lower bound put \(v=-(x+1)\). The inverse actions become
\(V(v)=2v/3\), \(U(v)=(4v+1)/3\), \(P(v)=4v+1\).
Compare the shadow \(3^{H-e}/2^{H+1}-\delta\) with the nonzero integer
\(-\delta\). Their difference has ternary valuation \(H-e\), so they
have the same legal ternary guards through the first \(H-e\) divisions
by three. Such divisions exist: \(a_J=b_J-c\ge H-e\). The comparison
integer remains nonzero and integral. On these integers,

\[
|V(v)|=(2/3)|v|,\quad |U(v)|\le(3/2)|v|,\quad
|P(v)|\le5|v|\le(3/2)^4|v|.
\]

For the \(U\) inequality, a positive admissible integer is at least two;
negative admissible integers also satisfy it. After the specified divisions
the integer is therefore bounded above by
\(|\delta|(3/2)^{-(H-e)+2(e+1)}\), using partial cost
\(\#U+2\#P\le e+1\). Its absolute value is at least one, proving
the lower bound. If \(H=e\), the same bound follows already at the empty
prefix. This argument concerns reduced heads, not arbitrary smaller donors.

One \(UV\) fixes \(-3\) and multiplies \(x+3\) by \(8/9\).
In the first table row the initial \(V\) sends the shadow to
\(-3-3^{2j}/2^{3j}\); \(j\) pairs send it to \(-4\), then \(V\)
sends it to \(-3\). In the second row the pairs again reach \(-4\).
In the third, \(j-1\) pairs reach \(-105/32\), then \(P\) reaches
\(-89/8\), and four \(V\)'s pass through
\(-31/4,-11/2,-4,-3\). Direct substitution verifies every ternary guard.
The counts give the displayed ratios and \(d=0\).

The actual reserve is \(a_J\le2r+H+2-e\); each table row satisfies it
for \(r\ge3\). The packet coefficients \(12R\) are six or two.
Consequently \(m=12R8^r-3\) is an ordinary nonnegative integer below
\(n\), with literal packet endpoint \(12R9^r-3\). Let \(F\) be the
forward reverse of \(J\). The shadow identity and
\(1+2^{H+1}A=9^{r+1}\) give \(F(12R9^r-3)=3^{H-e}A-1+\delta\).
The final value is integral. A nonintegral dyadic intermediate cannot regain
integrality under a forward letter with odd numerator slope and denominator
two or four. Hence every earlier binary guard held. Starting nonnegative,
these guarded letters preserve nonnegativity. The entire donor prefix is
therefore an actual ordinary trajectory.
