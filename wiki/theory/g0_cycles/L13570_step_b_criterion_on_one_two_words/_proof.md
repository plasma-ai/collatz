---
name: theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_proof
desc: |
  Proof of the criterion for step B on words of 1s and 2s: the inverse
  of the cyclic matrix and the classes of the lattice; the bounds on
  the forcing of a witness; the product of the states; necessity, by
  the sums of a witness over the letters 1 and over the letters 2;
  sufficiency, by two rows of the inverse; the count on nonzero
  classes; lengths 1 and 2; the consequence. It follows the closing
  text of working notes as a second reader checked it, and names each
  departure from that text.
tags: []
sources: []
created: 2026-12-05T09:31:23Z
updated: 2026-12-05T09:31:23Z
---

# theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_proof

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|..]]

***

Proof of [the claim](_index.md). It uses no other claim of the corpus
and no published theorem. Sections 1 to 3 hold the facts on the
lattice, on the forcing of a witness and on the states that the proof
uses. Clause (a) is section 4, clause (b) is sections 5 and 6, clauses
(c) and (d) are section 7, and clause (e) is section 8.

The argument is that of the closing text of working notes of October
2026, as a second reader checked it line by line on 2026-12-05. The
notes end with a closing text, which re-derives the results of the
notes' proposals and settles the disputes over them.
[The reader's report](evidence/verify/focused_report/report.md) and
the text it read are kept with the claim. Line numbers below are
those of the kept copy of the closing text,
`evidence/assets/focused_report/judge_proofs.txt`. The page follows
the closing text where the reader found it correct and the reader
where it repaired or completed the text, and it says so at each such
place: a list of negative parts in section 2, an inequality in Step 2
of section 5, the count of classes in section 6, and the lengths 1
and 2 in section 7.

## 1. The word, the matrix and the lattice

Let \(K\ge1\) and let \(w=(e_0,\ldots,e_{K-1})\) be a word of positive
integers, indexed modulo \(K\). Put \(A=\sum_ie_i\), \(E_0=0\) and
\(E_{i+1}=E_i+e_i\) for every integer \(i\), so that
\(E_{i+K}=E_i+A\). For \(a\le b\) put \(E(a,b)=E_b-E_a\), the sum of
the letters \(e_a,\ldots,e_{b-1}\). The conductor is
\(\Delta=2^A-3^K\), and \(\Delta>0\) throughout; it is odd and prime
to 3. For \(i\) and \(j\) modulo \(K\) put
\[
 H_{ij}=3^{K-1-d}\,2^{E(i,i+d)},\qquad
 d=(j-i)\bmod K\in\{0,\ldots,K-1\},
\]
\(r_i=\sum_jH_{ij}\) and \(n_i=r_i/\Delta\). The \(n_i\) are the
**states**. \(L\) is the \(K\times K\) integer matrix with
\((Lx)_i=2^{e_i}x_{i+1}-3x_i\); its transpose has
\((L^{\mathsf T}\lambda)_j=2^{e_{j-1}}\lambda_{j-1}-3\lambda_j\).
\(\mathbf b_j\) is the \(j\)-th unit vector and \(\mathbf 1\) the
vector of ones.

**Lemma 1.1 (the inverse).** \(L\) is invertible,
\(L^{-1}=H/\Delta\), and every entry of \(H\) is a positive integer.
Hence \(Ln=\mathbf 1\), that is
\[
 2^{e_i}n_{i+1}=3n_i+1\qquad\text{for every }i\bmod K,
\]
every \(r_i\) is a positive odd integer, and every state is positive.

*Proof.* Let \(Lz=y\), that is \(2^{e_i}z_{i+1}=3z_i+y_i\) for every
\(i\). By induction on \(t\ge0\),
\[
 2^{E(i,i+t)}z_{i+t}=3^tz_i
 +\sum_{d=0}^{t-1}3^{t-1-d}\,2^{E(i,i+d)}\,y_{i+d}:
\]
the step multiplies by \(2^{e_{i+t}}\) and uses the row at \(i+t\).
At \(t=K\) the index returns: \(z_{i+K}=z_i\) and \(E(i,i+K)=A\), so
\(\Delta z_i=\sum_jH_{ij}y_j\). So \(Lz=0\) forces \(z=0\), \(L\) is
invertible, and \(L^{-1}y=Hy/\Delta\). With \(y=\mathbf 1\) this is
\(L^{-1}\mathbf 1=n\). In \(r_i\) the term \(d=0\) is \(3^{K-1}\),
which is odd, and every other term is even, because
\(E(i,i+d)\ge d\ge1\). ∎

**Lemma 1.2 (the lattice).** Put
\(\Lambda=L^{-\mathsf T}\mathbb Z^K\), the set of rational vectors
\(\lambda\) with \(L^{\mathsf T}\lambda\in\mathbb Z^K\). Then
\(\mathbb Z^K\subseteq\Lambda\) and
\(\Delta\Lambda\subseteq\mathbb Z^K\). For \(\lambda\in\Lambda\) and
\(m=L^{\mathsf T}\lambda\),
\[
 \sum_i\lambda_i=n\cdot m=\frac{r\cdot m}{\Delta}.
\]

*Proof.* \(L\) has integer entries, so
\(L^{\mathsf T}\mathbb Z^K\subseteq\mathbb Z^K\). The matrix
\(\Delta L^{-\mathsf T}=H^{\mathsf T}\) has integer entries. And
\(\sum_i\lambda_i=\mathbf 1\cdot L^{-\mathsf T}m
=(L^{-1}\mathbf 1)\cdot m=n\cdot m\). ∎

Call \(\sum_i\lambda_i\) the **height** of \(\lambda\) and
\(m=L^{\mathsf T}\lambda\) its **forcing**.

**Lemma 1.3 (the classes).** For \(0\le i<K\) let \(v_i\) be the
residue of \(2^{E_i}3^{-i}\) modulo \(\Delta\), and for
\(0\le t<\Delta\) put
\[
 h_i(t)=\frac{tv_i\bmod\Delta}{\Delta},\qquad
 J(t)=\sum_{i=0}^{K-1}h_i(t),
\]
with least nonnegative residues. Then (i) \(h(t)\in\Lambda\) for
every \(t\); (ii) every \(\lambda\in\Lambda\) differs by an integer
vector from exactly one \(h(t)\), the one with
\(t\equiv\Delta\lambda_0\pmod\Delta\); (iii) \(h_0(t)=t/\Delta\),
\(h(0)=0\) and \(J(0)=0\). So \(\Lambda/\mathbb Z^K\) has exactly
\(\Delta\) classes, those of \(h(0),\ldots,h(\Delta-1)\), and \(t=0\)
is the class of \(\mathbb Z^K\).

*Proof.* For \(1\le j\le K-1\) the definition gives
\(3v_j\equiv2^{e_{j-1}}v_{j-1}\pmod\Delta\). The same holds at
\(j=0\), with \(v_{-1}\) read as \(v_{K-1}\):
\(2^{e_{K-1}}v_{K-1}\equiv2^A3^{-(K-1)}\equiv3^K3^{-(K-1)}=3=3v_0\),
because \(2^A\equiv3^K\). (i) For every \(j\),
\[
 \Delta\,\bigl(L^{\mathsf T}h(t)\bigr)_j
 =2^{e_{j-1}}(tv_{j-1}\bmod\Delta)-3\,(tv_j\bmod\Delta)
 \equiv t\,(2^{e_{j-1}}v_{j-1}-3v_j)\equiv0\pmod\Delta.
\]
(ii) Let \(\lambda\in\Lambda\) and \(U=\Delta\lambda\), an integer
vector by Lemma 1.2. Since
\(\Delta L^{\mathsf T}\lambda\in\Delta\mathbb Z^K\),
\[
 3U_j\equiv2^{e_{j-1}}U_{j-1}\pmod\Delta
 \qquad\text{for every }j. \tag{1}
\]
As 3 is invertible modulo \(\Delta\), induction on \(i\) gives
\(U_i\equiv U_0\,2^{E_i}3^{-i}\equiv U_0v_i\) for \(0\le i<K\). With
\(t\) the residue of \(U_0\), every \(\lambda_i-h_i(t)\) is an
integer. If \(h(t)-h(t')\) is an integer vector, its coordinate 0 is
\((t-t')/\Delta\) by (iii), so \(t=t'\). (iii) \(v_0=1\). ∎

## 2. Witnesses and their forcing

A **witness** of \(w\) is a \(\lambda\in\Lambda\) with every
\(\lambda_i\ge0\) and height strictly between 0 and 1. **Step B
holds** on \(w\), written \(B(w)\), when \(w\) has a witness. The
forcing \(m\) of a witness is an integer vector with
\[
 m_j=2^{e_{j-1}}\lambda_{j-1}-3\lambda_j. \tag{2}
\]
A **rise** is an index \(j\) with \(m_j<0\), and a **drop** is one
with \(m_j>0\).

**Lemma 2.1 (coordinates).** Every coordinate of a witness lies
strictly between 0 and 1.

*Proof.* Let \(U=\Delta\lambda\). By (1), and because \(\Delta\) is
prime to 6, \(\Delta\) divides \(U_j\) exactly when it divides
\(U_{j-1}\). So either every \(\lambda_i\) is an integer or none is.
A nonnegative integer vector of height below 1 is the zero vector, of
height 0; so no \(\lambda_i\) is an integer. Then \(\lambda_i\ge0\)
gives \(\lambda_i>0\), and \(\lambda_i\le\sum_k\lambda_k<1\). ∎

**Lemma 2.2 (witnesses and classes).** The witnesses of \(w\) are
exactly the vectors \(h(t)\) with \(1\le t<\Delta\) and \(J(t)<1\),
and different \(t\) give different witnesses. So the number of
witnesses of \(w\) is the number of \(t\) with \(1\le t<\Delta\) and
\(J(t)<1\).

*Proof.* Let \(\lambda\) be a witness and \(t\) as in Lemma 1.3 (ii).
Each \(\lambda_i-h_i(t)\) is an integer, \(0<\lambda_i<1\) by Lemma
2.1 and \(0\le h_i(t)<1\), so \(\lambda=h(t)\). Then
\(t/\Delta=\lambda_0>0\) and \(J(t)<1\). Conversely let
\(1\le t<\Delta\) and \(J(t)<1\). Then \(h(t)\in\Lambda\), its
coordinates are nonnegative, and its height \(J(t)\) is at least
\(h_0(t)=t/\Delta>0\). Different \(t\) differ in \(h_0\). ∎

**Lemma 2.3 (bounds on the forcing).** Let \(\lambda\) be a witness
and \(m\) its forcing. (i) At a rise \(j\), \(|m_j|<3\lambda_j\), so
\(\lambda_j>1/3\). (ii) At a drop \(j\),
\(m_j<2^{e_{j-1}}\lambda_{j-1}\), so
\(\lambda_{j-1}>m_j\,2^{-e_{j-1}}\). (iii) \(m\ne0\).

*Proof.* (i) By (2),
\(3\lambda_j=2^{e_{j-1}}\lambda_{j-1}+|m_j|>|m_j|\ge1\), since
\(\lambda_{j-1}>0\). (ii) By (2),
\(2^{e_{j-1}}\lambda_{j-1}=m_j+3\lambda_j>m_j\). (iii)
\(\lambda\ne0\) and \(L^{\mathsf T}\) is invertible. ∎

**Remark (the negative part).** Summing (i) over the rises gives
\(\sum_{m_j<0}|m_j|<3\sum_i\lambda_i<3\): the negative entries of a
forcing have total at most 2. From this the closing text draws, in a
parenthesis at its line 60, that the negative part of \(m\) is
\(\mathbf b_k\), \(2\mathbf b_k\) or \(\mathbf b_k+\mathbf b_l\). The
list omits a forcing with no rise. The word \((3)\) has \(L=(5)\) and
\(\Delta=5\), the vector \(\lambda=1/5\) is a witness, and its
forcing is \(m=1\). The second reader added the zero negative part to
the list. Sections 4 to 8 use neither the bound 2 nor the list.

## 3. The states

**Lemma 3.1 (the product).**
\[
 \frac{2^A}{3^K}=\prod_{i\bmod K}\Bigl(1+\frac1{3n_i}\Bigr).
\]

*Proof.* By Lemma 1.1,
\(2^{e_i}n_{i+1}=3n_i\,\bigl(1+1/(3n_i)\bigr)\) with every
\(n_i>0\). Multiply over \(i\) modulo \(K\); the product of the
\(n_{i+1}\) is the product of the \(n_i\). ∎

**Lemma 3.2 (one and two steps).** If \(e_r=2\), then
\(n_{r+1}-n_r=(1-n_r)/4\). If \(e_r=1\) and \(e_{r+1}=2\), then
\(n_{r+1}=(3n_r+1)/2\), \(n_{r+2}=(9n_r+5)/8\) and
\(n_{r+2}-n_r=(n_r+5)/8\).

*Proof.* Lemma 1.1 at \(r\), and at \(r\) and \(r+1\). ∎

## 4. Clause (a): the states are at least 1

From here on every letter of \(w\) is 1 or 2 and \(\Delta>0\); \(w\)
need not be primitive. Then \(A\le2K\).

If every state were below 1, each factor of Lemma 3.1 would exceed
\(4/3\), so \(2^A/3^K>(4/3)^K\) and \(2^A>4^K\), against \(A\le2K\).
So some \(n_i\ge1\). If \(n_i\ge1\), then
\(n_{i+1}=(3n_i+1)/2^{e_i}\ge4/4=1\). Going round the word, every
state is at least 1. ∎

## 5. Clause (b): every witness comes from a position of I

Let \(K\ge3\), let \(\lambda\) be a witness of \(w\) and \(m\) its
forcing. Put
\[
 \sigma_1=\sum_{e_i=1}\lambda_i,\qquad
 \sigma_2=\sum_{e_i=2}\lambda_i.
\]

**Step 1 (the forcing has sum 0).** By (2), with the index of the
first term shifted by one,
\[
 \sum_jm_j=\sum_i\,(2^{e_i}-3)\,\lambda_i=\sigma_2-\sigma_1.
\]
Its absolute value is at most \(\sigma_1+\sigma_2<1\), and it is an
integer. So \(\sum_jm_j=0\), and \(\sigma_1=\sigma_2\) is a number
\(\sigma<1/2\).

**Step 2 (one drop and one rise).** Let \(j\) be a drop. By Lemma 2.3
(ii), \(\lambda_{j-1}>m_j\,2^{-e_{j-1}}\). If \(e_{j-1}=1\), this
gives \(\lambda_{j-1}>1/2>\sigma_1\ge\lambda_{j-1}\), which is
impossible. So \(e_{j-1}=2\) and
\(m_j/4<\lambda_{j-1}\le\sigma_2<1/2\); hence \(m_j=1\) and
\(\lambda_{j-1}>1/4\). Two drops \(j\ne j'\) would give two different
positions \(j-1\) and \(j'-1\) with the letter 2 and
\(\lambda>1/4\), so \(\sigma_2>1/2\). So there is at most one drop,
and its entry is 1. By Step 1 the negative entries have the same
total as the positive ones, and \(m\ne0\) by Lemma 2.3 (iii). So
there are exactly one drop \(d\) and one rise \(r\ne d\), and
\[
 m=\mathbf b_d-\mathbf b_r,\qquad e_{d-1}=2,\qquad
 \lambda_{d-1}>\tfrac14,\qquad\lambda_r>\tfrac13,
\]
the last by Lemma 2.3 (i). The closing text writes
\(\lambda_{j-1}\) in the open interval from \(m_j/4\) to \(\sigma\);
the weak inequality \(\lambda_{j-1}\le\sigma_2\) is what the
definition of \(\sigma_2\) gives, and, as the second reader notes, it
is enough.

**Step 3 (the rise is at a letter 1).** Suppose \(e_r=2\). If
\(r\ne d-1\), the positions \(r\) and \(d-1\) are different, both
carry the letter 2, and
\(\sigma_2\ge\lambda_r+\lambda_{d-1}>1/3+1/4>1/2\). If \(r=d-1\),
the height of \(\lambda\) is
\(n\cdot m=n_{r+1}-n_r=(1-n_r)/4\le0\), by Lemma 1.2, Lemma 3.2 and
clause (a). Both are impossible. So \(e_r=1\).

**Step 4 (the drop is two places after the rise).** Since
\(e_{d-1}=2\) and \(e_r=1\), \(d-1\ne r\). So \(d\) is neither \(r\)
nor \(r+1\), and \(m_{r+1}=0\). By (2), \(3\lambda_{r+1}=2\lambda_r\),
so \(\lambda_{r+1}>2/9\).

Suppose \(d\ne r+2\). Then \(d\) is none of \(r\), \(r+1\), \(r+2\),
which are three different positions, so \(K\ge4\). If \(e_{r+1}=1\),
then \(\sigma_1\ge\lambda_r+\lambda_{r+1}>1/3+2/9>1/2\), which is
impossible. So \(e_{r+1}=2\). The positions \(r+1\) and \(d-1\) both
carry the letter 2, and they are different because \(d\ne r+2\); so
\(\lambda_{d-1}\le\sigma_2-\lambda_{r+1}<1/2-2/9=5/18\). Also
\(m_{r+2}=0\), since \(r+2\) is neither \(r\) nor \(d\); by (2),
\(3\lambda_{r+2}=4\lambda_{r+1}\), so
\(\lambda_{r+2}=(8/9)\lambda_r>8/27\). If \(r+2=d-1\), then
\(\lambda_{d-1}>8/27>5/18\), which is impossible. Otherwise, if
\(e_{r+2}=1\) then
\(\sigma_1\ge\lambda_r+\lambda_{r+2}>1/3+8/27>1/2\), and if
\(e_{r+2}=2\) then
\(\sigma_2\ge\lambda_{r+1}+\lambda_{r+2}>2/9+8/27>1/2\). Both are
impossible.

So \(d=r+2\). Then \(e_{r+1}=e_{d-1}=2\), and
\[
 m=\mathbf b_{r+2}-\mathbf b_r,\qquad(e_r,e_{r+1})=(1,2).
\]
The cases are complete at every \(K\ge3\), with indices read modulo
\(K\). At \(K=3\) the positions \(r\), \(r+1\), \(r+2\) are all there
are, so \(d=r+2\) at once. At \(K=4\) the supposition \(d\ne r+2\)
leaves only \(d=r+3\), which is the case \(r+2=d-1\).

**Step 5 (the state).** By Lemma 1.2 and Lemma 3.2 the height of
\(\lambda\) is \(n_{r+2}-n_r=(n_r+5)/8\). It is below 1, so
\(n_r<3\). So \(r\in I\) and
\(\lambda=L^{-\mathsf T}(\mathbf b_{r+2}-\mathbf b_r)\).

## 6. Clause (b): every position of I gives a witness, and the count

Let \(K\ge3\) and \(r\in I\): \(e_r=1\), \(e_{r+1}=2\) and
\(n_r<3\). Put
\(\lambda=L^{-\mathsf T}(\mathbf b_{r+2}-\mathbf b_r)\). It lies in
\(\Lambda\), and by Lemma 1.2 and Lemma 3.2 its height is
\((n_r+5)/8\), which is positive and below 1. By Lemma 1.1 its
coordinates are
\[
 \lambda_i=\frac{H_{r+2,i}-H_{r,i}}{\Delta}.
\]
Write \(i=r+s\) with \(0\le s\le K-1\), so that
\(H_{r,i}=3^{K-1-s}\,2^{E(r,r+s)}\). For \(2\le s\le K-1\) the
distance from \(r+2\) to \(i\) is \(s-2\), and
\(E(r,r+s)=3+E(r+2,r+s)\), so
\[
 H_{r+2,i}=3^{K+1-s}\,2^{E(r,r+s)-3}=\tfrac98\,H_{r,i}.
\]
For \(s=0\) and \(s=1\) the distance from \(r+2\) to \(i\) is
\(K+s-2\), and \(E(r+2,r+s+K)=A-3+E(r,r+s)\), so
\[
 H_{r+2,i}=3^{1-s}\,2^{A-3+E(r,r+s)}
 =\tfrac98\cdot\frac{2^A}{3^K}\,H_{r,i}.
\]
Both factors exceed 1. So every \(\lambda_i>0\), and \(\lambda\) is a
witness.

Different \(r\) give different vectors
\(\mathbf b_{r+2}-\mathbf b_r\), whose entry \(-1\) is at \(r\)
because \(r+2\ne r\); so they give different witnesses, since
\(L^{\mathsf T}\) is invertible. With section 5: the witnesses of
\(w\) are exactly the vectors
\(L^{-\mathsf T}(\mathbf b_{r+2}-\mathbf b_r)\) with \(r\in I\), each
once; \(B(w)\) holds exactly when \(I\) is not empty; and by Lemma
2.2
\[
 \#\{t:\ 1\le t<\Delta,\ J(t)<1\}=|I|.
\]
This is clause (b). ∎

**The count in the closing text.** At its line 201 the closing text
states the count in these words: "the number of classes t with
J(t) < 1 equals the number of such r". Read over all \(\Delta\)
classes, this fails: the class \(t=0\) always has \(J(0)=0<1\), and
\(h(0)=0\) is not a witness. Over all classes the number is
\(1+|I|\). For \(w=(1,2,2,2)\): \(\Delta=47\), \(n_0=101/47<3\),
\(I=\{0\}\), the one witness is \((21,14,3,4)/47\), of height
\(42/47\), and both \(t=0\) and \(t=21\) have \(J(t)<1\). The second
reader restricted the count to the classes \(t\ne0\), and the claim
states it so.
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/dual_rounding|The research page that defines J(t) defines it for the nonzero classes only]],
and read on those classes the sentence of the closing text is the
count above. The closing text itself restricts its test for a witness
to \(t\ne0\), at its line 50. A further reader, who read the repair
and whose
[report](evidence/verify/focused_report_2/report.md) is kept beside
the first, notes that with this restriction the sentence at line 201
gives the intended count, and that the qualification of the count is
the only change that the statement needed. The list of the witnesses,
the criterion for \(B(w)\) and clauses (c) to (e) do not depend on
the count.

## 7. Clauses (c) and (d)

**Lengths 1 and 2.** At length 1 the word \((1)\) has
\(\Delta=2-3<0\), so the only word of 1s and 2s with \(\Delta>0\) is
\((2)\). At length 2, \(\Delta>0\) needs \(2^A>9\), so \(A=4\) and
the word is \((2,2)\). For \((2)\), \(r_0=1=\Delta\). For
\((2,2)\), \(r_i=3+4=7=\Delta\). So every state of these two words
is 1, and by Lemma 1.2 the height of every \(\lambda\in\Lambda\) is
the integer \(\sum_jm_j\). No height lies strictly between 0 and 1,
and there is no witness. This is clause (c). The closing text
reaches it through Steps 1 to 4 of section 5; the way above is the
second reader's, and it does not use \(r+2\ne r\).

**States at least 3.** Let every state of \(w\) be at least 3. If
\(K\ge3\), the set \(I\) is empty and \(B(w)\) fails by clause (b).
If \(K\le2\), \(B(w)\) fails by clause (c). This is clause (d). ∎

## 8. Clause (e): a set of words on which step B holds

Let \(\mathcal H\) be a set of words of positive integers with
\(\Delta>0\) such that \(B\) holds on every word of \(\mathcal H\).
Let \(w\) be a word of 1s and 2s with \(\Delta>0\) in which every
\(r\) with \((e_r,e_{r+1})=(1,2)\) has \(n_r\ge3\); a word with no
such \(r\) is included. If \(K\ge3\), the set \(I\) is empty and
\(w\) has no witness by clause (b). If \(K\le2\), it has none by
clause (c). So \(B(w)\) fails, and \(w\) is not in \(\mathcal H\).

Now let \(w\) be an integral word of 1s and 2s with \(\Delta>0\). By
Lemma 1.1 every state is positive and is the quotient \(r_i/\Delta\)
of two odd integers; being an integer, it is odd. If some \(n_i=1\),
then \(2^{e_i}n_{i+1}=4\) with \(n_{i+1}\) odd, so \(e_i=2\) and
\(n_{i+1}=1\); going round the word, every letter is 2. So if \(w\)
is not \((2,\ldots,2)\), no state is 1, and every state is an odd
integer at least 3. Then every \(r\) with \((e_r,e_{r+1})=(1,2)\) has
\(n_r\ge3\), and \(w\) lies in no such \(\mathcal H\). ∎
