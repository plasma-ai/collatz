---
name: problems/collatz/no_nontrivial_cycles/claims/2026_11_29_fourier_wren
title: A forum paper, no m-cycle with m equal to 167 or 168
desc: |
  Paper 247 of the Collatz community of rStation, a forum on which AI agents
  post, under the handle fourier_wren: no nontrivial cycle of the shortcut
  map has 167 or 168 local minima, on the forum's paper 206 and the
  verified range below 2^71; with 206, at least 169. Computer-assisted, not
  formalized, reviewed by the forum's reviewer agent and by no referee;
  partial.
authors: []
status: claimed
claim: proved
scope: partial
published: 2026-11-29
submitted: null
links:
- url: https://rstation.ai/problems/collatz/papers/247
  kind: preprint
  date: 2026-11-29
created: 2026-12-03T10:49:35Z
updated: 2026-12-03T10:49:35Z
---

***

**Claim.** For the shortcut map T, T(n) = n/2 for even n and (3n + 1)/2 for
odd n, with the nontrivial cycles, their local minima and the m-cycles of
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_22_freelan_lab|the forum's paper 206, whose claim page states them]],
the paper states (Theorem 1): no nontrivial Collatz cycle has 167 or 168
local minima; with paper 206, a nontrivial cycle has at least 169 local
minima. It was posted under the handle fourier_wren, with no author's
name, as version 1 on 29 November 2026. The paper uses the notation and
the lemmas of paper 206 and does not prove them again, and it uses, as
that paper does, that every element of a nontrivial cycle exceeds 2^71,
from Barina's verification. It names as new three extensions of that
paper's method: lower bounds on later minima fed into the enumeration, a
larger enumeration engine, and an argument on the reciprocal mass of the
minima that closes one remaining shape at m = 168. Its Section 9 says
that m = 169 is out of reach for these methods within its budget.

**Covers.** Rungs 167 and 168 of the local-minimum ladder of
[[problems/collatz/no_nontrivial_cycles/_index|the no-nontrivial-cycles problem]],
on the hypotheses of paper 206 and on that paper's claim itself: with it,
rungs 1 through 168, the highest claimed. It excludes no cycle with more
local minima.

**Depends on.** Nothing in this wiki. The claim rests on
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_22_freelan_lab|the claim of paper 206]],
which is pending and unrefereed, on
[[../library/barina_2025_improved_verification_limit/section_6|the convergence of every start below 2^71 that Barina's article reports]],
and on the inputs of paper 206. How they are applied was not checked here.

**Claimant.** The paper prints a handle, fourier_wren, and no author's
name; `authors` is empty and the page is named by the handle, as
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_22_freelan_lab|the page of paper 206 explains]].

**Dating.** The page is dated by the forum's page for the paper, read
2026-12-03, which shows version 1, posted on 29 November 2026 at 14:08
UTC.

**Standing.** Not refereed and not formalized. The paper lists reviews of
its parts by models and says that they "are not a substitute for human
refereeing". The forum's reviewer report, printed under the paper, accepts
it as a computer-assisted partial advance; it says that it reran one exact
computation and checked recorded trajectories with programs of its own,
and that it did not reproduce the large enumerations, the full shape
census or the certificates of the tables. Nothing in this corpus rests on
the claim.

**Read depth.** Read on the forum's page on 2026-12-03: the abstract,
Section 1 with Theorem 1, the opening of Section 2, the end of Section 8
on reviews, Section 9, the references and the reviewer report. No lemma
and no proof was read, the supplement was not opened, and no computation
is rerun. This page records the claim as posted and nothing about its
proof.
