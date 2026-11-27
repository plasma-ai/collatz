---
name: problems/collatz/collatz_conjecture/claims/2026_09_28_el_jaouhari
title: El Jaouhari, Applegate–Lagarias Conjecture A for every target not divisible by 3
desc: |
  El Jaouhari's Theorem A (Zenodo, version 1) that pi_a(x) >= c_a x for every
  real x >= |a| and every integer a not divisible by 3, the Applegate–Lagarias
  Conjecture A: Mazur's predecessor density for positive targets, a new 3x - 1
  analogue for negative ones. Unrefereed, unbuilt here; partial.
authors:
- Naoufal El Jaouhari
status: claimed
claim: proved
scope: partial
published: 2026-09-28
submitted: null
links:
- url: https://doi.org/10.5281/zenodo.23025918
  kind: preprint
  date: 2026-09-28
- url: https://github.com/neljaouh/ConjectureA
  kind: formalization
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T08:37:20Z
---

***

**Claim.** For the shortcut map T on the integers, T(n) = (3n + 1)/2 for odd
n and n/2 for even n, and an integer a, let π_a(x) count the integers n with
|n| ≤ x whose T-orbit reaches a at some iterate k ≥ 0 (display (1), p. 1 of
version 1, which is Applegate and Lagarias's (1.2)). El Jaouhari states
(Theorem A, p. 2) that for every integer a with 3 ∤ a there is c_a > 0 with
π_a(x) ≥ c_a x for every real x ≥ |a|. This is Conjecture A of Applegate and
Lagarias as printed on p. 411 of their part I, over targets and starts of
either sign: "For each a ≢ 0 (mod 3), there is a positive constant c_a such
that π_a(x) ≥ c_a x for all x ≥ |a|." Theorem B (p. 2) follows:
log π_a(x)/log x → 1 for each such a, so the upper and lower growth
exponents of Kontorovich and Lagarias are both 1, their Conjecture 2.1.
The constants depend on a and are not effective (Section 9.1, p. 12).
Behind the negative targets is Theorem C (p. 2): for every integer a ≥ 1
with 3 ∤ a, the positive m whose orbit under the 3x − 1 map, m/2 for even m
and 3m − 1 for odd m, reaches a have positive lower natural density.
[[../library/el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|The
Theorem A page records the statement, the count and the four steps from
Mazur's theorem to it]],
[[../library/el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c|the
Theorem C page the 3x − 1 theorem, the new part]], and
[[../library/el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_b|the
Theorem B page the growth exponent]].

**Covers.** T keeps the negative integers negative and fixes 0, so for a
positive target π_a(x) counts positive starts only, and Theorem A for a ≥ 1
is a linear count of the positive T-predecessors of a at every x ≥ a. That
half is
[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|Mazur's
predecessor-density claim page]] in this count: the paper applies Mazur's
theorem at a, or at 2a when a ≡ 4 (mod 6), the one class where ordinary and
shortcut predecessors can differ (a transfer that Mazur's display (1.3)
already gives), and covers the finite range below Mazur's cutoff by the
target's membership in its own predecessor set (Sections 4 and 6,
pp. 9–11). On the positive integers of
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture
problem]] the page adds nothing to Mazur's: no time bound, no effective
constant, no further target. It does replace the sublinear signed count of
[[problems/collatz/collatz_conjecture/claims/1995_01_01_applegate_lagarias|the
Applegate–Lagarias claim page]] by the linear count Applegate and Lagarias
conjectured.
The new mathematics, Theorem C and its transfer to negative targets through
the conjugacy C_+(−m) = −C_−(m) between the ordinary 3x + 1 map C_+ on the
negative integers and the ordinary 3x − 1 map C_− on the positive ones
(Lemma 5.1, p. 10), concerns the 3x − 1 dynamics, which the problem's
statement does not ask about. It settles no single orbit, and the problem
stays open.

**Depends on.**
[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|Mazur's
predecessor-density claim page, whose Theorem 1.1, in the formal form that
the development vendors unchanged, is the paper's Theorem 2.2 and its only
imported result]].

Theorem C reuses the sign-independent lemmas of the formal packages of that
paper and of the paper behind
[[problems/collatz/collatz_conjecture/claims/2026_09_05_mazur|the
positive-density claim page]] (versions 1.1 and 2.1), not either page's
theorem, and the author reports a dependency walk showing that its formal
proof does not use Theorem 2.2. The rest is the paper's own.

**Dating.** The page is dated by the Zenodo record 10.5281/zenodo.23025918,
the only version under the concept DOI 10.5281/zenodo.23025917; the record,
read 2026-11-25, was created at 2026-09-28T23:52:58Z and gives the
publication date 2026-09-29, and the paper's last page prints "Version 1,
28 September 2026". The GitHub API, read the same day, gives the
repository's creation as 2026-09-25, and its first commit, of that day,
already holds the formal proofs; when the repository became public is not
recorded, so the page is dated by the record. The Lean files read are those
of the repository's head of 2026-09-29, unchanged from the commit of
2026-09-28 that the paper names.

**Acceptance.** None recorded, so the claim stands as claimed. The paper is
an unrefereed preprint; it states that generative AI (Anthropic's Claude)
was used extensively to develop the Lean formalization of Theorem C and of
the reductions and to draft the manuscript, that the upstream packages were
also developed with substantial AI assistance, and that neither its account
of Theorem C nor the human-readable proof of Theorem 2.2 has been refereed
(p. 13). The repository linked above reports a build in which every
headline theorem, Mazur's imported one included, depends only on
`propext`, `Classical.choice` and `Quot.sound`, an audit file that restates
Conjecture A and the growth-exponent conjecture from core definitions and
discharges them, and a `leanchecker --fresh` replay. Its `lean-toolchain`
pins `leanprover/lean4:v4.30.0-rc2`, which lies in the range that the
advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states as affected:
all Lean 4 versions up to and including v4.31.0, with nightlies through
2026-07-27, fixed in nightly-2026-07-29. Every reported check ran on that
version, and a check on an affected version does not rule the defect out.
The corpus has not built, replayed or audited the development, and no
corpus Lean module adapts it, so the `formalization` link records the
development without formalized evidence.

**Read depth.** The card records claims checked, against version 1's page
images, for display (1), Conjecture 1.1 and Theorems A, B and C (pp. 1–2),
with Sections 2–9 (pp. 4–13) read in the text layer; for Conjecture A with
displays (1.1)–(1.2) on the page image of p. 411 of Applegate and Lagarias's
part I, and for the growth-exponent conjecture on the page image of p. 17 of
the Kontorovich–Lagarias survey; and for the formal statements against the
repository's audit file. No proof is verified here and no Lean was
executed. This page claims Theorems A and B as printed in version 1 and
nothing about their proofs or the formal development.
