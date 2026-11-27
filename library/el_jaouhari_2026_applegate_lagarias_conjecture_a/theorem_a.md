---
name: el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a
title: 'Theorem A: Applegate and Lagarias''s Conjecture A for every target not divisible by 3'
desc: |
  For every integer a with 3 not dividing a there is c_a > 0 such that, for
  every real x >= |a|, at least c_a x integers n with |n| <= x have a
  shortcut-map orbit that reaches a. Positive targets from Mazur's theorem,
  negative ones from Theorem C; constants ineffective.
tags: []
sources:
- Naoufal El Jaouhari, A proof of the Applegate–Lagarias Conjecture A and the
  3x+1 growth exponent conjecture, version 1, Theorem A, display (1),
  Conjecture 1.1, Lemma 4.1, Propositions 4.2, 5.2, 6.1 and 6.3, Lemmas 5.1
  and 6.2, display (4) and Section 9.1.
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T08:37:39Z
---

# Theorem A: Applegate and Lagarias's Conjecture A for every target not divisible by 3

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/_index|Source digest]]

***

## Statement

Let T : ℤ → ℤ be the shortcut map, T(n) = (3n + 1)/2 for odd n and n/2 for
even n, and for an integer a and real x let

    π_a(x) = #{n ∈ ℤ : |n| ≤ x and T^(k)(n) = a for some k ≥ 0}

(display (1), page 1), so the target counts itself and starts of both signs
are counted.

**Theorem A** (page 2). For every a ∈ ℤ with 3 ∤ a there is c_a > 0 such
that π_a(x) ≥ c_a x for every real x ≥ |a|.

This is word for word the conjecture as Applegate and Lagarias pose it on
page 411 of
[[applegate_lagarias_1995_density_bounds_1/_index|their part I]], with
T and π_a as their displays (1.1) and (1.2) define them: "For each
a ≢ 0 (mod 3), there is a positive constant c_a such that π_a(x) ≥ c_a x
for all x ≥ |a|." The threshold x ≥ |a| matters: the paper notes (page 11)
that a paraphrase with x ≥ 1 fails, since π_7(1) = 0.

## From Mazur's theorem to Conjecture A

Write C_+ for the ordinary map on ℤ (3n + 1 for odd n, n/2 for even n) and
C_− for the ordinary 3x − 1 map on the positive integers (3m − 1 for odd m,
m/2 for even m). The paper's Theorem 2.2 is
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
Theorem 1.1]]: for every a ≥ 1 with 3 ∤ a, the n ≥ 1 whose C_+-orbit
reaches a have positive lower density. The assembly (Sections 4–6, pages
9–11):

1. **Shortcut versus ordinary predecessors** (Lemma 4.1). A T-orbit is a
   C_+-orbit without the outputs 3n + 1 of odd steps, all ≡ 4 (mod 6); so
   reaching a under C_+ implies reaching it under T when a ≢ 4 (mod 6), and
   T(2a) = a moves any target ≡ 4 (mod 6) to 2a ≡ 2 (mod 6), still not
   divisible by 3. Proposition 4.2 thus gives, for a ≥ 1, c > 0 and X_0 with
   #{0 < n < X : n reaches a under T} ≥ cX for every integer X ≥ X_0.
2. **Negative targets** (Lemma 5.1, Proposition 5.2). C_+(−m) = −C_−(m) for
   m ≥ 1, and C_+ keeps the negative integers negative, so m ↦ −m carries the
   C_−-predecessors of a into the negative C_+-predecessors of −a; with
   [[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c|Theorem C]]
   and the same mod-6 bridge on the 3x + 1 side, −a has a linear count of
   negative T-predecessors.
3. **Eventual signed density** (Proposition 6.1): the two cases give c > 0
   and X_0 with Π_a(X) ≥ cX for every integer X ≥ X_0, where Π_a(X) counts
   the nonzero n with |n| ≤ X reaching a under T.
4. **The printed threshold** (Lemma 6.2, Proposition 6.3, display (4)). For
   X ≥ |a| the target counts itself, so Π_a(X) ≥ 1, and
   c_0 = min{c, 1/(X_0 + 1)} works for every integer X ≥ |a|; since 0 reaches
   only 0, π_a(x) = Π_a(⌊x⌋), and x ≤ 2⌊x⌋ gives c_a = c_0/2 for every real
   x ≥ |a|.

Steps 1, 3 and 4 are elementary, and step 1 for positive targets is the
observation Mazur's display (1.3) already makes; the one new theorem is
Theorem C.

## Scope

For a ≥ 1 the count π_a(x) includes only positive starts, since T maps the
negative integers into themselves and fixes 0, so on the positive integers
the theorem adds nothing to Mazur's theorem but the shortcut-map count and
the threshold. The constants are ineffective and depend on a (Section 9.1,
page 12): for positive targets the eventual constant is Mazur's
3/(256 R 3^m) with m = 132RC + 1, C the mixing coefficient of the preceding
Mazur paper and R an existential seed, and step 4 replaces it by
1/(X_0 + 1) with X_0 of tower type in R. No constant uniform in a can hold,
since π_100(100) = 1. The theorem settles no single orbit.

## Proof and read status

**Read status: claims checked; proof not verified here.** Display (1),
Conjecture 1.1 and Theorem A were read clause by clause on the page images
of pages 1–2, and Conjecture A with displays (1.1)–(1.2) on the page image
of page 411 of Applegate and Lagarias's part I; Sections 4–6 and 9 were read
in the text layer and not verified. The formal statement
`ALConjectureAZ.conjectureA_AL` and its restatement from core definitions
are recorded on
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/formalization|the
formalization page]].

## Corpus use

No corpus page consumes the theorem.
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_28_el_jaouhari|The
claim page on the Collatz conjecture]] records it as an unrefereed partial
claim resting on
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|Mazur's
predecessor-density claim page]].
