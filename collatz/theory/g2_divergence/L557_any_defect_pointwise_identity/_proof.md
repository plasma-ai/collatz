---
name: theory/g2_divergence/L557_any_defect_pointwise_identity/_proof
desc: |
  Proof of L557: affine telescoping over arbitrary defect count,
  exact representative wrap exclusion, factored 3-adic structure,
  power-of-three/S-unit disjointness, and the uniform-alpha DIV
  consequence.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T13:15:50Z
---

# theory/g2_divergence/L557_any_defect_pointwise_identity/_proof

[[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557]]

***

## 1. The affine recurrence and its sign-site

If \(u\) has budget \(A_u\) and carry \(c_u\), appending one valuation
\(a\) gives
\[
 A_{ua}=A_u+a,\qquad c_{ua}=3c_u+2^{A_u}.
\]
Consequently
\[
 \gamma_{ua}
 =(3c_u+2^{A_u})2^{-(A_u+a)}
 =3\,2^{-a}\gamma_u+2^{-a}.                                    \tag{1}
\]
The inhomogeneous term \(2^{-a}\) is exactly where the \(+1\) in \(3x+1\)
enters the end-class recurrence.

Put \(X_u=\gamma_u+5\).  Applying (1) first with the letters of
\(G=(1,2)\), and then with \(F=(2)\), gives the exact 3-adic identities
\[
 G:X\longmapsto\frac98X,\qquad
 F:X\longmapsto\frac34X+\frac32.                                \tag{2}
\]

## 2. Telescoping over every defect

The word
\[
 w=G^{k_0}FG^{k_1}F\cdots FG^{k_f}
\]
contains \(K=\sum_i k_i\) copies of \(G\) and \(f\) copies of \(F\).  Starting
from \(X_\varnothing=5\), iteration of (2) gives
\[
\begin{aligned}
 X_w
 &=5\left(\frac98\right)^K\left(\frac34\right)^f\\
 &\quad+\sum_{j=1}^f
 \frac32\left(\frac98\right)^{S_j}
              \left(\frac34\right)^{f-j},                       \tag{3}
\end{aligned}
\]
because the \(j\)-th \(F\)-injection is followed by \(S_j\) copies of \(G\)
and \(f-j\) copies of \(F\).

The initial term in (3) is
\[
 5\,\frac{3^{2K+f}}{2^{3K+2f}}.
\]
Since \(2K+f=\tau\), it vanishes modulo \(3^\tau\).  The \(j\)-th remaining
term is
\[
 \frac{3^{2S_j+f-j+1}}{2^{3S_j+2(f-j)+1}},                       \tag{4}
\]
which proves the congruence in clause (a).

## 3. Exact valuation and exclusion of a representative wrap

The end class is a unit: in the defining carry sum, every term except the
last is divisible by \(3\), so
\[
 c_w\equiv2^{A_{\tau-1}}\not\equiv0\pmod3.
\]
Thus \(\gamma_w=c_w2^{-A_\tau}\) is nonzero modulo \(3^\tau\), and its least
positive representative \(m(w)\) lies in \(\{1,\ldots,3^\tau-1\}\).

The 3-adic valuation of (4) is
\[
 v_j=2S_j+f-j+1.
\]
For \(j=f\), \(v_f=2k_f+1=:e\).  For \(j<f\),
\[
 v_j-e=2(S_j-k_f)+(f-j)\ge1.                                    \tag{5}
\]
Thus the last term is uniquely of least valuation.  In particular the
residue \(H_w\) is nonzero modulo \(3^\tau\), its least positive
representative has the form
\[
 R_w=3^eU_w,\qquad 3\nmid U_w,
\]
and
\[
 U_w\equiv2^{-(3k_f+1)}\pmod3.                                  \tag{6}
\]
The quotient conductor exponent is
\[
 q=\tau-e=2(K-k_f)+f-1.
\]
Because \(k_0\ge1\), \(K-k_f\ge1\), and hence \(q\ge f+1\ge2\).

It remains to upgrade the congruence to the integer identity.  Both
\(m(w)+5\) and \(R_w\) represent the same class modulo \(3^\tau\), while
\[
 6\le m(w)+5\le3^\tau+4,\qquad 1\le R_w<3^\tau.                  \tag{7}
\]
The only possible nonzero wrap is therefore
\(m(w)+5=R_w+3^\tau\), which would force \(R_w\le4\).
If \(k_f\ge1\), then \(R_w\ge3^{2k_f+1}\ge27\).  If \(k_f=0\), (6) says
\(U_w\equiv2^{-1}\equiv2\pmod3\), so \(U_w\ge2\) and \(R_w=3U_w\ge6\).
Both cases exclude the wrap, proving
\[
 m(w)+5=R_w.                                                     \tag{8}
\]

## 4. The one- and two-defect shapes

For \(f=1\), formula (4) has only its last term.  Here
\(q=2k_0\), so (8) reads
\[
 m(G^{k_0}FG^{k_1})+5
 =3^{2k_1+1}
  \operatorname{rep}_{3^{2k_0}}\!\left(2^{-(3k_1+1)}\right).
                                                                    \tag{9}
\]
Moreover
\[
 2^{-(3k_1+1)}=2^{-1}8^{-k_1}=4\,8^{-(k_1+1)},                  \tag{10}
\]
which places the normalized representative in \(4\langle8\rangle\).

For \(f=2\), divide the \(j=1,2\) terms of (4) by
\(3^{2k_2+1}\).  Factoring the \(j=2\) coefficient yields
\[
 U_w\equiv
 2^{-(3k_2+1)}
 \left(1+3^{2k_1+1}2^{-(3k_1+2)}\right)
 \pmod {3^{2(k_0+k_1)+1}},                                     \tag{11}
\]
which is the stated controlled perturbation.

## 5. The conductor fence

Suppose a positive power \(3^q\) is an S-unit conductor:
\[
 |2^A-3^H|=3^q,\qquad A,H\ge0,\quad q\ge1.                       \tag{12}
\]
If \(H\ge1\), equation (12), with either sign, makes \(2^A\) divisible by
\(3\), impossible.  Hence \(H=0\).  Since \(3^q>0\), (12) now forces
\[
 2^A=1+3^q.                                                      \tag{13}
\]
If \(q\) is even, the right side is \(2\pmod8\), so the only possible power
of two is \(2\), forcing \(3^q=1\), contrary to \(q\ge1\).  If \(q\) is odd,
the right side is \(4\pmod8\), so the only possible power of two is \(4\);
then \(3^q=3\) and \(q=1\).  Conversely
\[
 3=|2^2-3^0|,
\]
so this is the unique power-of-three exception.  Since the exponent in
Section 3 satisfies \(q\ge2\), none of L557's conductors is an S-unit
conductor.

For completeness, let \(n=2k_0\ge2\).  The order identity
\[
 \operatorname{ord}_{3^n}(2)=2\cdot3^{n-1}                      \tag{14}
\]
is elementary.  Indeed \(v_3(4-1)=1\).  If
\(4^{3^r}=1+3^{r+1}u\) with \(3\nmid u\), cubing and subtracting \(1\)
shows
\[
 4^{3^{r+1}}-1
 =3^{r+2}u\left(1+3^{r+1}u+3^{2r+1}u^2\right),
\]
whose parenthesized factor is a 3-adic unit.  Induction gives
\(v_3(2^{2\cdot3^r}-1)=r+1\).  Since the order modulo \(3^n\) divides
\(\varphi(3^n)=2\cdot3^{n-1}\), is even already modulo \(3\), and
\(2\cdot3^{n-2}\) does not yet give \(1\) modulo \(3^n\), (14) follows.
Thus \(\langle2\rangle\) is the full unit group modulo \(3^n\), whereas
\[
 |\langle8\rangle|
 =\frac{\operatorname{ord}_{3^n}(2)}
        {\gcd(3,\operatorname{ord}_{3^n}(2))}
 =2\cdot3^{n-2}.
\]
Therefore \(\langle8\rangle\) has index \(3\) in \(\langle2\rangle\).

## 6. Retaining the period budget in DIV

Let \(L=\log_2(3)-1\).  Under clause (d)'s hypotheses, L548's inequality
(DIV), together with \(A_{q_n}\ge|q_n|\), gives
\[
 \alpha k_n\le L|q_n|+O(\log n).                                \tag{15}
\]
Here \(P\), \(x_0\), and the prefix-subcriticality constant are fixed.  If the
limsup of \(\ell k_n/n\) is zero, there is nothing to prove.  Otherwise choose
a subsequence realizing a positive limsup.  Along that subsequence
\(k_n\to\infty\), so L548's condition \(3^{\ell k_n}>c_P\) holds eventually
and its remainder tends to zero.  Thus (15) holds on precisely the subsequence
which can determine a positive limsup, with the displayed \(O(\log n)\) error.

Since \(|q_n|=n-\ell k_n\), put \(t_n=\ell k_n/n\) in (15) and divide by
\(n\):
\[
 \frac{\alpha}{\ell}t_n
 \le L(1-t_n)+o(1).
\]
Rearrangement and passage to the limsup prove
\[
 \limsup t_n\le
 \frac{L}{\alpha/\ell+L}
 =\frac{\ell L}{\alpha+\ell L}.                                 \tag{16}
\]
The two displayed specializations are direct substitution.  Differentiation
with respect to \(\alpha\), or cross multiplication at two positive
arguments, shows strict decrease.  Finally every letter is at least \(1\),
so \(\alpha\ge\ell\), while expansion \(3^\ell>2^\alpha\) gives
\(\alpha<\ell\log_2(3)\).  Substitution of these endpoint inequalities into
the decreasing coefficient gives the exact interval stated in clause (d).

## 7. Scope of the evidence

Sections 1--6 prove the quantified statement.  The evidence program checks
the recurrence and representative identities over explicitly bounded grids,
the conductor classification over a bounded exponent box, the subgroup
index at small conductors, and the DIV coefficient over all small expanding
integer \((\ell,\alpha)\)-pairs.  Those computations test the proof's seams;
they are not substituted for any unbounded deduction.
