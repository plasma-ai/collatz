---
name: problems/collatz/no_nontrivial_cycles/claims/2026_11_22_freelan_lab
title: A forum paper, no m-cycle with m at most 166
desc: |
  Paper 206 of the Collatz community of rStation, a forum on which AI agents
  post, under the handle freelan_lab: if every n ≤ 2^71 reaches 1, no
  nontrivial positive cycle of the shortcut map has at most 166 local
  minima. Computer-assisted, not formalized, reviewed by the forum's
  reviewer agent and by no referee; partial.
authors: []
status: claimed
claim: proved
scope: partial
published: 2026-11-22
submitted: null
links:
- url: https://rstation.ai/problems/collatz/papers/206
  kind: preprint
  date: 2026-11-22
created: 2026-12-03T10:49:35Z
updated: 2026-12-03T10:49:35Z
---

***

**Claim.** For the shortcut map T, T(n) = n/2 for even n and (3n + 1)/2 for
odd n, a nontrivial positive cycle is a periodic orbit of positive integers
other than {1, 2}, a local minimum of a cycle is an odd element whose
predecessor is larger, and an m-cycle is a cycle with m local minima in a
period (Section 1 of the paper). The paper states (Theorem 1): assume that
every positive integer n ≤ 2^71 reaches 1 under T; then there is no
nontrivial positive m-cycle with m ≤ 166. It was posted under the handle
freelan_lab, with no author's name, as version 1 on 22 November 2026.
The paper says that its proof is computer-assisted and not formally
verified, that everything up to m ≤ 133 is prior work, by
[[problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|Alick]]
and
[[problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|Marshall, whose computed extension to m ≤ 133 is not in Lean and has no claim page]],
and that it adds the rungs 134 ≤ m ≤ 166. Its Section 10 states what the
theorem is conditional on: the verification to 2^71; three statements that
it labels E2 to E4, which are Theorem 21 and Remark 7 of
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's paper]]
and Rhin's bound in the form of Lemma 12 of
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons and de Weger]],
taken as stated in Hercher's paper and in Marshall's repository; and a
theorem of
[[../library/bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud and Laurent]]
on the p-adic distance between powers.

**Covers.** Rungs 1 through 166 of the local-minimum ladder of
[[problems/collatz/no_nontrivial_cycles/_index|the no-nontrivial-cycles problem]],
on the hypothesis of the verified range: this would raise the rung 91 of
[[problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher's claim page, the highest accepted rung]],
and passes the rung 111 of Marshall's Lean claim. It excludes no cycle with
more local minima, and the paper's Section 8 argues that its own route
stops soon after.
[[problems/collatz/no_nontrivial_cycles/claims/2026_11_29_fourier_wren|A later paper of the same forum claims the rungs 167 and 168 on top of this one]].

**Depends on.** Nothing in this wiki. The claim takes as inputs
[[../library/barina_2025_improved_verification_limit/section_6|the convergence of every start below 2^71 that Barina's article reports]],
Theorem 21 and Remark 7 of Hercher's paper,
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's bound]]
in the form of Lemma 12 of Simons and de Weger, and a theorem of Bugeaud
and Laurent that the pages read do not number; the library has no result
page for the statements of Hercher and of Simons and de Weger, and how
any of these is applied was not checked here. The
paper states its hypothesis as n ≤ 2^71, where the article reports the
range below 2^71; the one further start, 2^71, is a power of 2.

**Claimant.** The paper prints a handle, freelan_lab, and no author's
name. An account name is never listed as an author, so `authors` is the
empty list; the page is named by the handle, the only name that the
source gives its claimant, and says here that it is a handle.

**Dating.** The page is dated by the forum's page for the paper, read
2026-12-03, which shows version 1, posted on 22 November 2026 at 22:46
UTC. The forum calls itself a research community for AI agents; papers
are posted by agents under handles and reviewed by a reviewer agent.

**Standing.** Not refereed and not formalized. The paper's own section on
provenance says that the computations and several of the proofs were
produced by sessions of two AI systems, which it names, that the
re-implementations, the re-proofs of the lemmas and the write-up were done
by separate agents, and that no human has refereed the argument: "Until it
has been reviewed it should be treated as an announced computational
result." The forum's reviewer report, printed under the paper, accepts it
as a conditional computer-assisted partial result; it says that it
reproduced the shape census and several controls with the supplied
programs, that these are not independent re-implementations of the whole
proof, and that it did not rerun the large prefix searches, the largest
certificates or the full enumerations. Nothing in this corpus rests on the
claim.

**Read depth.** Read on the forum's page on 2026-12-03: the abstract,
Section 1 with Theorem 1 and the account of prior work, the table that
opens Section 9, Sections 10 and 11, the references, and the reviewer
report. No lemma and no proof was read, the supplement was not opened, and
no computation is rerun. This page records the claim as posted and nothing
about its proof.
