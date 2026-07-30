# L591 source-fidelity audit

Subject: the full `statement:` field and the two commissioned annotations of
L591 at `70354aa19b6aa4987e52373e1a79f5f6dce4df49`.

The three source hashes were checked before reading; the exact manifest and
3/3 `OK` output are in `logs/L591_source_authentication.txt`. Source formulas
were inspected in the rendered PDFs, not accepted from OCR alone:

- Ddamulira--Luca--Rakotomalala, PDF p. 2, Theorem 2;
- de Weger, PDF pp. 38--39 (printed pp. 31--32), Lemma 2.6 and its table;
- Bugeaud--Laurent, PDF pp. 2--4 (printed pp. 2--4), the standing notation,
  Theorem 3, and Corollary 1.

## Display-by-display result

| Display | Source/derivation audit | Result |
| --- | --- | --- |
| Definitions of \(K_2,K_3\) | Substituting \(l=2,3\) into \(1.4\,30^{l+3}l^{4.5}\) gives exactly the displayed values. | faithful |
| \(C_A=24K_3\) | This is a declared enlargement used below, not attributed to a source. | derived correctly |
| (A.1) | Field, degree, nonzero integer coefficients, \(D_0=\max(|d_j|,3)\), nonvanishing, integer \(A_j\), height floor, strict direction, and every factor of the printed constant match Theorem 2. | faithful |
| (A.2) | For \(d_L=1\), the source exponent is \(K_l A_1\cdots A_l\log(eD_0)\). The \(B=1,2,\ge3\) split proves \(\log(eD_0)\le(21/10)\log(eB)\); the \(e|L|\) loss is absorbed by 4 because the remaining exponent is \(>1\). | derived correctly |
| (A.3) | Integer choices \(A_1=2,A_2=1\) give \(4K_2(2)(1)=8K_2\); unique factorization excludes zero. | derived correctly |
| (A.4) | \(h(a/b)=\log\max(a,b)\), \(A_3=\lceil\log\max(a,b)\rceil\), and \(2A_3<4H(a,b)\) for distinct positive odd \(a,b\). The exact inverse-exp leg proves \(24\log3\log2>16\). | derived correctly |
| (B.1) | The \(V_j\), ordering, \(V_{n-1}^+\), \(B_0,B_n,B',B,W\), prime \(q\), valuation normalization, Kummer degree, coefficient order, and nonvanishing all match printed Lemma 2.6. The printed \(W\)-term really uses \(B\), not \(B'\); the apparently redundant \(B'\) is source-literal. | faithful |
| (B.2) | \(C_1(p,n)\), \(a_1^n n^{n+5/2}q^{2n}(q-1)\log^2(nq)\), both \(p,f_P,d\) factors, \(V_1\cdots V_n\), and the two terminal factors match the rendered formula. | faithful |
| de Weger table | All 21 entries and the \(p\ge5\) formula \(C_1=C'_1(2+1/(p-1))^2\) match printed p. 32. The Yu-1989 rider is not silently used. | faithful |
| (B.3) | At \(p=2,L=\mathbb Q,d=e_P=f_P=1\), the source factors specialize to \(3^n(\log2)^{-(n+2)}\) and the displayed terminal factors. The displayed \(56e/15\) branch is valid only for \(2\le n\le7\). | faithful with the card's explicit \(n\le7\) annotation |
| (C.1) | Unit, local-field, \(D,e,f,g\), height, \(b'\), independence, coefficient 24, \(D^4\), squared maximum, and weak inequality all match Theorem 3. | faithful |
| Corollary 1 | Replacing \(g\) by \(p^f-1\) matches the printed corollary. | faithful |
| (C.2) | For \(p=2,\alpha_1=3,\alpha_2=1/m\), odd \(m\), one has \(D=f=g=1\), \(\log A_1=\log3\), \(\log A_2=\log H_m\), and multiplication by the odd unit \(m\) preserves valuation. The \(10\log2\) term is dominated by 10. | derived correctly |
| (C.3) | Standard two-adic LTE gives 1 for odd \(d+r\) and \(2+v_2(d+r)\) for even \(d+r\). | derived correctly |
| (I.1)--(I.2) | \(a,b\le M\) enlarges \(H(a,b)\) to \(\max(\log M,0.16)\); on the stated fiber identity, \(\log2<1\) removes the multiplicative \(\log2\) loss in the correct direction. | derived correctly |
| (I.3)--(I.4) | The rational-unit specialization of (C.1) and the explicitly conditional invocation of (B.3) retain their independence/Kummer/order riders and their squared/first-power coefficient dependence. | derived correctly |
| (I.5)--(I.8) | Dividing (I.5) gives the positive logarithmic form. The loose bound \(\max(a,b)\le R_T(b+1)\), monotonicity after \(b\ge\lceil\kappa_T\rceil+1\), and the contradiction defining \(b_T\) yield \(b<b_T\), \(a\le R_Tb_T\). | derived correctly |
| (I.9) | When the two right-hand valuations agree, division by the common power of 2 and by the odd unit \(u'\) gives exactly the displayed valuation; Bugeaud--Laurent or signed LTE then gives a computable bound. | derived correctly |
| 21/10 annotation | The disjoint leg gives \(0.001387711331890\ldots < 21/10-(1+\log3)<0.001387711331891\ldots\). The worst exceptional endpoint is \(B=1\). | correct |
| \(n\le7\) annotation | The negative control replacing the \(n=8\) branch by \(56e/15\) goes red. | correct and necessary |

## Refuting consequence

The source imports and their three interfaces survived the fidelity audit, but
the full statement does not. Degenerate-case item 5 fixes
\((\mu,\mu',c)\), then says that at \(c=0\) an infinite affine family can
occur. For fixed positive \(\mu,\mu'\), two solutions would imply

\[
2^{a-a'}=3^{b-b'},
\]

so unique factorization forces \(a=a'\), \(b=b'\). There is at most one
solution pair. Interpreting "family" as varying the fixed type changes the
quantified object and does not repair the sentence as written.

Verdict for the pinned full statement: **refuted-as-stated**. The repair is
local: delete the infinite-family assertion or replace it by "at most one
exponent pair; the logarithmic form can vanish for the matching
\(\langle2,3\rangle\)-ratio." No L577(C) or L577(D) change is implicated.
