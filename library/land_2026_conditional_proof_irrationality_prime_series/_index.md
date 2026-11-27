---
name: land_2026_conditional_proof_irrationality_prime_series
title: "Land (2026): A conditional proof of the irrationality of sum p_n/2^n"
desc: |
  Records a claimed, unreviewed 2026 research draft asserting that a large-x
  form of Kuperberg's uniform Hardy–Littlewood prime-tuples conjecture
  implies that sum p_n/2^n is irrational, with the author's AI attribution
  and author-run Lean report. Context for the base-2 seed tails of L527's
  hop-cancellation lead and the generating-function line (L172).
tags: []
sources: []
license: unstated
created: 2026-09-17T07:45:00Z
updated: 2026-11-27T00:33:58Z
---

# Land (2026): A conditional proof of the irrationality of sum p_n/2^n

[[_index|..]]

[[land_2026_conditional_proof_irrationality_prime_series/theorem_2|theorem_2]]: Claims that the large-x form of Kuperberg's uniform Hardy–Littlewood
prime-tuples conjecture implies that the sum of p_n over 2 to the n is
irrational, through weighted prime-gap tails approaching 6 from above;
unreviewed, conditional.

***

J. Land (Independent Researcher), *A conditional proof of the irrationality
of $\sum_{n\ge1}p_n/2^n$ under a uniform Hardy–Littlewood prime-tuples
conjecture*, "Research draft — 5 September 2026", 9 pages (the PDF's
metadata title reads "A conditional proof for Erdos Problem 251 under
uniform Hardy-Littlewood"). Hosted in the GitHub repository
`beetree/math_erdos_251` as `erdos_251_conditional_proof.pdf`. Not
refereed. The repository has no license file, so the redistribution rights of
the PDF are unconfirmed; the version named below is the one inspected.

**Version.** The copy read for this card
is the file at commit `495dbfee3f947af3fd64b0fd723715ea566c2fb0` ("Correct
completion notes and Kuperberg-to-UHL terminology", 2026-09-06T05:18:16Z),
the last of four commits all dated 2026-09-06 (`4ef1b1d6` 01:22 initial;
`884ccdec` 01:27 the paper; `d3b07998` 04:49 the Lean formalization;
`495dbfee` 05:18); on 2026-09-17T07:35Z the branch `main` still pointed at
`495dbfee`. Provenance: fetched from
<https://github.com/beetree/math_erdos_251/raw/495dbfee3f947af3fd64b0fd723715ea566c2fb0/erdos_251_conditional_proof.pdf>,
365,883 bytes. No notice is printed in the file, and the
hosting repository (https://github.com/beetree/math_erdos_251, read 2026-10-02)
has no LICENSE file in its top-level listing and no license statement in its
README; the term is unstated.

**Claim type.** A claimed conditional result on the irrationality of
$\sum_{n\ge1}p_n/2^n$:
[[land_2026_conditional_proof_irrationality_prime_series/theorem_2|Theorem 2]]
asserts that Conjecture 1, a large-$x$ form of Conjecture 1.3 of V. Kuperberg
(2023), *Sums of singular series with large sets and the tail of the
distribution of primes*, implies $\sum_{n\ge1}p_n/2^n\notin\mathbb Q$. The
author announced it on the question's public discussion page on 2026-09-06
(01:50, the PDF; 05:17, the Lean repository), as the capture filed as
[[bloom_2026_erdos_problem_251_discussion/_index|bloom_2026_erdos_problem_251_discussion]]
records. Standing here: **claimed, unreviewed**. Acceptance of the implication
would not settle the irrationality, because the hypothesis is an open
conjecture.

**The manuscript's own qualifications (pp. 8--9).** "This is a conditional
research draft, not an unconditional solution. Historical novelty is not
asserted, and no proof-assistant verification is claimed." (p. 9). "No
unconditional proof is claimed." (§ 6, p. 8). Under "AI assistance" (p. 9):
"This paper was prepared with the assistance of the AI systems gpt-6-astra,
fable 5.1, and gemini-3.8-flash. Their assistance does not constitute
independent verification of the mathematical arguments. The author is
responsible for the content, including the mathematical claims, citations,
and final text." Under "Provenance and verification" (p. 9): "This note
reorganizes the original mixed-moment proof in the supplied research
handoff [2, Part II, T1–T6]. The irrationality implication is not
attributed to Kuperberg's paper." Reference [2] (p. 9) is "Erdős Problem
251—complete research handoff, consolidated 5 September 2026, unpublished
working notes, file erdos_251_complete_handoff.md, Part II, T1–T12", which
is not public and was not seen.

## Released materials

The paper; a Lean 4 project (toolchain `leanprover/lean4:v4.34.0-rc2`,
Mathlib pinned at `85e3a25e006c35636f0e53b0e9296caca2685bc0`, 52 project
modules) whose terminal theorem in `Erdos251/Conditional.lean` is

```lean
theorem Erdos251.erdos251_conditional
    (hK : Erdos251.PrimeTuples.UniformHardyLittlewoodConjecture) :
    Irrational Erdos251.realSeries
```

with `p n` the $n$-th prime counted from zero, so that `p 0` is 2, and
`realSeries` the sum of $p_n/2^{n+1}$ over $n\ge0$, both defined in
`Erdos251/Basic.lean`, so the formal target is the series
$2/2+3/4+5/8+\cdots$ exactly. `Erdos251/Conjectures.lean` defines the
hypothesis as a `Prop` quantifying $\varepsilon$, $C$ and a threshold $x_0$
before $x$ and the admissible finite set $A$; `Erdos251/EndpointCheck.lean`
restates the theorem with the quantifiers and the `Nat.nth Nat.Prime`
series expanded; `Erdos251/Audit.lean` fails the build on any axiom outside
`propext`, `Classical.choice`, `Quot.sound`. The README states: "Substantial
Lean implementation was produced through `agy` using
`gemini-3.8-flash-high`, with up to ten concurrent workers. Codex
coordinated the work, reviewed statement correspondence, integrated the
results, and ran local verification." `EXPERT_REVIEW.md` records two
supplied partial formalization archives reviewed on 5 September 2026, one a
checked partial development whose final theorem still took a
`PaperObligations` structure as a premise and one an uncompiled draft with
thirteen `sorry` obligations; selected proofs were adapted from them.

## Reported verification

`docs/VERIFICATION.md` and `docs/verification/record.json` record, at
2026-09-06T04:40:59Z, `lake build` and `bash scripts/check.sh` both exiting
0 with the single axiom report
`Erdos251.erdos251_conditional axioms: [propext, Classical.choice, Quot.sound]`,
on a "local modified/untracked working tree; existing dependency cache"
whose git base was `884ccdec` with the Lean sources untracked; the record
says "It is not a clean release or a fresh independent reproduction" and
that the recorded source bytes are in commit `d3b07998`. The README's own
framing: "Accepting the displayed formulation of the conjecture and target,
the checked Lean proof establishes their implication, subject to the usual
trust in Lean's kernel, standard foundations, and checking environment."
These are the author's reports.

## Local verification

None. The nine pages were read from the PDF's text layer for the
statements recorded on the result page; no proof step, no singular-series
estimate and no Lean declaration was checked, the project was not built,
and no comparison of the Lean definitions (`countUpTo`, `singularSeries`,
`li_r`, `IsAdmissible`) with the manuscript was made. Nothing here awards
proof coverage, acceptance or a verification tier.

## Relation to the other 2026 manuscript

Ringer's manuscript (filed as
[[ringer_2026_local_gap_statistics_telescoping_normality/_index|ringer_2026_local_gap_statistics_telescoping_normality]])
claims the same implication, and more (normality), by a different
argument; it names this draft as an independent earlier conditional proof
and states that no implication between the two specialized hypotheses is
claimed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result. The
series $S=\sum_{n\ge1}p_n/2^n$ is a base-$2$ series of integer deposits, and
the draft's first step (Section 2) is a lattice argument on its tails: with
$T_n=\sum_{j\ge0}p_{n+j}2^{-j-1}$ one has $T_{n+1}=2T_n-p_n$, so if $S=a/b$
then every weighted gap tail $G_n=T_n-p_n$ lies in $\frac1b\mathbb Z$, and
indices with $G_n>6$ and $G_n\to6$ give the contradiction. That step parallels
the seed-tail analysis of
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/hop_cancellation_chain/_index|the hop-cancellation lead]]:
its F2 writes the $2$-adic seed $\nu(w)$ as a series of Mersenne deposits at
increasing scales, and its F3 says that $\nu(w)$ is a nonnegative integer,
which is the failure of TIF\*, exactly when every deposit eventually cancels a
pending $1$-bit; [[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|L601]]
makes TIF\* equivalent to the tower kill L527. There the series converges
$2$-adically, here in the reals. It also sits beside
[[../wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]],
which proves that a rational forward-orbit generating function forces an
eventually periodic orbit; the draft asks about one value, at $z=1/2$, of the
series $\sum p_nz^n$, not about the function. The draft's input, the
prime-tuples conjecture, has no counterpart for Collatz parity words, so at
most the lattice step could transfer; the draft is claimed and unreviewed,
and no step was checked here. No claim or lead cites the source.
