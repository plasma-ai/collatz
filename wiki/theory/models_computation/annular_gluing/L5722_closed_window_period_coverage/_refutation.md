---
name: theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/_refutation
title: "A late failure invisible to all primitive period heights"
desc: "Compact 778-letter rational counterexample with 332 actual source letters, all complete windows and a first false residue digit at letter 333."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# A late failure invisible to all primitive period heights

**Verification record.** Author-recorded exact computational refutation.
No independent or formal verification is claimed. The mathematics below
specifies the finite object and the complete checks needed for the claim.

## The coverage policy

For one literal word set \(A_0=C_0=0\), \(A'=A+a\),
\(C'=3C+2^A\), \(w_t=19t-10A_t\), and
\(n_t=(3^tq+C_t)/2^{A_t}\). With
\(H(n)=\lfloor\log_2(n^{16})\rfloor\), let

\[
K_t=A_t+H(n_t),\quad j_t=\max\{s:A_s\le K_t\},\quad
T=j_1,\quad \mu_t=\max_{t\le s\le j_t}w_s,\quad
R(n_t)=n_t^{10}2^{\mu_t-w_t}.
\]

Every required \(j_t\) must have its first exit in the word. Define
\(E_T=\log_2((3^Tq+C_T)/(3^Tq))\) and
\(X(q)=\mu_1-\mu_0\) for this positive-gain witness.

Here is the exact primitive period family used in the coverage claim.
For each start \(s\) and period \(1\le p\le L-s\), form the local block
carry \(C_{s,p}\) and valuation sum \(B_{s,p}\). Reduce

\[
\frac{b}{d}=\frac{C_{s,p}}{2^{B_{s,p}}-3^p},\qquad d>0,
\]

to coprime numerator and denominator, and extend the block to its longest
matching prefix ending at \(e\). Pull its center back to the original
source, obtaining

\[
\alpha=d3^s,\qquad \beta=dC_s-b2^{A_s},\qquad F(m)=\alpha m+\beta.
\]

Divide both coefficients by their positive odd gcd. The resulting
primitive \(F\) has odd leading coefficient. An actual integer with this
word satisfies \(2^{A_e+1}\mid F(m)\). To justify the divisibility, the
periodic rational center has the repeated block's exact valuations and
lies in its unique odd residue class; transporting that congruence
through the actual prefix multiplies the modulus by \(2^{A_s}\).
Dividing an odd gcd does not weaken its power-of-two divisibility.

The certificate excludes an annulus when its maximum \(|F|\) over the
odd endpoints is strictly less than \(2^{A_e+1}\), with no odd integer
zero inside. Shorter matches for the same \((s,p)\) have the same form
and a weaker threshold, so the longest match suffices. All
\(L(L+1)/2\) starts and periods are tested, with no period cap. These
are the sound forms used in
[[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_index|L5013]].

## Compact exact witness

The input [late_period_witness.json](evidence/assets/late_period_witness.json)
holds \(m=10383226991\), \(B=3400\), and all 778 positive letters.
They have \(A_L=1032\). Compute their literal carry \(C_L\) and set

\[
\begin{aligned}
M&=2^{1033},\qquad
r=(2^{1032}-C_L)3^{-778}\pmod M,\quad 0<r<M,\\
D&=M2^{3400}+1=2^{4433}+1,\\
\delta&=(r-m)\bmod M,\qquad q=m+\delta/D.
\end{aligned}                                                       \tag{1}
\]

Here \(0<\delta<M\), so \(m<q<m+2^{-3400}\). Both numerator and
denominator are odd. Each literal rational step can be replayed with
integer numerators \(p_t\) over the same odd denominator \(D\): check
\(v_2(3p_t+D)=a_t\), then put \(p_{t+1}=(3p_t+D)/2^{a_t}\).
No approximate logarithm is used in any horizon or rank comparison.

The complete replay establishes:

| Quantity | Exact value or condition |
| --- | --- |
| Length and valuation sum | \(L=778,\ A_L=1032\) |
| Absolute horizons | \(K_0=532,\ K_1=542\) |
| Original endpoint and allowed endpoint | \(j_0=331,\ T(q)=340\) |
| Common actual prefix | 332 letters, \(A_{332}=533\) |
| Original record maximum | \(\mu_0(q)=\mu_0(m)=975\) |
| First record gain | \(65\) at \(q\), \(3\) at \(m\) |
| Unit defect | \((3^Tq+C_T)^{10}<2(3^Tq)^{10}\) |
| Complete ranks | \(R(n_t)>R(q)\) for every \(1\le t\le340\) |
| All retained states | \(n_s\ge33\) |
| Primitive forms | 303031, with zero annular exclusions |
| Point-height forms | \(|F(q)|\ge4\cdot2^{A_e+1}\) for every form |

The common prefix includes \(j_0+1\), the first exit from the **actual
integer's** original window. Its original maximum therefore is fixed;
the ranks obey \(R(q)=(q/m)^{10}R(m)\), rather than being equal.
The actual integer has \(T(m)=335\) and its first rank drop at 1.

## Real localization does not repair coverage

Use the same word as a formal affine word at each of \(m,m+2\), without
asserting literal valuation compatibility. Its source-cell calculation
finds one complete failing interval \([10383226991,10383226993]\), with
\(T=340\). Every point-height test at each endpoint again has magnitude
at least four times its divisibility threshold. Both adjacent integers,
under their own actual words, instead drop rank at time 1.

Thus all hypotheses of the coverage claim hold and no form excludes the
original annulus. The full-word least residue has 1033 bits, so the exact
integer cylinder is empty there. This cannot be inferred from the period
height family in the claim.

The precise first incompatibility is useful. Before letter 333, the
least residue is \(m\) modulo \(2^{534}\). The actual next valuation is
4, whereas the witness chooses 1. The one-block formula of
[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|L5720]]
then has digit \(z=1\) and gives

\[
r_{333}=m+2^{534}.
\]

That residue already lies outside annulus 33. Every earlier prefix is
occupied by \(m\). The missing information is source compatibility at
later supporting addresses, even after the original window has closed.

## Scope and controls

The witness was obtained by varying short runs of ones separated by
valuation 2 after a long actual prefix. Only its explicit word and exact
source formula enter the retained evidence. A search or probability
model supplies no premise.

The same exact period test is applied in native arithmetic to the
\(3n-1\) cycles through 5 and 17 and the \(5n+1\) cycles through 13 and
17. Their minimum-rank states 5, 17, 13, 27 remain occupied failures and
are never excluded. The valid period criterion excludes no actual
integer cycle. What fails is its proposed coverage of relaxed rational
windows. Integer P16 and the exact mixed-base induction remain open.
