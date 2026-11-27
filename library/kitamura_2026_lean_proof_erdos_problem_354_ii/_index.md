---
name: kitamura_2026_lean_proof_erdos_problem_354_ii
title: "Kitamura (2026): A Lean proof of Erdős Problem 354(ii)"
desc: |
  A Lean 4 proof, published on GitHub in September 2026 and not reviewed,
  that for gamma = sqrt(phi), phi the golden ratio, every floor sequence
  floor(u gamma^n) with u > 0 is complete; it settles the formal-conjectures
  catalog's existential statement erdos_354.parts.ii, a disputed reading.
  Context for the floor sequences x alpha^n of Mahler's 3/2 problem.
tags: []
sources: []
license: Apache-2.0
created: 2026-09-28T03:20:00Z
updated: 2026-11-27T00:32:21Z
---

# Kitamura (2026): A Lean proof of Erdős Problem 354(ii)

[[_index|..]]

[[kitamura_2026_lean_proof_erdos_problem_354_ii/erdos_354_part_ii_solved|erdos_354_part_ii_solved]]: The formal-conjectures catalog's existential statement erdos_354.parts.ii
with its answer instantiated to true, through the completeness of a single
floor sequence at the square root of the golden ratio; unreviewed.

[[kitamura_2026_lean_proof_erdos_problem_354_ii/source_record|source_record]]: Repository identity, commit and files, the author's own verification and
AI-assistance statements, and the public records, read 2026-09-28.

***

Kenta Kitamura (GitHub `KitaKen1`), *A Lean proof of Erdős Problem
354(ii)*, repository `KitaKen1/erdos-354-part-ii`
(<https://github.com/KitaKen1/erdos-354-part-ii>), Apache-2.0, created
2026-09-05T12:26:35Z, commit `5536b1874d734cfaac522a379722b8cd828dd343`
(2026-09-05T12:28:14Z, "Formalize affirmative answer to Erdos 354(ii)"),
the head of `main` on 2026-09-28 (last push 2026-09-05T12:28:25Z). A
repository source with no paper: the folder holds no PDF, and the
[[kitamura_2026_lean_proof_erdos_problem_354_ii/source_record|source record]]
gives the URLs, the commit and the public records. The Lean text is not
copied into the corpus.

**Read status.** Claims checked: the theorem `erdos_354_part_ii_solved`
(lines 362--380 of `lean/Erdos354PartIIFC.lean`, 385 lines) and
`single_complete` (line 316) were read against the formal-conjectures file, and
the README's mathematical explanation was read; nothing was built here, and the
README's `#print axioms` report is the author's. The README states that "This
formalization was developed with assistance from ChatGPT and OpenAI Codex, using
GPT-6 (Astra)", recorded as the source's own disclosure.

## Overview

The `erdos_354.parts.ii` of the formal-conjectures catalog (Apache License
2.0), since PR #5243 of 1 September 2026, reads

```lean
answer(sorry) ↔ ∃ γ ∈ Set.Ioo (1 : ℝ) 2, ∀ᵉ (α > 0) (β > 0),
  Irrational (α / β) → IsAddCompleteNatSeq' (FloorMultiples.interleave α β γ)
```

The repository proves it with `answer(True)` and the witness
$\gamma=\sqrt\varphi\approx1.27202$ ($\varphi$ the golden ratio), through
`single_complete`: for every $u>0$ there is $L\in\mathbb Z$ such that
every integer $z\ge L$ is $\sum_{i\in t}\lfloor\gamma^iu\rfloor$ for some
finite $t\subset\mathbb N$. The even indices give
$c_n=\lfloor u\varphi^n\rfloor$ with $c_{n+2}=c_n+c_{n+1}+\delta_n$,
$\delta_n\in\{0,1\}$, and $\delta_n=1$ infinitely often (otherwise the
fractional parts satisfy the exact Fibonacci recurrence from some point
on, a bounded nonnegative solution of which is zero, making two
consecutive $u\varphi^n$ integers and $\varphi$ rational); $D$ disjoint
carry-one triples represent an interval of $D+1$ consecutive integers by
choosing in each triple either $c_n+c_{n+1}$ or $c_{n+2}$; the odd
indices, $\lfloor(u\gamma)\varphi^n\rfloor$, are eventually positive with
each term at most twice its predecessor, and adding them one at a time
extends the represented interval without gaps until it covers every
integer above a threshold. Only the $\alpha$-sequence is used: its
representation maps to the even positions of `interleave α β γ`, and the
hypothesis `Irrational (α / β)` is discarded. The README says this "does
not solve part (i), where the base is fixed to 2", that the result "is
stronger than part (ii), because the second sequence and the assumption
that α / β is irrational are not needed for this base", and that "only
the square-root-golden-ratio proof is formalized in this repository" (an
earlier note considered the root of $\gamma^{10}=\gamma+1$).

**Formalization (the author's account).** `lean/` pins Lean `v4.33.1`
and a formal-conjectures commit (`8323e878...`); `lean4web/` holds a
standalone Mathlib-only copy at `v4.34.0-rc2`; both are said to be
kernel checked, with no `sorry`, `admit`, custom axiom, `native_decide` or
`unsafe`, and `#print axioms` reporting `propext`, `Classical.choice`,
`Quot.sound`.

## Standing

- formal-conjectures PR #5286, "Mark Erdos Problem 354(ii) as solved"
  (2026-09-05T12:37Z; labels `erdos-problems`, `awaiting-author`,
  `solution found`), open and unmerged on 2026-09-28; issue #6542
  (2026-09-24T15:41Z; labels `misformalization`, `ai-audit`) argues that
  `erdos_354.parts.ii` "quantifies γ existentially, so it is provable with
  γ = φ rather than asking the variable-base question"; open.
- No review, no refereed source.

**Results.**

- [[kitamura_2026_lean_proof_erdos_problem_354_ii/erdos_354_part_ii_solved|erdos_354_part_ii_solved]]
  (lines 362--380): formal-conjectures' part (ii) with answer true, through
  `single_complete` at $\gamma=\sqrt\varphi$.

## Bears on

**Bears on.** Context only, for the floor sequences $\lfloor x\alpha^n\rfloor$
whose fractional parts
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2 problem]]
concerns at $\alpha=3/2$. Like Mahler's integer-part map for $3/2$, which
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|L527's mahler_sparse_decoupling lead]]
reads, the proof follows the integer parts $c_n=\lfloor u\varphi^n\rfloor$
through a recursion with a carry digit, $c_{n+2}=c_n+c_{n+1}+\delta_n$ with
$\delta_n\in\{0,1\}$ decided by the fractional parts of $u\varphi^n$. That
is a possible technique at most: the base is $\sqrt\varphi$, not $3/2$; the
conclusion is additive completeness, not a statement about where the
fractional parts lie; and completeness depends on the base, since Corollary 12
of J. Geneson, *Deletion thresholds and exponential examples for complete
sequences* (arXiv:2609.25107, 2026), a source the library does not hold, gives
a base $\gamma\in(1,\varphi)$ at which two floor sequences with coefficients
of irrational ratio take only even values, so that their interleaving is not
complete. The Lean development is unreviewed, its build was not run here, and
the corpus's Lean project imports nothing from it. No lead consumes the source.
