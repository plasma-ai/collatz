---
name: research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation
title: Candidate AP-ramp irrationality proof
desc: |
  The self-contained candidate proof: collapse of the AP-ramp seed to a
  single Tschakaloff value, the specialized 2-adic Tschakaloff lemma
  (integer linear forms, exact valuation vs Archimedean height, the
  3^89 < 2^144 certificate), tail transport, and the DIV*-and-H1
  membership of the family. Author-recorded, tier 0; refutation-failed
  in the first independent cycle and the blind re-review of 2026-10-02
  (evidence/verify/). The lemma is a special case of Vaananen-Wallisser.
tags: []
sources: []
created: 2026-07-30T10:25:06Z
updated: 2026-10-07T21:31:06Z
---

# Candidate AP-ramp irrationality proof

***

## Precise statement

For positive integers \(a,b,g\), let

\[
w_{a,b,g}=\prod_{i\geq 0}1^{\,2ai+b}0^g
\]

and let

\[
\nu(w)=-\sum_{\substack{k\geq 0\\w_k=1}}
             2^k3^{-O_{k+1}}\in\mathbb Z_2,
\qquad
O_N=\sum_{k<N}w_k .
\]

The argument below gives the following candidate theorem.

> **AP-ramp theorem.** For all \(a,b,g\geq 1\),
> \(\nu(w_{a,b,g})\notin\mathbb Q\). More generally, if a binary word
> eventually agrees with a shift of \(w_{a,b,g}\), then its \(\nu\)-value is
> irrational.

This is strictly stronger than tape infinitude for this countable family.
It is not a proof of L527: arbitrary DIV\(*\)-and-H1 words need not have an
eventually arithmetic-progression run schedule.

The only imported construction is the polynomial/integer-form algebra in
Zudilin's equations (3)--(10), whose arXiv source was read verbatim as
`evidence/assets/literature/zudilin_math0506086.tex`; that file is not held,
since no license on record permits its redistribution. The source proves an
Archimedean theorem. The 2-adic height comparison below is a transposition, not
a theorem claimed from that paper.

## 1. Collapse from two values to one

Put

\[
Q=\left(\frac32\right)^{2a},\qquad
z_1=2^{b+g}3^{-b},\qquad
z_2=2^{b+2a+g}3^{-(b+2a)}=\frac{z_1}{Q},
\]

and

\[
T_Q(z)=\sum_{i=0}^{\infty}z^iQ^{-i(i-1)/2}.
\]

All these series converge in \(\mathbb Q_2\), since every displayed \(z\)
has positive 2-adic valuation and \(v_2(Q^{-1})=2a>0\).

The start of block \(i\) and the number of earlier ones are

\[
r_i=a i(i-1)+(b+g)i,\qquad
D_i=a i(i-1)+bi.
\]

Summing the \(2ai+b\) terms in that block gives

\[
\begin{aligned}
-\sum_{j=0}^{2ai+b-1}2^{r_i+j}3^{-(D_i+j+1)}
 &=-2^{r_i}3^{-D_i}
   +2^{r_i+2ai+b}3^{-(D_i+2ai+b)}.
\end{aligned}
\]

Summing over \(i\) and collecting the quadratic powers yields the exact
identity

\[
\nu(w_{a,b,g})
  =\left(\frac23\right)^b T_Q(z_2)-T_Q(z_1).                 \tag{1}
\]

Termwise index shifting gives

\[
T_Q(z)=1+zT_Q(z/Q).                                         \tag{2}
\]

Using \(z_2=z_1/Q\) in (1)--(2),

\[
\boxed{\;
\nu(w_{a,b,g})
 =-1-\left(\frac23\right)^b(2^g-1)T_Q(z_2).
\;}                                                         \tag{3}
\]

The coefficient of \(T_Q(z_2)\) is nonzero. Thus the AP-ramp theorem is
reduced to irrationality of one value, not linear independence of two.

## 2. Specialized 2-adic Tschakaloff lemma

> **Lemma.** Let
> \[
> q=\frac{q_1}{q_2}
>   =\frac{3^{2a}}{2^{2a}},\qquad
> z=\frac{u}{v}\in\mathbb Q_{>0},
> \]
> in lowest terms, with \(u,v>0\) and \(v_2(z)=s>0\). Then
> \(T_q(z)\notin\mathbb Q\).

### Integer linear forms

Fix

\[
\beta=\frac35,\qquad m=\lfloor\beta n\rfloor,
\]

and define

\[
R_n(T;q)=\prod_{j=1}^{n}(1-q^jT)
         =\sum_{k=0}^{n}C_k(q)T^k
\]

and

\[
I_n=\sum_{t=1}^{\infty}
 R_n(q^{-t};q)\,z^{t+m}q^{-(t+m)(t+m-1)/2}.                 \tag{4}
\]

Expanding \(R_n\), shifting the inner series, and separating its first
terms gives

\[
\widetilde I_n=B_nT_q(z)-A_n,\qquad A_n,B_n\in\mathbb Z,    \tag{5}
\]

where the clearing multiplier is

\[
D_n=u^nv^m
q_1^{m(m-1)/2}q_2^{\,n^2+nm},\qquad
\widetilde I_n=D_n I_n.                                    \tag{6}
\]

Equations (4)--(6) are exactly the algebra of equations (3)--(10) in the
preserved source. Here is the denominator check, included so that this
finite algebra is independently auditable. Expanding (4) gives

\[
\begin{aligned}
B_n/D_n
 &=\sum_{k=0}^n z^{-k}C_k(q)
      q^{k(k-1)/2+km},\\
A_n/D_n
 &=\sum_{k=0}^n C_k(q)\sum_{\ell=0}^{k+m}
      z^{\ell-k}q^{k(k-1)/2+km-\ell(\ell-1)/2}.
\end{aligned}                                               \tag{6a}
\]

First, \(q_2^{n(n+1)/2}C_k(q)\) is integral. In the finite
sum for \(A_n\), one has \(-n\leq\ell-k\leq m\), so
\(u^nv^m\) clears every \(z^{\ell-k}\). If
\[
E_{k,\ell}=k(k-1)/2+km-\ell(\ell-1)/2,
\]
then
\[
-m(m-1)/2\leq E_{k,\ell}\leq n(n-1)/2+nm.
\]
Thus \(q_1^{m(m-1)/2}\) clears the possible negative
\(q\)-powers, while
\[
q_2^{n(n+1)/2+n(n-1)/2+nm}=q_2^{n^2+nm}
\]
clears \(C_k(q)\) and every possible positive \(q\)-power.
The same (simpler) check applies to \(B_n\). Hence the
\(A_n,B_n\) in (5) are indeed integers.  Because only a finite
\(k\)-sum is expanded and all shifted Tschakaloff series converge in
\(\mathbb Q_2\), the same identity (5), with these same integers, holds
at the 2-adic place.

### Exact 2-adic valuation and nonvanishing

The factors \(R_n(q^{-t};q)\) vanish for \(1\leq t\leq n\). For
\(t\geq n+1\), every factor

\[
1-q^{j-t}=1-\left(\frac{q_2}{q_1}\right)^{t-j}
\]

is a 2-adic unit. Hence the term \(t=n+1\) in (4) has strictly smaller
2-adic valuation than every later term. In particular \(I_n\neq0\), and,
writing \(e=v_2(q_2)=2a\),

\[
\begin{aligned}
v_2(\widetilde I_n)
={}&sn+e(n^2+nm)\\
 &+s(n+m+1)+e\frac{(n+m)(n+m+1)}2.                         \tag{7}
\end{aligned}
\]

Therefore

\[
\lim_{n\to\infty}\frac{v_2(\widetilde I_n)}{n^2}
=e\left((1+\beta)+\frac{(1+\beta)^2}{2}\right)
=e\frac{72}{25}.                                           \tag{8}
\]

### Archimedean height of the same integer forms

For real \(q>1\),

\[
|C_k(q)|\leq {n\choose k}q^{k(2n-k+1)/2}.
\]

Consequently the coefficient before clearing satisfies

\[
\left|\sum_{k=0}^{n}
z^{-k}C_k(q)q^{k(k-1)/2+km}\right|
\leq \left(1+|z|^{-1}q^{n+m}\right)^n .
\]

After multiplication by \(D_n\), this gives

\[
\limsup_{n\to\infty}
\frac{\log_2\max(1,|B_n|)}{n^2}
\leq
\left(1+\beta+\frac{\beta^2}{2}\right)\log_2q_1.            \tag{9}
\]

To bound \(A_n\) with the same coefficient, read (5) at the real place.
The real number \(T_q(z)\) is finite. Also, for \(t>n\),
\(0<R_n(q^{-t};q)<1\). After the raw leading scale
\[
z^{n+m+1}q^{-(n+m)(n+m+1)/2}
\]
is factored out, the absolute values of successive remaining terms are
bounded by a series whose first ratio is
\(zq^{-(n+m+1)}\) and whose later ratios are smaller. Consequently the
tail in (4) is bounded by a constant multiple of that raw leading scale
(indeed by \(2\) times that scale for all sufficiently large \(n\)).
Thus

\[
\limsup_{n\to\infty}\frac{\log_2|\widetilde I_n|}{n^2}
\leq
\frac{\beta^2}{2}\log_2q_1+(1+\beta)\log_2q_2
-\frac{(1+\beta)^2}{2}\log_2q ,
\]

which is strictly below the right side of (9). From
\(A_n=B_nT_q(z)-\widetilde I_n\) at the real place,

\[
\limsup_{n\to\infty}
\frac{\log_2\max(1,|A_n|,|B_n|)}{n^2}
\leq
\left(1+\beta+\frac{\beta^2}{2}\right)\log_2q_1.            \tag{10}
\]

For \(\beta=3/5\), the coefficient in (10) is

\[
\frac{89}{50}\log_2q_1
=e\frac{89}{50}\log_2 3,
\]

whereas (8) is \(e\cdot72/25\). The strict comparison is

\[
89\log_2 3<144.                                             \tag{11}
\]

It has the elementary integer certificate

\[
3^{89}=3^{85}3^4
<(2^8)^{17}2^8=2^{144},
\]

using \(3^5<2^8\) and \(3^4<2^8\).

### Contradiction

If \(T_q(z)=x/y\in\mathbb Q\), with integers \(x\) and \(y\neq0\), then

\[
N_n=xB_n-yA_n=y\widetilde I_n
\]

is a nonzero integer for every \(n\). By (7)--(8),

\[
\lim_{n\to\infty}\frac{v_2(N_n)}{n^2}=e\frac{72}{25},
\]

while (10) gives

\[
\limsup_{n\to\infty}\frac{\log_2|N_n|}{n^2}
\leq e\frac{89}{50}\log_2 3.
\]

This contradicts (11) and the elementary inequality
\(v_2(N)\leq\log_2|N|\) for every nonzero integer \(N\). The lemma follows.

Applying the lemma to

\[
q=Q=\frac{3^{2a}}{2^{2a}},\qquad
z=z_2=\frac{2^{b+2a+g}}{3^{b+2a}}
\]

and then using (3) proves the AP-ramp theorem.

## 3. Tail transport

For every word and cutoff \(H\),

\[
\nu(w)=P_H(w)+2^H3^{-O_H(w)}\nu(\sigma^Hw),                 \tag{12}
\]

where \(P_H(w)\in\mathbb Q\) is the finite prefix sum. The coefficient of
the tail is nonzero rational. Irrationality is therefore invariant under
shifts. If \(w'\) and \(w\) agree after \(H\), eliminating their common
tail from their two instances of (12) expresses \(\nu(w')\) as a
nonconstant rational-affine function of \(\nu(w)\). This proves the
eventual-tail extension in the theorem.

## 4. These words inhabit the DIV\(*\)-and-H1 quarry

This paragraph uses the positional vocabulary of L577 (tier 1), rather than
asserting a new claim about integer orbits. Up to the end of block \(i-1\),
the anchor start and depth are

\[
r_i=ai(i-1)+(b+g)i,\qquad d_i=2ai+b.
\]

Hence the positional anchor score is

\[
B_i=3d_i-2r_i
=-2ai^2+(8a-2b-2g)i+3b.
\]

This quadratic is strictly decreasing from some index onward. L577(A)'s
anchor-only record criterion then makes every sufficiently late anchor pd.
For such an index, the largest later score is the next score, so L577(B)'s
clearance is

\[
\begin{aligned}
Q_i
&=\max\!\left(0,\max_{j>i}\{B_j+2e_i\}\right)\\
&=\max(0,3d_{i+1}-2g)\longrightarrow\infty .
\end{aligned}
\]

By L577(E), this is precisely H1 in its eventually-always/tending form.

Also, the number of zero letters through block \(i\) is \(O(i)\), whereas
the total length is \(ai^2+O(i)\). Thus \(O_N/N\to1\), and

\[
\frac1N\log_2\frac{3^{O_N}}{2^N}
\longrightarrow\log_2 3-1>0.
\]

Since \(S_N\ge0\), the positional quantity
\((3^{O_N}/2^N)(1+S_N)\) tends to infinity: DIV\(*\) holds. Shifts and
finite modifications do not change either eventual conclusion. Therefore
the candidate theorem acts on a genuine, explicitly named
DIV\(*\)-and-H1 subfamily of TIF\(*\), rather than merely on words outside
the horn.

## 5. Verification and standing

- `evidence/util/probe.py` checked the original and collapsed \(a=1,b=2,g=1\) identity
  through 4096 bits, with certified omitted-tail valuations above 4096.
- `evidence/util/deep_probe.py` checked (1)--(3) for all \(1\leq a,b,g\leq4\) through
  1024 bits (64 cases).
- The same depth probe constructed \(A_n,B_n\) at the actual ramp
  arguments for four parameter triples and seven \(n\)-values each. All
  28 forms were integral, and all 28 residual valuations agreed exactly
  with (7).
- The proof is author-recorded tier-0 lead material and is not a corpus
  claim. The first independent fresh-context cycle (record dated
  2026-08-05, subject as of 2026-07-30) and the blind re-review of the
  lead as it stood on 2026-10-02 (`evidence/verify/rereview.md`, graded
  in `rereview_grade.md`) returned refutation-failed on §§1–4; neither
  moved a tier. The second independent cycle under `evidence/verify/`
  attacked the lead's growing-gap R1/R2 core, not this derivation.
- The fetched Zudilin primary is Archimedean and does not state this
  2-adic lemma. The lemma is nevertheless a special case of printed
  p-adic theorems: Väänänen–Wallisser (1991), Theorem 1 at \(D=1\)
  (page 226, read on its library card), at the paper's
  \(q=2^{2a}/3^{2a}=Q^{-1}\) and \(p=2\), has window value
  \(\gamma=1-\log 2/\log 3<(3-\sqrt5)/2\) and gives
  \(T_Q(z)\notin\mathbb Q\) for every \(z\in\mathbb Q^\times\); the
  lead's proof-route section reaches the same conclusion from the
  Väänänen–Wallisser (1989) SATZ at \(\ell=1\). The argument above is
  written self-contained, so validity does not rest on those imports.
  (Corrected 2026-10-07 from "literature status is unresolved"; see
  `literature.md`.)
