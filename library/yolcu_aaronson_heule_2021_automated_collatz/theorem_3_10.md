---
name: yolcu_aaronson_heule_2021_automated_collatz/theorem_3_10
title: "Theorem 3.10: no natural matrix interpretations for the unary system"
desc: |
  For Zantema's unary system Z with the dependency-pair rules
  I = {◇#s → ◇#h, ◇#t → ◇#h}, no collection of natural matrix
  interpretations of any dimension, weakly monotone, decreases strictly on
  a rule of I and weakly on every rule of Z; arXiv v3 page 16, long
  version only, with Theorem 3.8 (page 15) as the direct form.
tags: []
sources: []
created: 2026-09-09T17:59:59Z
updated: 2026-10-07T22:28:35Z
---

# Theorem 3.10: no natural matrix interpretations for the unary system

[[yolcu_aaronson_heule_2021_automated_collatz/_index|Source digest]]

***

## Statement

Setting. Zantema's system Z (arXiv Example 3.1, page 13; CADE Example 2,
CADE copy page 5) is the SRS with 5 symbols and 7 rules

    h11 → 1h,   11h◇ → 11s◇,   h1◇ → t11◇,
    1s → s1,    1t → t111,     ◇s → ◇h,     ◇t → ◇h,

read as a Turing machine on a unary tape with blank ◇ and head states h
(half), s (shift), t (triple); Theorem 3.2 ([Zan05, Theorem 16]; CADE
Theorem 2) states that Z is terminating if and only if the Collatz
conjecture holds. A natural matrix interpretation assigns to each symbol
σ an affine map ⟦σ⟧(x) = M_σ x + v_σ on N^d (arXiv §2.3.1); the paper
writes ≳ for its weak order and > for the strict one. For the
dependency-pair transformation (Arts–Giesl), s# is the tuple symbol of a
defined symbol s, DP(Z) the SRS of dependency pairs of Z, and SN(R) holds
if and only if SN(DP(R)_top / R) (arXiv page 16). Let
I = {◇#s → ◇#h, ◇#t → ◇#h} ⊆ DP(Z). Lemma 3.9 (page 16, established with
an automated prover): SN(DP(Z)_top / Z) if and only if SN(I_top / Z).

**Theorem 3.10** (arXiv page 16). Let Σ = {1, ◇, ◇#, h, s, t}. There
exists no collection [·]_Σ of natural matrix interpretations of any
dimension d satisfying the requirements for a weakly monotone Σ-algebra
such that

- for at least one rule ℓ → r ∈ I we have ⟦ℓ⟧(x) > ⟦r⟧(x) for all
  x ∈ N^d, and
- for every rule ℓ′ → r′ ∈ Z we have ⟦ℓ′⟧(x) ≳ ⟦r′⟧(x) for all x ∈ N^d.

Footnote 8 (page 16): the theorem holds for Z^rev with
J = {◇#h11 → ◇#s11, ◇#1h → ◇#11t} in place of I. The direct form is
Theorem 3.8 (page 15): for Σ = {1, ◇, h, s, t}, no collection of natural
matrix interpretations of any dimension satisfying the requirements for
an extended monotone Σ-algebra decreases strictly on at least one rule
of Z and weakly on the remaining rules. Neither statement appears in the
CADE version, whose numbered results are Theorems 1–7.

## Proof and use

**Read status: claims checked; proof not verified.** Theorem 3.10, Lemma
3.9 and footnote 8 were read on the page image of arXiv page 16, Corollary
3.6 on the page image of page 14, and Theorem 3.8 in the text layer of
page 15. The proof (page 16) represents an integer k by the string
◇#h1^k◇, extracts an N-rational sequence g(k) = uᵀD_1^k w from the linear
interpretations of Theorem 3.7, uses the derivation
◇#h1^{8n+1}◇ →* ◇#h1^{9n+2}◇ (both rules of I applied at the left end) to
force g(8n + 1) > g(9n + 2) for all n, and contradicts Corollary 3.6 (a
consequence of Berstel's theorem on N-rational sequences); it was
located, not checked.

Scope, as printed. The exclusion concerns natural matrix interpretations
(not arctic ones) and the unary systems Z and Z^rev; page 17 states that
the arguments proving Theorems 3.8 and 3.10 "also appear not to apply to
the alternative system", the mixed-base system T, because no single
matrix carries the sequence of representations, and the
conference version's future-work section (CADE copy page 15) lists the
nonexistence of matrix or arctic interpretations for T as open. In the
corpus,
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/_index|L568's yah_termination_certificates route]]
names this as "their unary-negative theorem", the creature test in print,
and
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/termination_certificate_reading/_index|L527's termination_certificate_reading lead]]
reads it as the published exclusion of natural matrix interpretations
for Z and its reversal, with nonexistence for T left open, as printed.
An unrefereed 2026 preprint by Hiroyuki Nashida (Zenodo, version DOI
10.5281/zenodo.23147026, revision r3) claims part of that open question for T. Its
Theorem 9.2(iii), the direct counterpart of Theorem 3.10, says that on
the essential component of T's dependency pairs no natural matrix
interpretation of the Endrullis–Waldmann–Zantema form strictly orients
a pair, in any dimension; its Theorems 9.2(i) and 3.1 say that such
interpretations with every top-left entry at least 1, and arctic
interpretations over the naturals with finite top-left entries, that
weakly orient all eleven rules strictly orient none. The route page
above records how far this reaches the route's own rewriting system.
