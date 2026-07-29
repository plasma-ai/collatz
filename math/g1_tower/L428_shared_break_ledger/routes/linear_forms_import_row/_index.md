---
name: g1_tower/L428_shared_break_ledger/routes/linear_forms_import_row
desc: |
  Card-ready, id-free draft of the explicit archimedean and 2-adic
  linear-forms import shared by the consecutive-pd exclusion, the
  demanded-valuation route, and the bounded-type hop ceiling.  The
  source statements, constants, degeneracies, and three consumption
  interfaces are pinned; the row awaits a captain-allocated claim id
  and independent source-fidelity audit.
tags: []
sources: []
status: open
created: 2026-07-29T19:00:00Z
updated: 2026-07-29T20:17:48Z
---

# g1_tower/L428_shared_break_ledger/routes/linear_forms_import_row

[[g1_tower/L428_shared_break_ledger/routes/_index|..]]

[[g1_tower/L428_shared_break_ledger/routes/linear_forms_import_row/evidence/_index|evidence/]]: Runnable exact-arithmetic checks for the id-free linear-forms
import draft: source digests, specialization constants, certified
near-convergent brackets, degeneracies, and planted false bounds.

***

**Standing: card-ready tier-0 draft; no claim id has been minted.**  The
three imported theorems below are consumed as published.  The
specializations and consumer interfaces are candidate derivations awaiting
an independent source-fidelity audit.  No novelty assertion is made.

Throughout, `log` means the real natural logarithm and `h` is the absolute
logarithmic Weil height.  Put

\[
 K_2={7\over5}\,30^5\,2^{9/2},\qquad
 K_3={7\over5}\,30^6\,3^{9/2},\qquad
 C_{\rm A}:=24K_3.
\]

These are deliberately source-literal constants, not optimized constants.

## A. Archimedean source statement

The quotation carrier is Ddamulira--Luca--Rakotomalala, arXiv
`1707.07229v1`, §2, Theorem 2 (PDF p. 2).  Its statement is the following.
Let \(\mathbb L\) be a real algebraic number field of degree \(d_{\mathbb
L}\).  Let \(\eta_1,\ldots,\eta_l\in\mathbb L\) be different from \(0,1\),
let \(d_1,\ldots,d_l\) be nonzero rational integers, and set

\[
 D_0=\max\{|d_1|,\ldots,|d_l|,3\},\qquad
 \Delta=\eta_1^{d_1}\cdots\eta_l^{d_l}-1.
\]

Choose \(A_j\) with

\[
 A_j\ge h'(\eta_j):=
 \max\{d_{\mathbb L}h(\eta_j),|\log\eta_j|,0.16\}.
\]

The carrier literally calls the \(A_j\) “positive integers.”  If
\(\Delta\ne0\), it prints

\[
\log|\Delta|>
-1.4\,30^{l+3}l^{4.5}d_{\mathbb L}^{\,2}
 (1+\log d_{\mathbb L})(1+\log D_0)A_1\cdots A_l.       \tag{A.1}
\]

There is a typographical seam worth making explicit: the carrier's own
application immediately chooses nonintegral \(A_j\)'s such as
\(\log\alpha\).  Nothing here relies on silently repairing that seam.
Every corollary below uses **integer** \(A_j\)'s and is therefore valid
under the statement exactly as printed.  The standard positive-real
form would only improve the constants.

In the rational case \(d_{\mathbb L}=1\), (A.1) has respectively the
constants \(K_2,K_3\), and the coefficient height occurs only through
\(1+\log D_0=\log(eD_0)\), to the **first power**.

### A source-literal additive corollary

Let \(L=\sum_{j=1}^l d_j\log\eta_j\), let
\(B=\max_j|d_j|\ge1\), and take integer \(A_j\)'s as above.  If \(L\ne0\),
then, for \(l=2,3\),

\[
 |L|>\exp\{-4K_l A_1\cdots A_l\log(eB)\}.               \tag{A.2}
\]

Indeed, \(\log(e\max(B,3))\le(21/10)\log(eB)\).  If \(|L|<1\), then
\(|e^L-1|<e|L|\); the resulting additive \(1\) is absorbed by the
factor \(4\), since \(K_lA_1\cdots A_l\log(eB)>1\).  If \(|L|\ge1\),
(A.2) is immediate.  Thus the first-power coefficient dependence is
preserved when passing from the multiplicative form to the additive
form.

Two specializations will be used:

\[
\boxed{\;
 |r\log3-s\log2|>
 \exp\{-8K_2\log(e\max(r,s))\}
\quad(r,s\ge1).\;}                                      \tag{A.3}
\]

Here the literal integer choices are \(A_1=2\) for \(3\) and \(A_2=1\)
for \(2\).

For coprime positive odd \(a,b\), \(a\ne b\), and \(r,s\ge1\), put
\[
 H(a,b)=\max\{\log\max(a,b),0.16\}.
\]
Then

\[
\boxed{\;
 |r\log3-s\log2-\log(b/a)|
 >
 \exp\{-C_{\rm A}\log3\log2\,H(a,b)
                 \log(e\max(r,s))\}.\;}                 \tag{A.4}
\]

To keep (A.4) literal, use \((\eta_1,\eta_2,\eta_3)=(3,2,a/b)\),
integer parameters \(A_1=2,A_2=1,A_3=\lceil\log\max(a,b)\rceil\).
Since \(a\ne b\) are odd, \(\max(a,b)\ge3\), whence
\(A_1A_2A_3<4H(a,b)\).  Formula (A.2) therefore costs less than
\(16K_3H(a,b)\log(e\max(r,s))\), while
\[
C_{\rm A}\log3\log2>24K_3\cdot1\cdot{2\over3}=16K_3.
\]
This proves the displayed, slightly enlarged, completely explicit
constant without using the carrier's apparent “integer/real” typo.

## B. The Yu/de Weger 2-adic source statement

The primary carrier is de Weger, *Algorithms for Diophantine
Equations*, CWI Tract 65 (1989), Lemma 2.6, printed pp. 31--32.  Here is
the complete notation needed to consume it.

Let \(\alpha_1,\ldots,\alpha_n\) (\(n\ge2\)) be nonzero algebraic
numbers, \(L=\mathbb Q(\alpha_1,\ldots,\alpha_n)\), \(d=[L:\mathbb Q]\),
and \(b_1,\ldots,b_n\in\mathbb Z\).  Let \(\mathfrak p\mid p\) have
ramification index \(e_{\mathfrak p}\), residue degree
\(f_{\mathfrak p}\), and normalization
\(\operatorname{ord}_{\mathfrak p}(\beta)
=e_{\mathfrak p}\operatorname{ord}_p(\beta)\).  Choose a rational prime
\(q\nmid p(p^{f_{\mathfrak p}}-1)\).  Choose

\[
\begin{aligned}
V_j&\ge\max\{h(\alpha_j),f_{\mathfrak p}\log p/d\},\\
&V_1\le\cdots\le V_{n-1},\qquad
V_{n-1}^{+}=\max(1,V_{n-1}),\\
B_0&\ge\min_{1\le j\le n,\ b_j\ne0}|b_j|,\qquad
B_n\ge|b_n|,\\
B'&\ge\max_{1\le j\le n-1}|b_j|,\qquad
B\ge\max(|b_1|,\ldots,|b_n|,2),\\
W&\ge\max\{\log(1+3B/(4n)),\log B_0,
                 f_{\mathfrak p}\log p/d\}.
\end{aligned}                                           \tag{B.1}
\]

Assume

\[
\operatorname{ord}_{\mathfrak p}(\alpha_j)=0,\quad
[L(\alpha_1^{1/q},\ldots,\alpha_n^{1/q}):L]=q^n,\quad
\operatorname{ord}_p(b_n)\le\operatorname{ord}_p(b_j)
\]

for every \(j\), and
\(\alpha_1^{b_1}\cdots\alpha_n^{b_n}\ne1\).  Then

\[
\begin{aligned}
\operatorname{ord}_{\mathfrak p}
(\alpha_1^{b_1}\cdots\alpha_n^{b_n}-1)
<&\ C_1(p,n)a_1^n n^{n+5/2}q^{2n}(q-1)\log^2(nq)\\
&\cdot(p^{f_{\mathfrak p}}-1)
 \left(2+{1\over p-1}\right)^n
 \left({f_{\mathfrak p}\log p\over d}\right)^{-(n+2)}
 V_1\cdots V_n\\
&\cdot\left({W\over6n}+\log(4d)\right)
 \left(\log(4dV_{n-1}^{+})
            +{f_{\mathfrak p}\log p\over8n}\right),       \tag{B.2}
\end{aligned}
\]

where \(a_1=56e/15\) for \(n\le7\), and \(a_1=8e/3\) for \(n\ge8\).
The printed table is

\[
\begin{array}{c|rrrrrrr}
n&2&3&4&5&6&7&\ge8\\ \hline
C_1(2,n)&768523&476217&373024&318871&284931&261379&2770008\\
C_1(3,n)&167881&104028&81486&69657&62243&57098&116055\\
C'_1(p,n)&87055&53944&42255&36121&32276&24584&311077.
\end{array}
\]

For \(p\ge5\), the carrier states
\(C_1(p,n)=C'_1(p,n)(2+1/(p-1))^2\).  Its following remark says that
Yu (1989) removes condition (2.1), with “more or less the same
constants”; this draft does **not** transfer the printed constants to
that later independence-free result.

For \(p=2,L=\mathbb Q,d=e_{\mathfrak p}=f_{\mathfrak p}=1\), (B.2)
becomes the exact cap

\[
\boxed{\begin{aligned}
Y_n={}&C_1(2,n)(56e/15)^n n^{n+5/2}q^{2n}(q-1)\log^2(nq)\,
3^n(\log2)^{-(n+2)}V_1\cdots V_n\\
&\cdot\left({W\over6n}+\log4\right)
\left(\log(4V_{n-1}^{+})+{\log2\over8n}\right),\\
\operatorname{ord}_2(\alpha_1^{b_1}\cdots\alpha_n^{b_n}-1)
&<Y_n ,
\end{aligned}}                                          \tag{B.3}
\]

for rational odd 2-adic units satisfying the displayed Kummer and
coefficient-order hypotheses.  In particular
\(C_1(2,2)=768523\), \(C_1(2,3)=476217\), and the coefficient dependence
in (B.3) is first power in \(W\asymp\log(eB)\); every other factor is
shown.

## C. Bugeaud--Laurent's sharper two-log 2-adic source

Bugeaud--Laurent, J. Number Theory 61 (1996), Theorem 3, uses
\(v(p)=1\) and
\[
\Lambda=\alpha_1^{b_1}-\alpha_2^{b_2},
\]
where \(b_1,b_2\) are positive integers and \(\alpha_1,\alpha_2\) are
algebraic \(p\)-adic units.  Put \(K_v=\mathbb Q_p(\alpha_1,\alpha_2)\);
let \(e,f\) be its ramification and residue degrees,
\[
D={[\mathbb Q(\alpha_1,\alpha_2):\mathbb Q]\over f},
\]
and let \(g\) be the least positive integer for which both
\(\alpha_i^g\) are principal units (so \(g\mid p^f-1\)).  Choose
\[
\log A_i\ge\max\{h(\alpha_i),\log p/D\},\qquad
b'={b_1\over D\log A_2}+{b_2\over D\log A_1}.
\]
If \(\alpha_1,\alpha_2\) are multiplicatively independent, then

\[
\boxed{\;
v(\Lambda)\le {24pg\over(p-1)(\log p)^4}D^4
{}\cdot\left(\max\left\{\log b'+\log\log p+0.4,
{10\log p\over D},10\right\}\right)^2
{}\cdot\log A_1\log A_2 .\;}                             \tag{C.1}
\]

Corollary 1 replaces \(g\) by \(p^f-1\).

For positive odd \(m\) not a power of \(3\), take
\((p,\alpha_1,\alpha_2,b_1,b_2)=(2,3,1/m,d,1)\).
Then \(f=D=g=1\), and (C.1) gives the directly consumable display

\[
\boxed{\begin{aligned}
v_2(3^d m-1)
\le {48\over(\log2)^4}\log3\log H_m
{}\cdot\left(\max\left\{
\log\!\left({d\over\log H_m}+{1\over\log3}\right)
+\log\log2+0.4,\ 10\right\}\right)^2 ,
\end{aligned}}                                          \tag{C.2}
\]

where \(H_m=\max(m,2)\).  If \(m=3^r\), multiplicative independence
fails and the exact replacement is LTE:
\[
v_2(3^{d+r}-1)=
\begin{cases}
1,&d+r\ \text{odd},\\
2+v_2(d+r),&d+r\ \text{even}.
\end{cases}                                             \tag{C.3}
\]

Thus (B.3) supplies the general Yu first-\(\log B\) alternative when
its explicit Kummer rider is met; (C.2) supplies a rider-free,
sharper two-log cap with a squared \(\log B\) factor; and (C.3)
closes its dependent face exactly.

## The three consumer interfaces

### C1. Consecutive-pd and arbitrary endpoint bridge forms

Let \(u=b/a\) be in lowest terms with \(a,b\) positive odd, \(a\ne b\),
and put \(B=\max(b_1,b_2)\).  The import interface is exactly (A.4):

\[
|b_1\log3-b_2\log2-\log(b/a)|
>(eB)^{-C_M},\qquad
C_M=C_{\rm A}\log3\log2\max(\log M,0.16),                \tag{I.1}
\]

whenever \(a,b\le M\).  On the fiber-condition identity
\(\Lambda=-\epsilon\log2\), \(\log2<1\) gives
\[
\epsilon>(eB)^{-C_M}.                                   \tag{I.2}
\]
This is the exact import block and step 9 required by
`pd_pair_three_log_exclusion`, and it is unchanged for a bridge of any
hop distance because only the two endpoint mantissas enter.

### C2. Per-hop demanded valuations

For an odd mantissa \(m\), (C.2)--(C.3) is an unconditional effective
cap on \(g=v_2(3^d m-1)\).  More generally, after reducing an odd
rational \(u\), apply (C.1) to
\((\alpha_1,\alpha_2,b_1,b_2)=(3,u^{-1},O,1)\):

\[
v_2(3^O u-1)\le
{48\over(\log2)^4}\log3\log H(u)\,
{}\cdot\max\{\log(O/\log H(u)+1/\log3)+\log\log2+0.4,10\}^2,
                                                               \tag{I.3}
\]

on the multiplicatively independent face, where
\(\log H(u)\ge\max(h(u),\log2)\); the dependent face is an exact
two-term LTE computation.  If a first-power coefficient bound is
needed instead, (B.3), with \(n=2\) or \(3\), supplies

\[
v_2(\alpha_1^{b_1}\cdots\alpha_n^{b_n}-1)<Y_n
=O_{q,V_1,\ldots,V_n}(\log(eB)),                         \tag{I.4}
\]

**only** under its printed Kummer-degree and coefficient-order
hypotheses.  Equations (I.3)--(I.4), not a bare invocation of “Yu,”
are the exact interface for `dlog_linear_forms_trichotomy`.

### C3. Effective ceiling for a fixed hop type

Fix positive integers \((\mu,\mu',c)\), and consider positive solutions
of
\[
2^a\mu=3^b\mu'+c.                                       \tag{I.5}
\]
Reduce \(\mu/\mu'=s/t\).  If \(s\ne t\), set
\[
A_T=\left\lceil\max\{\log\max(s,t),|\log(s/t)|,0.16\}\right\rceil,
\qquad \kappa_T=8K_3A_T;
\]
if \(s=t\), set \(\kappa_T=8K_2\).  Formula (A.2) gives
\[
(e\max(a,b))^{-\kappa_T}
<a\log2-b\log3+\log(\mu/\mu')
=\log\left(1+{c\over3^b\mu'}\right)
<{c\over3^b\mu'}.                                      \tag{I.6}
\]

Let \(r_T\) be the least \(r\ge0\) with
\(\mu'+c\le2^r\mu\), and \(R_T=2+r_T\).  Equation (I.5) gives
\(\max(a,b)\le R_T(b+1)\).  Define \(b_T\) to be the least integer
\(b\ge\lceil\kappa_T\rceil+1\) for which
\[
b\log3\ge\log(c/\mu')+
\kappa_T\log(eR_T(b+1)).                                \tag{I.7}
\]
Certified logarithm intervals find \(b_T\) effectively.  It exists;
past the search start the left side minus the right side is strictly
increasing.  Every solution of (I.5) therefore satisfies
\[
\boxed{\quad b<b_T,\qquad a\le R_Tb_T.\quad}             \tag{I.8}
\]

The 2-adic leg gives an independent ceiling on \(a\).  Put
\(s_2=v_2(\mu),t_2=v_2(\mu'),h_2=v_2(c)\).  If \(t_2\ne h_2\), then
\[
a+s_2=\min(t_2,h_2).
\]
If \(t_2=h_2=j\), write \(\mu'=2^ju'\), \(c=2^jv\) with \(u',v\)
odd.  Then
\[
a+s_2-j=v_2(3^b-(-v/u')),                               \tag{I.9}
\]
which is bounded by (C.1) for the independent pair
\((3,-v/u')\), and by exact LTE in the dependent case.  Combining
\(b<b_T\) with (I.9) gives a finite, computable second ceiling for
\(a\).  This is the bounded-type hop-ceiling interface; Bennett
(2001) is the sharper Pillai-equation cross-check, not an input to
(I.8).

## Degenerate-case ledger

1. **Matveev multiplicative/additive form.**
   \(e^L-1=0\) is equivalent to \(L=0\) in these positive-real
   instantiations.  In (A.4), vanishing is
   \(3^r a=2^s b\), impossible because the left side is odd and the
   right side is even.  There is no exception under the displayed
   hypotheses \(r,s\ge1\); the `u=1` slice is instead served by L328.
2. **Two logarithms.**  \(3^r=2^s\) is impossible for \(r,s\ge1\) by
   unique factorization.
3. **Yu/de Weger.**  The theorem explicitly assumes
   \(\prod\alpha_j^{b_j}\ne1\).  On a Collatz bridge, L381's pair
   ledger gives
   \(2^\nu m_B=3^O m_A+c'\) with \(c'>0\) odd, hence
   \(\Phi>1\) and \(\epsilon>0\); this is the sign-site exclusion.
4. **Bugeaud--Laurent.**  Equality
   \(\alpha_1^{b_1}=\alpha_2^{b_2}\) is excluded by multiplicative
   independence.  The dependent rational face is not discarded:
   (C.3), or its signed LTE analogue, evaluates it exactly.
5. **Fixed type.**  In (I.5), \(c>0\) makes the form in (I.6)
   strictly positive.  If \(c=0\), the form vanishes exactly when the
   fixed ratio is a \(2,3\)-power ratio and an infinite affine family
   can occur; that case is outside the positive Mersenne-carry type
   used by L579(i).

The common Collatz sign-site is the `+1`: it creates the positive odd
Mersenne carry \(c'\), which makes the endpoint form nonzero.  No
off-fiber selection and no per-hop error accounting is used.

## Source pins and provenance

The three source files are frozen with these exact pins (the manifest is
committed at `evidence/assets/SHA256SUMS`; the frozen PDFs themselves ride
the mint packet until the parent places them on the library shelf).
`python3 evidence/main.py` always checks the committed manifest against
the pins and runs every display/degeneracy/bracket check;
`--frozen <dir>` additionally verifies the source bytes:

```
9af6c7636eed929d8e24008d2969da3718ed53cf7091daf15d09dd7dd585dcef  arxiv_1707.07229v1.pdf
581a3632f6b2467282bc912dc3d1a6ee651d3df011fe0e50518487e21e38499c  de_weger_1989_cwi_tract_65.pdf
6eb97121480918ce93b957d26e6f2817779478aecc7debe17c5551f9de1a7318  bugeaud_laurent_1996_padic_distance_powers.pdf
```

- Matveev leg: load-bearing quotation carrier held and hashed; its
  integer/real wording seam is neutralized by integer parameters.
- Yu leg: load-bearing primary carrier held and hashed, including both
  printed pages and the full constant table.
- Bugeaud--Laurent leg: load-bearing primary author copy held and
  hashed.
- Mignotte--Voutier (2022/23) is the three-log sharpening bench;
  Palojärvi--Seppälä is the modern Yu-line bench.  Neither is silently
  substituted for the statements above.

This is a single-source import on each leg.  Theorems (A.1), (B.2),
and (C.1) are not “verified” by the finite evidence: they are consumed
as published.  The evidence checks transcription pins, specialization
algebra, exact finite witnesses, and negative controls only.

## What remains before mint

An independent seat must compare every quantifier and displayed factor
against the three frozen PDFs, in particular the carrier's
“positive integers” seam, de Weger's Kummer-degree condition, and the
squared-log dependence in Bugeaud--Laurent.  The parent must allocate
the immutable claim id.  Until both happen, this page remains an
id-free tier-0 draft.
