---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/selector_theorem
title: Symbolic finite-frame selector for the usable depth collapse
desc: |
  Bar item 4's selector theorem at candidate rung: one exact integer A
  (thresholds (A,2A,3A)) makes the four-case frame rule satisfy all
  three UC_mS(j,3) clauses at every depth passing the exact ladder
  window (W), the coefficient gap (G), and cross-conductor coprimality
  — (H4), the finite tie datum, is DELETED: h4_level_free (candidate)
  proves its inequalities automatic at every W1-admissible depth except
  the single adjacent pattern m = 2, a_j = 1, where the datum is false
  on the live ladder and the conclusion survives regardless — uniform
  as an implication over convergent levels j >= 8; existence of such a
  depth at every level is not claimed. Checker:
  evidence/depth_free/selector_certify.py.
tags: []
sources: []
created: 2026-07-30T09:16:32Z
updated: 2026-07-30T09:16:32Z
---

# Symbolic finite-frame selector for the usable depth collapse

**Standing:** candidate proof awaiting adversarial audit; author-recorded,
tier 0.

This dossier composes L618(i)–(iii) (tier 0 candidate), L372/Theorem CG
(tier 1), L375(i) (tier 2), L337(N1/N6) (tier 0), and the candidate
(S1)/(S2) size package of
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/s1_size_lemma|s1_size_lemma]]
(the proof consumes its (S1)/(S2)/Corollary D edges). The latter is cited at
its recorded standing, not silently promoted. The statement is conditional on
two explicit ladder inequalities and a finite valuation datum; it does
**not** assert that those hypotheses hold at every convergent level.

The new structural point is that one exact integer \(A\) suffices:
\[
  (A,B,C)=(A,2A,3A).
\]
The eleven endpoint families then collapse to four base bounds and seven
strict defect/base comparisons. The hypotheses are written entirely in ladder
data; no desired normalized-coefficient inequality is assumed.

## Precise result

<!-- BEGIN PRECISE STATEMENT -->

**Candidate Selector Theorem (conditional uniform usable-depth frame).**
Let
\(\alpha=\log _2 3\), let \(p_i/q_i\) be its convergents, and put
\[
 D_i=2^{p_i}-3^{q_i}.
\]
Let \(s_j=(e_1,\ldots,e_{q_j})\) be the standard word
\(s_0=(1)\), \(s_1=(2)\),
\(s_j=s_{j-1}^{a_j}s_{j-2}\), and write
\[
 E_0=0,\qquad E_s=e_1+\cdots+e_s.
\]
Fix a convergent level \(j\ge8\). Choose a depth index \(r\) with
\(3\le r\le j-2\) (the depth index throughout; the defect count, written
\(R\) in the fences below, stays 3), and set
\[
 m=j-r,\qquad b=p_{r+1}+p_r-2,\qquad K=K_{r,j},
\]
where \(K_{r,j}\) is L618's whole depth continuant. The following are
the selector hypotheses.

1. **(H1: uncovered level — scoping only.)** Cond\(_3(j)\) fails, meaning
   \[
   q_j-3q_{j-1}<0
   \quad\text{or}\quad
   \left(q_j-3q_{j-1}\ge0\ \text{and}\
   3^{q_j-3q_{j-1}}<49^4q_{j+1}^4\right).         \tag{C3}
   \]
   This hypothesis scopes the theorem to the levels the staircase cover
   leaves open — the levels bar item 4 names. No step of the proof
   consumes (C3): the conclusion holds from (H2)–(H3) and \(j\ge8\)
   alone, so the implication is true, a fortiori, without (H1).

2. **(H2: conductor selection, after size.)**
   \(\gcd(D_r,D_j)=1\). Operationally, the depth is first retained by
   (H3), and this gcd is tested only afterward. No universal
   cross-conductor claim is made.

3. **(H3-W: exact ladder window.)** With
   \[
     N=2(p_{r+1}-p_r)-b-23,
   \]
   one has \(N\ge0\) and
   \[
   2^Nq_{r+1}^{\,4}>
   \left(q_j(q_j+q_{j+1})9^{m-2}\right)^4. \tag{W}
   \]

4. **(H3-G: exact ladder coefficient gap.)**
   \[
      q_j>2^{m+1}. \tag{G}
   \]

5. **((H4) — deleted; notation retained.)** Put
   \[
      \nu=\begin{cases}0,&m\ \text{odd},\\ q_r,&m\ \text{even},\end{cases}
      \qquad \tau=q_j-1-\nu,
      \qquad u(s,d)=E_s-[d=-1].
   \]
   These are notation for the parity argument below, no longer a
   hypothesis. The original (H4) — the finite tie datum
   \(\operatorname{TieOK}(r,j,A)\), explicit valuation inequalities at
   the at most two \(u=b\) shapes — is DELETED:
   [[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free|h4_level_free]]
   (candidate, tier 0) proves the needed inequalities automatic at
   every W1-admissible depth whenever \(j-r\ge3\), or \(j-r=2\) with
   \(a_j\ge2\) (block valuations exactly \(p_r\) and \(2p_r\), floor
   strictly above \(2p_r\)); in the single remaining pattern
   \(j-r=2,\ a_j=1\) the printed datum is FALSE on the live ladder
   (\((r,j)=(13,15)\): \(A=190555\), height floor \(-p_{13}<0\), tie
   active) and the theorem's conclusion survives anyway: there
   \(u_3\le E_\tau<b\), so the \(u_1=b\) branch is vacuous. The proof
   below consumes the lemma, never a level-indexed datum.

Define \(A\) by the exact finite rule
\[
 A=\min\left\{a\in\mathbb Z:\ a\ge2,\quad
       3^{a+1}|D_j|>2^{b+5}K\right\},             \tag{A}
\]
and set
\[
        B=2A,\qquad C=3A.                         \tag{T}
\]
The hypotheses prove \(2\le A<B<C\le q_j-2\) and
\(E_{C+1}\le b+1\), so these are valid seam thresholds.

For the tie notation the parity argument uses, first note that L618's
recurrence gives \(v_3(K)=\nu\). If
\(\tau\notin[A+2,q_j-1]\), no tie can arise. Otherwise form
\[
 \mathcal U=
 \{(s,d):A\le s\le\tau-2,\ d\in\{\pm1\},\ u(s,d)=b\}.
\]
The height monotonicity gives \(|\mathcal U|\le2\). For
\((s,d)\in\mathcal U\), put
\[
\begin{aligned}
 X_{s,d}&=(-1)^{r+1}K+dD_r3^{q_j-1-s},\\
 w_{s,d}&=v_2(X_{s,d}),\\
 \mathcal V_{s,d}
 &=\{(t,\epsilon):s<t<\tau,\ \epsilon\in\{\pm1\},\
              u(t,\epsilon)-b=w_{s,d}\}.
\end{aligned}
\]
Again \(|\mathcal V_{s,d}|\le2\). The finite inequalities the deleted
(H4) carried here —
\[
 \max\!\left(
 w_{s,d},
 \left\{
 v_2\!\left(
 X_{s,d}+\epsilon D_r2^{w_{s,d}}3^{q_j-1-t}
 \right):(t,\epsilon)\in\mathcal V_{s,d}
 \right\}\right)
 <E_\tau-1-b
\]
for every \((s,d)\in\mathcal U\), with every displayed block nonzero —
are now conclusions of
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free|h4_level_free]]
exactly where the proof needs them: under (W1), \(X_{s,d}\ne0\) with
\(w_{s,d}=p_r\) exactly, every equality-case block valuation is exactly
\(2p_r\), and the floor \(E_\tau-1-b\) exceeds \(2p_r\) whenever
\(j-r\ge3\), or \(j-r=2\) with \(a_j\ge2\); in the remaining pattern
\(j-r=2,\ a_j=1\) the floor inequality is false and unneeded — there
\(u_3\le E_\tau<b\), so \(\mathcal U=\emptyset\) and no tie case
arises.

Now take three distinct interior seams
\[
 1\le S_1<S_2<S_3\le q_j-1
\]
and signs \(d_i\in\{\pm1\}\). The move at \(S_i\) is, in 1-indexed
letters,
\[
 (e_{S_i},e_{S_i+1})
 \longmapsto(e_{S_i}+d_i,e_{S_i+1}-d_i);
\]
assume the moved word \(w'\) is letter-valid, and put
\(u_i=u(S_i,d_i)\). The four raw monomials are
\[
\begin{aligned}
 T_0&=(-1)^{r+1}K2^b,\\
 T_i&=d_iD_r2^{u_i}3^{q_j-1-S_i}\qquad(1\le i\le3).
\end{aligned}
\]
Each term may independently be traded at most once by
\[
 (e_2,e_3)\longmapsto(e_2+p_j,e_3-q_j),
\]
which uses \(2^{p_j}\equiv3^{q_j}\pmod {D_j}\).  The selector below
exhibits admissible frames with the base trade fixed to zero; it does not
claim to classify every allowed trade pattern.  (Adding one trade to all
four terms is in any event a global shift erased by the two coordinate
minima.)  Select
\[
\begin{array}{c|c|c}
\text{frame}&\text{seam condition}&(k_0,k_1,k_2,k_3)\\ \hline
F_0&S_1\ge A&(0,0,0,0)\\
F_3&S_1<A,\ S_3\le C&(0,1,1,1)\\
F_2&S_1<A,\ S_3>C,\ S_2\le B&(0,1,1,0)\\
F_1&S_1<A,\ S_3>C,\ S_2>B&(0,1,0,0).
\end{array}                                      \tag{F}
\]
These four cases are disjoint and total. Let \(m_2,m_3\) be the two
coordinate minima after the selected trades, and let \(C'\) be the
integer obtained after subtracting those minima.

Then all three clauses of \(\operatorname{UC}_{m}S(j,3)\) hold:

1. each of the four normalized monomial magnitudes, with \(K\) and
   \(|D_r|\) kept as whole coefficients, is strictly below
   \(|D_j|/4\);
2. the explicit valuation witness gives \(C'\ne0\);
3. \(m_2\ge0\), \(m_3\le0\), and the inverse-free unit chain is
   \[
      2^{m_2}C'\equiv
      3^{-m_3}D_r\rho(w')\pmod {D_j}.             \tag{U}
   \]

Consequently
\[
       0<|C'|<|D_j|\qquad\text{and}\qquad D_j\nmid\rho(w').
\]
The same residue/divisibility exclusion holds for \(3n+c\),
\(c\in\{+1,-1\}\): changing \(c\) negates the numerator and the whole
collapsed sum. No positivity inference is used.

**Exact base boundary and both census conventions.**
This selector is an **interior-only standard-cut census**, using the
\(q_j-1\) interior seams and excluding the wrap seam; it does not count
redundant linear cuts. Beside it, the **all-cyclic absolute-seam census**
uses all \(q_j\) cyclic seams, including the wrap, exactly once on the
fixed standard representative. At \(j = 3, 4, 5, 6\), the all-cyclic
absolute-seam census has
**80 / 1,760 / 85,280 / 187,408** formal signed configurations, while
the interior-only standard-cut census has
**32 / 1,320 / 79,040 / 176,800**. The exact direct tables have zero
letter-valid hits in both conventions. At \(j=3\), formal exclusion is
false: the interior convention has two formal hits, with quotients 23 and 53,
and the all-cyclic convention has seven, with quotients
23, 20, 53, 65, 85, 16, 61. The selector begins at \(j\ge8\); it neither
replaces the base tables nor characterizes the known residuals at
\(j=4,5,6\).

**Statement fences and mandatory controls.**
The scope is standard convergent cells only: no semiconvergent, no
defect count \(R\ge4\), no area-4 conclusion, no mixed \(2+1\) rung,
and no descent certificate. The real **3n-1 twin** at
\((K,A)=(7,11)\) remains outside the conclusion because \((7,11)\)
is not a convergent pair. At \(m=2\), \(K_{j-2,j}=A_j\), and the raw
integer, term tuple, and all four frame predicates are
**W2S predicate-for-predicate**.

The statement answers **L5** only by consuming integrality and seam
position jointly. It answers **L118** only by coupling the closure
congruence to the conductor-size window. As **L167** requires, this is
an exclusion and makes **no descent** claim. Under the
**c-scaling covariance** test, the conclusion reads
**residue/divisibility** data and a strict size window, never
**positivity** or any other scaling-covariant quantity alone.

The base coefficient remains the whole \(K_{r,j}\); no modular
inversion, cut-selection or wrap-transport margin, moving-quotient bound,
or Bajpai--Bennett input is used. Cross-conductor gcd is tested only
after the size hypotheses. There is no universal gcd claim:
\((j,m)=(11,7)\) has gcd \(23\), exactly as Theorem CG records.

**Quantifier and strength fence.**
The theorem is uniform as an implication: for every Cond\(_3\)-failing
convergent \(j\ge8\), any depth satisfying (H2)–(H3) is usable. It does
not claim unconditionally that such a depth exists at every level.
Conditions (W), (G), and the choice \((A,2A,3A)\) are proved sufficient
windows, not exact necessities. In particular, the threshold \(A\) is
the least integer for the displayed mechanical-height upper bound, not
the exact least threshold for every individual standard word.

<!-- END PRECISE STATEMENT -->

## Proof

### 1. The height law and the normalized frames

The standard-word limit is the characteristic mechanical word of slope
\(\alpha\):
\[
 e_s=\lfloor\alpha(s+1)\rfloor-\lfloor\alpha s\rfloor
 \quad(s\ge1),
\]
with the indexing shifted so that its first letter is \(2\). Equivalently,
for every prefix used here,
\[
       E_s=\lfloor\alpha(s+1)\rfloor-1.            \tag{H}
\]
This is the standard continued-fraction construction of the characteristic
word: its standard prefixes have directive sequence
\((a_1,a_2,\ldots)\) and obey
\(s_j=s_{j-1}^{a_j}s_{j-2}\), with initial words \((1),(2)\);
therefore they agree with the recursively defined \(s_j\). Telescoping
the displayed letter formula gives (H). Since \(\alpha\) is irrational,
\[
       \alpha-2<E_s-\alpha s<\alpha-1.             \tag{HD}
\]
This is the C-R4 constant with no level-dependent error.

Letter-validity and \(S_1<S_2<S_3\) imply
\(u_1\le u_2\le u_3\). Also
\[
 p_j-1>b,
\]
because \(r\le j-2\) gives
\(p_j\ge p_{r+1}+p_r=b+2\). Hence a traded defect can never set the
2-minimum. Reading the last traded seam gives
\[
\begin{array}{c|c|c}
&m_2&m_3\\ \hline
F_0&\min(b,u_1)&0\\
F_3&b&-1-S_3\\
F_2&\min(b,u_3)&-1-S_2\\
F_1&\min(b,u_2)&-1-S_1.
\end{array}                                      \tag{M}
\]
Once \(E_{C+1}\le b+1\), (HD) turns these into the endpoint expressions
used below:
\[
\begin{array}{c|l}
F_0&
K2^{b-E_A+1},\
|D_r|2^{E_s-E_A+1}3^{q_j-1-s}\\[1mm]
F_3&
K3^{C+1},\
|D_r|2^{E_s+p_j-b}3^{C-s}\\[1mm]
F_2&
K2^{b-E_{C+1}+1}3^{B+1},\
|D_r|2^{E_s+p_j-E_{C+1}+1}3^{B-s},\
|D_r|2^{\max(0,E_s-b)}3^{q_j+B-s}\\[1mm]
F_1&
K2^{b-E_{B+1}+1}3^A,\
|D_r|2^{E_{A-1}+p_j-E_{B+1}+1},\
|D_r|2^{\max(0,E_s-b)}3^{q_j+A-1-s},\
|D_r|2^{E_s-E_{B+1}+1}3^{q_j+A-1-s}.
\end{array}                                      \tag{E}
\]
The seam ranges are exactly those specified by (F). Thus (E) is the
eleven-family endpoint list: two families in \(F_0\), two in \(F_3\),
three in \(F_2\), and four in \(F_1\).

### 2. What the ladder-only hypotheses buy

For \(r\ge3\),
\[
 \epsilon_r=\frac4{q_{r+1}}+\frac4{q_{r+2}}
 \quad\text{satisfies}\quad
 \epsilon_r+\frac3{100}<1
\]
(the worst permitted index is \(r=3\), where \(q_4=12,q_5=41\)).
Taking base-2 logarithms in (W) gives
\[
\frac{p_{r+1}-p_r}{2}
-\log_2\!\left(
\frac{q_j(q_j+q_{j+1})9^{m-2}}{q_{r+1}}
\right)-1
>\frac{b+19}{4}.                                 \tag{Wlog}
\]
Candidate Corollary D, obtained from (S1)'s upper edge and (S2)'s lower
edge, says
\[
\Delta:=\log_2|D_j|-\log_2K-\frac b2
\ge
\frac{p_{r+1}-p_r}{2}
-\log_2\!\left(
\frac{q_j(q_j+q_{j+1})9^{m-2}}{q_{r+1}}
\right)-\epsilon_r-\frac3{100}.
\]
Consequently
\[
             4\Delta>b+19.                       \tag{D}
\]
This is derived from the ladder inequality (W); it is not assumed as a
normalized coefficient bound.

The opposite edges of (S1)/(S2), exactly as in the worked \(F_0\)
comparison, give
\[
\begin{aligned}
G_p&:=\log_2K+b-\log_2|D_r|-p_j+1\\
   &>\log_2q_j-(m-1)-\epsilon_r-\frac{97}{100},\\
G_\alpha&:=\log_2K+b-\log_2|D_r|-\alpha q_j+1\\
   &>\log_2q_j-(m-1)-\epsilon_r-\frac{117}{100}.
\end{aligned}                                    \tag{Gaps}
\]
Here \(|q_j\alpha-p_j|<1/q_{j+1}<1/5\). Since (G) gives
\(\log_2q_j>m+1\) and
\(\epsilon_r+117/100<2\), both gaps are strictly positive. Equivalently,
\[
 R_p:=\frac{|D_r|2^{p_j}}{K2^{b+1}}<1,\qquad
 R_\alpha:=\frac{|D_r|3^{q_j}}{K2^{b+1}}<1.       \tag{R}
\]
Again, (R) is a proved consequence of ladder data, not a coefficient
hypothesis.

### 3. The thresholds fit

Write
\[
 x=\frac{b/2-\Delta+5-\alpha}{\alpha}.
\]
Rule (A) is equivalently
\[
             A=\max(2,\lfloor x\rfloor+1),        \tag{Afloor}
\]
so \(A>x\). If \(x\ge1\), then \(A\le x+1\). Using (D),
\[
\begin{aligned}
\log_2\!\left(\frac{4K3^{3A+1}}{|D_j|}\right)
&\le b-4\Delta+17+\alpha\\
&<\alpha-2<0.
\end{aligned}
\]
If \(x<1\), then \(A=2\); since \(r\ge3\) gives \(b\ge25\), (D) yields
\[
 \frac b2+\Delta>\frac{3b}{4}+\frac{19}{4}
 >7\alpha+2,
\]
and the same inequality \(4K3^{3A+1}<|D_j|\) follows. Thus
\[
                  4K3^{C+1}<|D_j|.               \tag{F3base}
\]

If \(x\ge1\), (HD), \(A\le x+1\), and (D) give
\[
 E_{C+1}
 <\frac{3b}{2}-3\Delta+14+2\alpha<b+2.
\]
If \(x<1\), then \(C=6\) and
\(E_7<8\alpha-1<b+2\). Since \(E_{C+1}\) is integral,
\[
                  E_{C+1}\le b+1.                \tag{cross}
\]
Also, when \(x\ge1\),
\[
 C\le3x+3
 <\frac{3(b+1)}{4\alpha}
 <\frac{3q_j}{4}\le q_j-2.
\]
The middle strict inequality uses
\(b+1\le p_j-1<\alpha q_j\); the last uses \(j\ge8\).
For \(x<1\), \(C=6\le q_j-2\) directly. Hence all four selector
rectangles are well-defined.

### 4. All eleven symbolic endpoint inequalities

Define
\[
       U=\frac{K2^{b+3}}{3^{A+1}},
       \qquad V=K3^{3A+1}.
\]
By (A), \(4U<|D_j|\); by (F3base), \(4V<|D_j|\).
Applying (HD) pointwise to (E) gives the following complete table.

| family | symbolic upper comparison |
|---|---|
| \(F_0.\mathrm{base}\) | \(M<U\) |
| \(F_0.\mathrm{defect}\) | \(M<M_{F_0,\mathrm{base}}R_\alpha\) |
| \(F_3.\mathrm{base}\) | \(M=V\) |
| \(F_3.\mathrm{defect}\) | \(M<M_{F_3,\mathrm{base}}R_p\) |
| \(F_2.\mathrm{base}\) | \(M<U\) |
| \(F_2.\mathrm{defect12}\) | \(M<M_{F_2,\mathrm{base}}R_p\) |
| \(F_2.\mathrm{defect3}\) | \(M<M_{F_2,\mathrm{base}}R_\alpha\) |
| \(F_1.\mathrm{base}\) | \(M<U/3\) |
| \(F_1.\mathrm{defect1}\) | \(M<M_{F_1,\mathrm{base}}R_p\) |
| \(F_1.\mathrm{defect2}\) | \(M<M_{F_1,\mathrm{base}}R_\alpha\) |
| \(F_1.\mathrm{defect3}\) | \(M<M_{F_1,\mathrm{base}}R_\alpha\) |

The executable also locates the literal finite maximum in each displayed
family.  Its comparison
\[
 2^{E_s-E_t}>3^{s-t}
 \quad\Longleftrightarrow\quad
 q_j(E_s-E_t)>p_j(s-t)                            \tag{Max}
\]
is exact for \(0<s-t<q_j\), not a floating-point surrogate.  Indeed, any
distinct rational \(g/h\) with \(0<h<q_j\) differs from \(p_j/q_j\) by at
least \(1/(hq_j)>1/(q_jq_{j+1})\), whereas the convergent error is smaller
than \(1/(q_jq_{j+1})\).  Thus \(g/h\) cannot lie strictly between
\(\alpha\) and \(p_j/q_j\).  Below the unique crossing \(E_s=b\), the
late-untraded family decreases as \(3^{-s}\); above it, (Max) supplies its
maximum.  This proves that the eleven values checked by the executable are
complete endpoint maxima, not sampled witnesses.

For completeness, the seven ratio calculations are as follows.
Writing \(\eta_s=E_s-\alpha s<\alpha-1\):

- \(F_0\): base minus defect in base-2 logarithms is
  \(\log_2K+b-\log_2|D_r|-\alpha q_j+\alpha-\eta_s>G_\alpha\).
- \(F_3\) and \(F_2.\mathrm{defect12}\): the same difference is
  \(\log_2K+b-\log_2|D_r|-p_j+\alpha-\eta_s>G_p\).
- \(F_1.\mathrm{defect1}\): use
  \(E_{A-1}<\alpha(A-1)+(\alpha-1)\); the gap is \(>G_p\).
- \(F_1.\mathrm{defect3}\): cancellation of the common \(m_2\) gives
  a gap \(>G_\alpha\).
- For the late untraded terms \(F_2.\mathrm{defect3}\) and
  \(F_1.\mathrm{defect2}\), split at \(E_s=b\). Below the crossing,
  monotonicity and \(s\ge C+1\) or \(s\ge B+1\) give a gap
  \(>G_\alpha+1\). Above it, (cross) gives a gap \(>G_\alpha\).

Thus every defect is smaller than its case's base, and every one of the
four terms is \(<|D_j|/4\). This proves the size clause without assuming
it.

### 5. The valuation witness

Here \(v_3(A_n)=q_{n-2}\) because the last summand of \(H_n\) is a
3-adic unit, while \(v_3(B_n)=0\).  Starting from
\(K_{r,r}=0,\ K_{r,r+1}=1\), L618's recurrence therefore gives, by
induction,
\[
 v_3(K_{r,j})=
 \begin{cases}0,&j-r\ \text{odd},\\q_r,&j-r\ \text{even}.\end{cases}
\]
For an even depth at least four, the \(A_jK_{r,j-1}\) summand has
valuation \(q_{j-2}>q_r\) and the \(B_jK_{r,j-2}\) summand has valuation
exactly \(q_r\); for odd depth the \(B_jK_{r,j-2}\) summand is the unique
3-adic unit.  This also proves that no cancellation is hidden in the
parity rule.

The same recurrence also shows that \(K_{r,j}\) is odd: \(H_n\), hence
\(A_n\), is odd, \(B_n\) is even, and the induction starts from the odd
value \(K_{r,r+1}=1\).  Every \(D_r\) is odd as well.  Thus, after its
3-power is removed, each coefficient used in the following parity argument
is a 2-adic unit.

In \(F_1,F_2,F_3\), the last traded defect has normalized 3-exponent
zero and coefficient \(dD_r\), a 3-adic unit. The base, earlier traded
defects, and later untraded defects all have strictly positive normalized
3-exponent. Hence \(v_3(C')=0\).

In \(F_0\),
\[
 v_3(T_0')=v_3(K)=\nu,\qquad
 v_3(T_i')=q_j-1-S_i.
\]
The defect valuations strictly decrease. The only possible tie is
\(S_3=\tau\). After division by \(3^\nu\), an odd number of terms at the
minimum 2-valuation is nonzero modulo 2. In the even case,
\(u_1=u_2\) would force adjacent seams with signs \((+1,-1)\) and a
middle letter \(1\), which the two moves make nonpositive.  Since
\(u_1\le u_2\le u_3\), if \(u_1<b\) the minimum is therefore attained
once, while if \(b<u_1\) the base is the unique minimum.  Thus an even
multiplicity can occur only when \(u_1=b\).

The only possible \(u_1=b\) shapes are \(\mathcal U\). For one such
shape, the first two terms form \(X_{s,d}\), of 2-valuation \(w_{s,d}\).
If \(u_2-b<w_{s,d}\), the first-three-term block has valuation
\(u_2-b\), which is strictly below \(u_3-b\): equality \(u_2=u_3\)
would be the same letter-invalid adjacent \((+1,-1)\) pattern.  If
\(u_2-b>w_{s,d}\), its valuation remains \(w_{s,d}\).  Only equality
can raise the minimum by cancellation, and these are precisely the
finite cases in \(\mathcal V_{s,d}\). By the level-free valuation lemma
([[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free|h4_level_free]],
candidate, consumed at its recorded standing): under (W1),
\(w_{s,d}=p_r\) exactly and every equality-case block valuation is
exactly \(2p_r\), both strictly below the last-term floor
\(E_\tau-1-b\) whenever \(j-r\ge3\), or \(j-r=2\) with \(a_j\ge2\) —
therefore the two blocks have unequal 2-valuations, so \(C'\ne0\). In
the one remaining pattern \(j-r=2,\ a_j=1\) this case never arises:
there \(u_3\le E_\tau<b\), so \(u_1=b\) cannot occur and the
\(u_1<b\) branch above already closes the argument — the original
finite datum (H4) is FALSE in that pattern on the live ladder
(\((r,j)=(13,15)\)) and is consumed nowhere.

### 6. The inverse-free conclusion and the sign-site

L618(i) gives
\[
 \rho_jD_r-\rho_rD_j=(-1)^{r+1}2^bK.
\]
A seam move contributes
\(d_iD_r2^{u_i}3^{q_j-1-S_i}\), so
\[
       \sum_{i=0}^3T_i\equiv D_r\rho(w')\pmod {D_j}.
\]
Each one-step trade preserves this congruence. Clearing the common
2-factor and the negative 3-minimum gives (U), with no inverse.
Four strict \(|D_j|/4\) bounds and the valuation witness give
\(0<|C'|<|D_j|\). Since \(D_j\) is odd, \(3\nmid D_j\), and
\(\gcd(D_r,D_j)=1\), divisibility of \(\rho(w')\) would force
\(D_j\mid C'\), a contradiction.

The \(+1\) sign-site is explicit: it enters the Böhm--Sontacchi numerator
\(\rho\), hence the L618 determinant, and in each seam contribution it
appears in the signed lattice offset
\[
        u_i=E_{S_i}-[d_i=-1].
\]
The pinch itself is residue/divisibility plus the conductor-size window.
Nothing uses the sign of \(C'\) or any positivity statement, so the
\(c=-1\) numerator is merely the exact negation. This also explains why
the \(c=|D_j|\) saturation control refuses the size predicate rather than
transporting a false exclusion.

## Exact horizon corollary

The checker verifies the hypotheses, the full eleven-family table, the
former (H4) data (now checked instances of h4_level_free's exact
\(p_r\)/\(2p_r\) law), the determinant, and the unit-chain controls at
the following pairs:

| \(j\) | \(r\) | \(m\) | selector \((A,B,C)\) |
|---:|---:|---:|---:|
| 8 | 6 | 2 | \((64,128,192)\) |
| 10 | 8 | 2 | \((678,1356,2034)\) |
| 11 | 8 | 3 | \((679,1358,2037)\) |
| 12 | 8 | 4 | \((680,1360,2040)\) |
| 13 | 8 | 5 | \((684,1368,2052)\) |

These are sufficient selector triples, not claimed to be exact extrema.
They independently re-close the exact horizon already covered by the
\(j=8\) and shared-threshold dossiers. The finite tie data — formerly
\((H4)\) hypotheses, now checked instances of h4_level_free's exact
law (\(w=p_r\), blocks \(2p_r\)) — are:

- \(j=8\): \(u=b\) shape \((358,-1)\), block valuations \(84,168\),
  last-term floor \(400\);
- \(j=10,11,12,13\): \(u=b\) shape \((16265,-1)\), block valuations
  \(1054,2108\), last-term floors \(23672,99961,149415,276212\).

The height-shape list may be reused at a later level only after its largest
index is known to lie in a common standard-word prefix. The block valuations
remain explicit data; prefix agreement alone is not asserted to prove their
stability. This was the exact scope of the deleted (H4);
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free|h4_level_free]]
now carries these valuations uniformly under (W1), and the listed data
stand as its checked instances (\(84 = p_6\), \(1054 = p_8\), blocks
doubled exactly).

## Verification contract

Run, from the door's `evidence/depth_free/` directory:

```sh
python3 selector_certify.py --dossier ../../selector_theorem.md \
  --output output/selector_certify_output.json
```

The driver uses only exact integers and `Fraction`, takes its dossier and
output paths as arguments, pins the five threshold triples, checks all eleven
symbolic bounds, and executes the mandatory five-test battery against this
page's precise-statement block. Its deterministic control census is 797/797
at \(j=8\), with full word/numerator rebuilds, and 120/120 at each of
\(j=10,11,12,13\), with cross-depth identities and no modular inverse.
Expected runtime is about one minute; exit 0 with an empty failure list is
the pass condition.

## Limitations

This is the bar-item-4 conditional skeleton promised by the plan. It does not
prove that (W) and (G) admit a coprime depth at every future
Cond\(_3\)-failing level. The \(q_{j+1}\) dependence is displayed in (W), not
hidden: a giant next partial quotient can destroy a fixed depth. L328's
effective irrationality measure is relevant to any future all-level
depth-existence theorem, but no stronger consequence of L328 is claimed here.
The mixed \(2+1\) rung remains outside this cell's charge.
