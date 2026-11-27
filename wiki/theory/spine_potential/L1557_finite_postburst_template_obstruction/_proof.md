---
name: theory/spine_potential/L1557_finite_postburst_template_obstruction/_proof
desc: Affine coefficient comparison and the long zero block after a Mersenne burst force every fixed template to miss large reset exponents.
tags: []
sources: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T10:20:00Z
---

# theory/spine_potential/L1557_finite_postburst_template_obstruction/_proof

***

## Literal words and their carries

For chronological composition of \(F_0(x)=x/2\),
\(F_1(x)=(3x+1)/2\), a word of length \(L\) and \(p\) ones has
\[
 F_w(x)=\frac{3^p x+C_w}{2^L},\qquad
 C_w=\sum_{j=0}^{p-1}3^{p-1-j}2^{i_j},
\]
where \(i_0<\cdots<i_{p-1}\) are its odd positions.

If \(x\) and \(F_w(x)\) are integers, all prescribed parities are literal.
Indeed, modulo two the numerator forces the first parity of \(x\).
Peel that step and induct. This applies also to negative integer
test points. Nonpositive integers stay nonpositive under the literal
plus map, so an integral source of a positive integral endpoint is positive.

## Coefficient comparison

Let \(L_u,L_v,p_u,p_v\) be the suffix data. For large \(D\), the initial
bursts send the two proposed sources to \(3^D-1\) and
\(3^{D-c}b-1\). Equality of the resulting affine functions at infinitely
many \(D\) forces
\[
 b=3^{c+p_u-p_v}2^{L_v-L_u},\qquad
 \frac{C_u-3^{p_u}}{2^{L_u}}=
 \frac{C_v-3^{p_v}}{2^{L_v}}.                 \tag{1}
\]
Otherwise a nonzero affine function of \(3^D\) vanishes for at most one
\(D\), or never vanishes. Since \(b\) is odd integral, (1) requires
\(L_u=L_v\) and \(b=3^e\), \(e=c+p_u-p_v\geq0\).

Take \(D=2^k-1\), \(k\geq2\). The orbit begins
\[
 1^D\,01\,0^k.                               \tag{2}
\]
To verify the zero count, induction on \(k\) gives
\(v_2(3^{2^k}-1)=k+2\): the initial case is \(3^4-1=80\), and
\(3^{2^{k+1}}-1=(3^{2^k}-1)(3^{2^k}+1)\), whose second factor has
valuation one. After the first \(D\) ones the state is \(3^D-1\),
then an even step, then an odd step; the latter produces
\((3^{D+1}-1)/4\), with exactly \(k\) subsequent even steps.

Choose \(k\) larger than every suffix length in the finite catalogue.
Any applicable \(u\) is empty, \(0\), or \(01\) followed by zeros. Each
has \(C_u-3^{p_u}=-1\).

## The only suffixes with numerator minus one

At a fixed length \(L\), words satisfying \(C_v-3^{p_v}=-1\) are
exactly \(0^L\), and, for \(L\geq2\), \(01\,0^{L-2}\).
For \(p_v>0\) the carry is even, so the first symbol is zero. If
\(p_v\geq2\), its earliest possible odd positions give
\[
 C_v\geq2(3^{p_v}-2^{p_v})>3^{p_v}-1.
\]
The last strict inequality holds at \(p_v=2\) and increases thereafter.
This contradicts the required carry. For \(p_v=1\), \(C_v=2\) forces
its sole odd position to be 1; \(p_v=0\) gives the all-zero word.

By (1), \(e=c\) when \(u\) is empty or \(0\), and \(e\geq c\) in the
other case. The height ratio is
\[
 J(m_D)/J(n_D)=2^{-c}3^{9e}\geq1.
\]
For \(c\leq0\) this is immediate; for \(c>0\) use \(e\geq c\).
Templates failing (1) contribute only finitely many exceptional
exponents. Therefore every finite catalogue misses all sufficiently
large members of (2).

## Fixed full words

Now fix full words \(w,v\). For sufficiently large \(D\), literal \(w\)
at \(n_D\) is all ones. Solving the affine equality for its donor gives
\[
 m+1=a\,2^D+\beta,\qquad a>0,\quad a,\beta\in\mathbb Q.
\]
If \(\beta\ne0\), then for large \(D\) the 2-adic valuation of this
expression is the fixed value \(v_2(\beta)\). If that value cannot
belong to a positive integer, no donor is admissible. Otherwise
\(J(m)\) grows as a positive constant times \(2^{9D}\), exceeding
\(J(n_D)=2^D\).

If \(\beta=0\), evaluating the affine equality at \(n=-1\) gives
\(F_v(-1)=-1\). The literal-word lemma forces \(v\) to be all ones,
because \(-1\) is fixed by \(F_1\). With \(r=|w|-|v|\),
\[
 m+1=2^{D-r}3^r.
\]
Ordinary integrality for large \(D\) requires \(r\geq0\).
The height ratio is \((3^9/2)^r\geq1\). A finite union of the two
cases gives strict descent at only finitely many \(D\).

## Exact scope

A variable suffix length, a changing cofactor, or an unbounded family of
mixed word pairs lies outside the hypotheses. In particular the paid
families in
[[theory/spine_potential/L1559_guarded_proper_height_cylinders/_index|L1559]]
are compatible with this obstruction. Their universal selection is
still open. For \(D\geq2\), \(n_D\equiv3\pmod4\); its next state is odd
under \(3x+1\) but even under \(3x-1\) and \(5x+1\).
Thus the second odd symbol of (2) already uses the native plus-three map.
