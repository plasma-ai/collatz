---
name: theory/spine_potential/L1570_dyadic_defect_source_exclusion/_proof
desc: A complete four-function contact basis gives a same-source nonzero minor whose binary precision exceeds its entire odd denominator.
tags: []
sources: []
created: 2026-10-29T16:20:00Z
updated: 2026-10-29T16:20:00Z
---

# theory/spine_potential/L1570_dyadic_defect_source_exclusion/_proof

This is the author proof of
[[theory/spine_potential/L1570_dyadic_defect_source_exclusion/_index|L1570]].
All formal coefficients are integers. Put \(\beta=q/p\), \(c=p-q\),
\(t=2^n\), and \(W=\beta^t\), with \(n\geq1\).

## The actual defect and its recurrence

Let \(r_j=(-1)^{\operatorname{popcount}(j\mathbin{\&}(j\! \gg\!1))}\).
Splitting the last binary digit gives
\[
r_{2j}=r_j,\qquad r_{2j+1}=(-1)^j r_j.
\]

For \(R(X)=\sum r_jX^j\), \(S(X)=R(-X)\), and
\[
G(X)=\sum_{k\geq0}(X^{9\cdot2^k}-X^{15\cdot2^k}),
\]
the vector \(F=(1,R,S,G)^T\) satisfies
\[
F(X)=A(X)F(X^2),\qquad
A(X)=
\begin{pmatrix}
1&0&0&0\\
0&1&X&0\\
0&1&-X&0\\
X^9-X^{15}&0&0&1
\end{pmatrix}.
\tag{1}
\]

The two exponent sets in \(G\) are disjoint.
Multiplication of an index by two preserves \(r_j\), while
\(r_9=1\) and \(r_{15}=-1\). Consequently
\[
s_j=r_j-2[X^j]G
\tag{2}
\]
is exactly the sign sequence obtained by reversing \(r_j\) at those two
sets of indices. In particular \(s_j\in\{-1,1\}\).
This is an identity for the whole infinite word.

Write \(A_n(X)=A(X)A(X^2)\cdots A(X^{2^{n-1}})\). The middle
two-by-two block has degree at most \(t-1\).
The last row is
\[
\left(\sum_{j<n}(X^{9\cdot2^j}-X^{15\cdot2^j}),0,0,1\right).
\]
Thus every entry of \(A_n\) has degree at most \(15t/2\).
Also \(\det A_n(X)=(-2)^nX^{t-1}\), so \(A_n(\beta)\) is invertible.
The recurrence has four states at every scale.

## The explicit finite certificate

The asset [contact_rows.json](evidence/assets/contact_rows.json) contains
four rows \(P_i\in\mathbb Z[X]^4\), \(0\leq i<4\), with coefficients
in ascending powers. Direct polynomial identities are
\[
\begin{aligned}
\deg P_i&=16,\\
P_i(X)F(X)&\in X^{64}\mathbb Z[\![X]\!],\\
\det(P_0,P_1,P_2,P_3)&=-735153752309760\,X^{64}.
\end{aligned}
\tag{3}
\]
Their coefficient one-norms, in asset order, are
\[
(3870296,\ 1915444,\ 206888,\ 75712).
\tag{4}
\]

Equations (3) are finite assertions: the contact assertion checks
coefficients zero through 63, and the determinant is a polynomial of
degree at most 64. The evidence recomputes both by integer polynomial
arithmetic from the full coefficients, without a symbolic algebra package.
It rejects a changed coefficient and a missing row. The construction
algorithm is unnecessary for verification: (3) is the complete certificate.

Let
\[
H=3870296\cdot1915444\cdot206888
 =1533730103496608512.
\tag{5}
\]
For every choice of three rows the product of their one-norms is at
most \(H\). Since \(0<W<1\), the same bounds hold for their real
evaluation norms.

## Nonzero selection, precision and height at one rational source

Suppose a nonzero rational row \(a\) obeys \(aF(\beta)=0\) in
\(\mathbb Q_2\). Clear its fixed rational denominators, so
\(a\in\mathbb Z^4\setminus\{0\}\), and set \(h_n=aA_n(\beta)\).
Invertibility makes \(h_n\ne0\), and \(h_nF(W)=0\).
The four evaluated rows \(P_i(W)\) form a basis by (3).
Therefore at least one of the four determinants
\[
\Delta_{n,i}=\det\bigl(h_n,\ (P_j(W))_{j\ne i}\bigr)
\tag{6}
\]
is nonzero. The selected index may depend on \(n\); all four choices
have the same height and denominator bounds.

Replace the first column of the matrix in (6) by its product with
\(F(W)\), keeping the other three columns. This column transformation
has determinant one because the first entry of \(F\) is one.
Its first-column entries are zero for \(h_n\) and divisible by
\(q^{64t}\) in \(\mathbb Z_2\) for each auxiliary row, by (3).
Every other entry has odd denominator. Hence
\[
v_2(\Delta_{n,i})\geq64t\,v_2(q).
\tag{7}
\]
The entire ordinary denominator of (6) divides
\[
p^{15t/2+3\cdot16t}=p^{111t/2}.
\tag{8}
\]
No common-factor saving is assumed in (8), and no binary part of a
content is discarded. Let \(I_{n,i}=p^{111t/2}\Delta_{n,i}\).
It is a nonzero integer divisible by \(q^{64t}\).

The real norms of \(A_n(\beta)\) are bounded independently of \(n\).
For its middle block use
\[
\prod_{j<n}(1+\beta^{2^j})
 =\frac{1-\beta^t}{1-\beta}\leq\frac p c.
\]
For the last row, the distinct exponents give
\(\sum_{j<n}|\beta^{9\cdot2^j}-\beta^{15\cdot2^j}|
\leq\sum_{m\geq0}\beta^m=p/c\).
Thus there is a fixed \(B(a,p,q)\) with \(\|h_n\|_1\leq B\).
Expansion of a determinant and the row one-norms now give
\[
q^{64t}\leq |I_{n,i}|
 \leq B H p^{111t/2}.
\tag{9}
\]
If \(q^{128}>p^{111}\), the ratio on the two sides grows without
bound as \(t=2^n\) increases. This contradicts the fixed \(B\).
It proves the stated rational linear independence of all four values.
Every series used here converges both at the real \(\beta\) and at the
2-adic \(\beta\); the proof never identifies those two values.
The ordinary integer numerator in (9) connects their separately
established bounds.

## Finite integer chains and the original source bill

Let \(y_0,\ldots,y_M\) be integers, \(M\geq64t\), satisfying
\[
qy_{j+1}=py_j+c(1+\sigma s_j)/2,\qquad \sigma\in\{-1,1\}.
\]
Telescoping the complete bank through \(M\) gives
\[
p(2y_0+1)+\sigma c\sum_{j<M}s_j\beta^j
 =p\beta^M(2y_M+1).
\tag{10}
\]
Integrality of the actual endpoint is essential. Replacing the finite
sum by the infinite series changes it by an element divisible by \(q^M\)
in \(\mathbb Z_2\). Thus the row
\[
a_y=(p(2y_0+1),\sigma c,0,-2\sigma c)
\tag{11}
\]
has \(a_yF(\beta)\in q^{64t}\mathbb Z_2\).
The same column operation proves (7) for its four minors.
Its last transported component is \(-2\sigma c\), so the source
row is nonzero and the selection in (6) still applies.

For the real norm, the first component costs at most
\(p|2y_0+1|+2p\), the middle pair at most \(p\), and the last
component at most \(2p\). Therefore
\[
\|a_yA_n(\beta)\|_1\leq2p(|y_0|+3).
\tag{12}
\]
Combining (5), (7), (8) and (12) proves
\[
q^{64t}\leq2p(|y_0|+3)H p^{111t/2}.
\tag{13}
\]
For an infinite integer chain the same \(y_0\) occurs at every scale,
contradicting (13) under the strict margin condition.
For a family of finite cylinders the source changes with the length,
so (13) instead supplies a growing lower bound on its source height.

## Fixed suffixes, finite alterations and native application

Write \(D(X)=R(X)-2G(X)\), and let \(a\geq0\) be fixed.
The series of the suffix is
\[
D_a(X)=X^{-a}\left(D(X)-\sum_{j<a}s_jX^j\right).
\]
After either coding and a finite alteration, its series is
\(\sigma D_a(X)+E(X)\) for an integer polynomial \(E\).
An infinite integer chain would give
\(p(2y_0+1)+c(\sigma D_a(\beta)+E(\beta))=0\) in \(\mathbb Q_2\).
Multiplication by \(\beta^a\) expresses this as a rational linear
relation on \(1,R(\beta),S(\beta),G(\beta)\).
The coefficient of \(G(\beta)\) is \(-2\sigma c\ne0\).
The proved independence excludes it. All prefix and shift prices are
fixed rational constants; no moving suffix is supplied by this argument.

The native ratios satisfy the strict condition by exact integer
comparisons:
\[
8^{128}>9^{111},\qquad
128^{128}>243^{111},\qquad
2048^{128}>2187^{111}.
\]
The complete chart changes, rechecked by the evidence, are as follows.
At \(9/8\), \(x=2y-5\) and the digits 0,1 correspond to
110, 101. At \(243/128\), require \(y\equiv106\pmod{115}\),
put \(x=36(y-106)/115+31\), and use 1110110, 1101110.
At \(2187/2048\), require \(y\equiv0\pmod{139}\),
put \(x=128y/139-17\), and use 11110111000, 11110110100.
The corresponding pairs of affine constants \(C_e\), in
\(qT_w(x)=px+C_e\), are \((5,7)\), \((251,287)\), and
\((2363,2491)\). Substitution of each displayed chart gives exactly
the normalized recurrence. The coset of \(y\) modulo \(c\) is
preserved, since \(qy'\equiv py\pmod c\) and \(p\equiv q\pmod c\).
Thus both transformed endpoints are integers.

For a specified binary word \(w\), divisibility of its full affine
numerator by \(2^{|w|}\) forces every parity guard. Modulo two the
numerator is \(x+w_0\), which gives the first guard. Performing that
step and dividing the numerator by two gives the same assertion for
the remaining word; induction proves it. For positive \(x\), all
native intermediate values are positive as well.
This justifies the complete native word from the guarded normalized
transition, rather than treating a freely chosen affine word as native.
The normalized theorem is stronger than these coset restrictions.

At \(3/2\) the numerical margin fails:
\(2^{128}<3^{111}\). The genuine positive ceiling orbit from 1
remains a control, and it has not been assigned the defect word.
The fixed normalized sources 0 and \(-1\) have constant digits,
which differ from both codings of (2).
The actual positive cycles of \(3x-1\) and \(5x+1\) retain their
own itineraries and supply no forbidden recurrence of this theorem.

The construction repairs the full price on this specified infinite
defect family. It does not prove that the defects of an arbitrary
positive source have this recurrence, nor that a finite-prefix fit
continues. That acquisition obligation remains a gap.
