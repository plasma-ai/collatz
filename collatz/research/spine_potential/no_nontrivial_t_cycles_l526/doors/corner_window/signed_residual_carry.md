---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/signed_residual_carry
title: The signed residual-carry lemma (the mod-Delta collider's first brick)
desc: |
  The signed prefix residual of the mod-Delta instrument: the exact
  lift, its two-branch dynamics, the exact tail carry language with
  its disjoint two-branch grammar and binomial cardinality, the
  odd-letter block event map, and the corner one-bit anchor
  1 < H_0 = (x+1)/T < 2. Candidate proof awaiting adversarial
  audit; the injectivity sub-proof is the elementary 2-adic
  argument. Tier 0.
tags: []
sources: []
created: 2026-07-31T00:38:52Z
updated: 2026-07-31T00:38:52Z
---

# The signed residual-carry lemma (the mod-Delta collider's first brick)

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** No verification tier is asserted. The
rung is *candidate proof awaiting adversarial audit*: proved by an
argument independently re-derived step by step at 2.11 CONVERGE and
re-audited by the 2.11 REVIEW engine, not yet through a fresh-context
adversarial cycle.

## Statement

Fix \(c\in\{-1,+1\}\) and let \(T_c(x)=x/2\) for even \(x\),
\((3x+c)/2\) for odd \(x\). For \(x_i=T_c^i(x)\), \(\epsilon_i=x_i\bmod2\),
\(f_i=\sum_{j<i}\epsilon_j\), a cell \((K,A)\) with \(K\) odd symbols among the
first \(A\), \(\delta=(2^A-3^K)/3^K\) and
\(B_i=\sum_{j<i,\ \epsilon_j=0}2^j/3^{f_j}\), define the **signed residual**

\[
H_i=\frac{3^{f_i}}{2^{i}}\bigl(c\,\delta\,(x+c)-B_i\bigr).
\]

1. **Exact lift.** \(H_i=c\bigl(2^{A-i}(x+c)/3^{K-f_i}-(x_i+c)\bigr)\), and
   \(H_A=c(x-x_A)\); hence \(x_A=x\iff H_A=0\).
2. **Two-branch dynamics.** \(H_{i+1}=3H_i/2\) on an odd symbol,
   \((H_i-1)/2\) on an even symbol.
3. **Exact tail language.** With
   \(\mathcal R_{o,e}=\{\sum_{j<o+e,\ \eta_j=0}2^j/3^{\#\{\ell<j:\eta_\ell=1\}}\}\)
   over words with \(o\) odd symbols,
   \(\mathcal R_{o,e}=\frac23\mathcal R_{o-1,e}\cup(1+2\mathcal R_{o,e-1})\),
   \(\mathcal R_{0,0}=\{0\}\), the union being **disjoint**; the word-to-budget
   map is injective, so \(|\mathcal R_{o,e}|=\binom{o+e}{o}\); closure forces
   \(H_i\in\mathcal R_{K-f_i,\,A-i-(K-f_i)}\), whence \(H_i\ge0\) and
   \(H_i\ge1\) before an even symbol.
4. **Block event map.** Across an odd-Syracuse letter \(a\),
   \(h'=(3h+2-2^a)/2^a\), with inverse \((2^a(u+1)-2)/3\) and unit-run
   aggregation \(G_1^{-g}(u)=(2/3)^gu\); the terminal letter obeys
   \(3h_{K-1}+2=2^{a_K}\).
5. **Corner anchor.** At the corner cell \(c=+1\), \(\Delta=2^A-3^K>0\),
   \(T=3^K/\Delta\): every window integer has \(1<H_0=(x+1)/T<2\).

## Proof (as verified)

(1) On an odd step \(x_{i+1}+c=3(x_i+c)/2\), so \(Y_i=2^i(x_i+c)/3^{f_i}\) is
invariant; on an even step \(Y_{i+1}-Y_i=c\,2^i/3^{f_i}\). Summing gives
\(Y_i=x+c+cB_i\); substituting \(B_i=cY_i-c(x+c)\) into the definition and
using \(1+\delta=2^A/3^K\) gives the lift, and \(i=A\) gives \(H_A=c(x-x_A)\).
(2) is one substitution per branch. (3) Solving the tail composition for
\(H_A=0\) shows \(H_i\) equals the tail word's own budget, which gives
membership, nonnegativity and the \(\ge1\) condition; the grammar follows by
splitting on the first symbol. (4) \(E^{m}(u)=(u-(2^m-1))/2^m\) composed with
one odd step. (5) \(H_0=\delta(x+1)=(x+1)/T\); \(x>T\) gives the lower bound,
and \(X^*+1<2t_0\le 2T\) the upper.

**Disjointness and injectivity (the repaired sub-proof).** Every element of
\(\mathcal R_{o,e}\) has odd denominator, so its 2-adic valuation equals the
position \(j_0\) of the word's *first even symbol* (that term contributes
\(v_2=j_0\); all later terms exceed it). Hence the even branch (\(v_2=0\)) and
the odd branch (\(v_2\ge1\)) are disjoint, and injectivity with the binomial
cardinality follows by induction on \(o+e\). *This replaces a proof route that
went through the closure-free identity and L118(A)'s parity-word bijection and
left an inversion unstated; the elementary argument needs neither.*

## Two facts the corner instrument needs and this page supplies

- **The floor is internal to the language.**
  \(\min\mathcal R_{K,A-K}=(2^A-2^K)/3^K\), which exceeds 1 exactly when
  \(\Delta>2^K\) — true at the corner cell by a wide margin
  (\(\log_2\Delta\approx A-73.25\gg K\)). So \(H_0>1\) is a theorem of the
  language and needs no window carrier.
- **The admissible lattice loses nothing.** A cycle minimum is
  \(\equiv3\pmod4\) (if \(x\equiv1\pmod4\) then \(T^2(x)=(3x+1)/4<x\) for
  \(x>1\)), and the integer consequence of \(H_0>1\) is \(x\ge t_0\) rather
  than \(x>T\); the one integer this drops, \(x=t_0\), satisfies
  \(t_0\equiv1\pmod4\) and so is not a cycle minimum.

## Sign-site

The \(+1\) is consumed in the homogeneous coordinate \(x+1\):
\(2^i(x_i+1)/3^{f_i}=x+1+B_i\), positive \(\Delta\) gives
\(B_A=\delta(x+1)>0\), and the strict sub-octave window gives
\(1<H_0<2\). On the \(3n-1\) twin the coordinate is \(x-1\) with signed
initial state \(-\delta(x-1)\); all 11 named twin fixtures (\(\{1\}\),
\(\{5,7,10\}\), the seven odd rotations of the 17-cycle) close at
residual zero, and the sign-blind \(+1\) transport is negative on all
of them. Scope honesty per the 2.11 audit: this makes the *demand*
inhabited on the twin — the anchor and language membership are NOT
sign-consuming by themselves; any future kill content built on this
page must exhibit a covering ingredient that FAILS on the twin
fixtures for a stated sign-consuming reason.

## Runnable check

```sh
python3 evidence/signed_residual_carry/independent_recheck.py <output-dir>
```

(interpreter: any Python 3 with stdlib; the campaign venv is
`tmp/venv-m92`). Expected printed terminal line:
`INDEPENDENT RECHECK PASS: 0 failures` (21 checks). It rebuilds every
language cell to total length 12 from the *defining rule* and tests the
recursion against that rebuild; checks the lift, dynamics and terminal
identity on 51,870 real orbit prefix states on both signs; checks closure
membership on 47 closed orbits; recomputes all 15 twin cycle
representatives from the integers; and confirms the corner integer
comparison and the ledger \(t_0\) at Decimal precisions 300 and 500.
