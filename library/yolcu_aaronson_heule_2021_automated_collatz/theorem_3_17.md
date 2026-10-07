---
name: yolcu_aaronson_heule_2021_automated_collatz/theorem_3_17
title: "Theorem 3.17: termination of the mixed-base system T is Collatz"
desc: |
  The 11-rule string rewriting system T over f, t, 0, 1, 2 and two end
  markers, whose two dynamic rules apply the shortcut Collatz map to a
  mixed binary–ternary string, is terminating if and only if the Collatz
  conjecture holds; arXiv v3 Theorem 3.17 (page 20), CADE Theorem 3.
tags: []
sources: []
created: 2026-09-09T17:59:59Z
updated: 2026-10-07T06:07:46Z
---

# Theorem 3.17: termination of the mixed-base system T is Collatz

[[yolcu_aaronson_heule_2021_automated_collatz/_index|Source digest]]

***

## Statement

Setting (arXiv pages 17–19; CADE copy pages 6–7). The symbols f, t stand
for the binary digits 0₂, 1₂ and 0, 1, 2 for the ternary digits 0₃, 1₃,
2₃; ◁ marks the beginning of a string and stands for the most significant
digit 1, ▷ marks its end.
In the functional view (arXiv display (8); CADE display (1))

    f(x) = 2x,  t(x) = 2x + 1,  0(x) = 3x,  1(x) = 3x + 1,  2(x) = 3x + 2,
    ◁(x) = 1,   ▷(x) = x,

and a string ◁ s ▷ has the value Val obtained by applying these functions
in order from the leftmost symbol, so that
19 = Val(◁0f1▷) = ▷(1(f(0(◁(x))))) = Val(◁00t▷) (Example 3.13).
The simulated map is T(n) = n/2 for even n and (3n + 1)/2 for odd n. The
SRS T has 11 rules, split into dynamic and auxiliary rules:

    D_T = { f▷ → ▷,  t▷ → 2▷ },
    A   = { f0 → 0f,  f1 → 0t,  f2 → 1f,  t0 → 1t,  t1 → 2f,  t2 → 2t },
    B   = { ◁0 → ◁t,  ◁1 → ◁ff,  ◁2 → ◁ft },     X = A ∪ B.

The rules of X push binary symbols to the right without changing the
value; the two rules of D_T apply T; no rule applies to ◁▷, the
representation of 1 (arXiv page 19). A function is convergent when every
trajectory contains the designated element, here 1 (Definition 1.2).

**Theorem 3.17** (arXiv page 20). T is terminating if and only if T is
convergent (i.e., the Collatz conjecture holds).

**CADE Theorem 3** (CADE copy page 8), read separately: T is terminating
if and only if T is convergent. The rule set printed on CADE copy page 7
is the same 11 rules with the same end markers ◁ and ▷.

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
the rule set were read on the page images of arXiv pages 19–20 and CADE
copy pages 7–8. The arXiv proof (pages 20–22) restricts to the canonical
form ◁(f|t|0|1|2)*▷ by Lemma 3.16 (type introduction, with an elementary
alternative in Appendix A) and proves three claims: rules of X preserve
Val and rules of D_T apply T (Claim 1); no rule applies when Val = 1
(Claim 2); and from every string of value ν > 1 some finite rewrite
sequence reaches a string of value T(ν) (Claim 3). Claims 1 and 2 with
Lemma 3.15 give the backward implication (convergent implies
terminating) and Claim 3 the forward one (terminating implies
convergent) (page 22); the CADE copy gives a proof sketch. Neither was
checked here. Termination quantifies over every initial string and every
rule application, not only over canonical strings under a fixed strategy
(arXiv page 17).

In the corpus,
[[../wiki/research/models_computation/trajectory_forcing_kill_l41/leads/yah_encoding_boundary/_index|L41's yah_encoding_boundary lead]]
records this equivalence as the reformulation the program searches
certificates for, and contrasts the mixed-base encoding with the tag
encoding of L41's kills;
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/termination_certificate_reading/_index|L527's termination_certificate_reading lead]]
reads it as a statement stronger than L527 (both horns of the conjecture
at once), so that a termination certificate for T is a ranking function
over every string; and
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/_index|L568's yah_termination_certificates route]]
takes the genre, exact-string rewriting with SAT-searched interpretations,
as its docking mechanism. Caution: the theorem is about the shortcut map
T and the designated value 1; a consumer working with the 3n + 1 map C or
with another terminal must supply the translation itself.
