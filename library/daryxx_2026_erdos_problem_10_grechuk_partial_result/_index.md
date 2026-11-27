---
name: daryxx_2026_erdos_problem_10_grechuk_partial_result
title: "Daryxx (2026): Erdős Problem 10 — Grechuk partial result and Lean 4 formalisation"
desc: |
  Infinitely many even integers are not a prime plus at most three powers of
  2, by a parity bridge from Crocker's 1971 covering-congruence construction,
  with a Lean 4 file that Conjectures.io's kernel accepted and the library has
  not built. Context for representations by powers of 2 and an example of a
  covering-congruence exclusion carried into Lean.
tags: []
sources: []
license: unstated
created: 2026-09-28T03:02:00Z
updated: 2026-11-26T21:39:43Z
---

# Daryxx (2026): Erdős Problem 10 — Grechuk partial result and Lean 4 formalisation

[[_index|..]]

[[daryxx_2026_erdos_problem_10_grechuk_partial_result/source_record|source_record]]: Records the gist's URL, revision, files and sizes, holds the write-up's text
with its tool disclosure omitted, and identifies the Lean file by its size
and final theorem only.

***

Daryxx, "Erdős Problem 10 — Grechuk partial result and Lean 4 formalisation",
GitHub gist `e112c74cc648b08a420b0959315cf65f`, revision `4b347897`, created
2026-08-07T10:33:08Z: a Markdown write-up (`ERDOSPROBLEMS_PARTIAL_PROOF.md`)
and a 2,289-line Lean 4 file (`Main.lean`). The folder holds no PDF: the
source is a gist, so the
[[daryxx_2026_erdos_problem_10_grechuk_partial_result/source_record|source record]]
records the URL, the two files' sizes and the write-up's text; the Lean file
is identified there by its size and final theorem and is not held.

**Read status.** Claims checked: the write-up's statement and argument were
read in full and followed here; the Lean file's final theorem, its target type
and its one-line proof were read as text with a token scan, and the file was
not built. Conjectures.io's kernel acceptance is Conjectures.io's record, read
on its page, not replayed here. Nothing here is independently reviewed.

## Overview

Let $S_k$ be the set of natural numbers that are a prime plus at most $k$
powers of $2$, the exponent $0$ and repeated exponents allowed; this is the
formal-conjectures definition `Erdos10.sumPrimeAndTwoPows k`. The result is
that the even numbers outside $S_3$ form an infinite set, the exact Lean
statement `Set.Infinite ({n : ℕ | Even n} \ Erdos10.sumPrimeAndTwoPows 3)`,
which is formal-conjectures' `Erdos10.erdos_10.variants.grechuk`. The write-up
says in its first paragraph that this does not resolve the main question,
whether one fixed number of powers of $2$ suffices for every sufficiently large
integer.

The argument is a parity bridge from Crocker's construction (Theorem I of
R. Crocker (1971), *On the sum of a prime and of two powers of two*). That
construction gives infinitely many distinct odd $t>15$ with
$t\equiv15\pmod{16}$ and $t\notin S_2$; the write-up notes that Crocker's
exclusions use positive exponents only, and that the construction still rules
out representations using $2^0$ (by the compositeness of $t$ and the exclusions
with one positive power) and those with a repeated exponent (since
$2^a+2^a=2^{a+1}$). For each such $t$ put $N=t+1$, which is even. If $N\in S_3$
through a representation containing $2^0=1$, removing that term puts $t$ in
$S_2$. Otherwise every power-of-two term is even, so the prime is $2$ and
$t-1=N-2$ is a sum of at most three powers of $2$; but $t-1\equiv14\pmod{16}$,
and a residue check shows such a sum must be exactly $2+4+8$, contradicting
$t>15$. The map $t\mapsto t+1$ is injective, so the exceptions are infinite.

The Lean file bundles several namespaces: a parity and residue interface
(`Erdos10Parity`), the Fermat-number product and its arithmetic
(`CrockerFermatProduct`), a table of $28$ residue classes on the exponent with
their moduli and exact orders of $2$ (`CrockerFixedDataPrimefree.rows`, orders
checked by `decide` and a verified table), a Chinese-remainder assembly of the
family (`CrockerCRTAssembly.family k`, one integer per layer $k+11$), and the
boundary lemma that turns "not a prime plus one positive power" and "not a
prime plus two unequal positive powers", with $t\equiv15\pmod{16}$ and $t$
not prime, into $t\notin S_2$. Its theorems `family_mod_sixteen`,
`family_gt_fifteen`, `family_not_S2` and `family_strictMono` feed
`CrockerCRTAssembly.erdos10_grechuk`, and the one-line proof of
`theorem target` applies that theorem. The header says the file was generated
from a hash-locked modular proof; the bundled pieces carry their own digests in
comments.

## Standing

- Conjectures.io record `ce95887b-8b61-4a89-9069-9131a58906e0`, task
  `fc-379fc029-variants-grechuk-e26c885566-formalized-v1`, formal-conjectures
  commit `379fc0298dc146df549e7061c3ede0353a5bb51f`: the Conjectures.io Lean
  kernel accepted the proof on 6 August 2026 (11:24:37 UTC per Conjectures.io's
  decision text), with the same verification checklist as the accepted record
  (static scan clean, statement unchanged, axioms inside `propext`, `Quot.sound`
  and `Classical.choice`, second kernel not run); the review decision is
  DUPLICATE_OF_EARLIER_SUBMISSION, "one reward is paid per stable theorem
  target" under Conjectures.io's policy v1, and no reward was paid. The
  status-defining acceptance of the variant is the earlier record
  `244ff2d0-399d-4e37-a307-4ff6f3cb3493` (kernel accepted 05:12:22 UTC, approved
  and certified 6 August 2026, bounty paid), credited by Conjectures.io to a
  different solver. The write-up describes this file as independently
  developed; that is the source's own statement, not a finding checked here.
- formal-conjectures marks `erdos_10.variants.grechuk` `research solved` since
  its commit of 2026-09-14 (PR #5998), citing this gist as its
  `formal_proof`; this is formal-conjectures agreement with the variant, not
  with the question, which formal-conjectures keeps research open.

## Bears on

**Bears on.** No corpus page studies representations as a prime plus powers
of $2$, so the card is context only and no claim consumes it. Its exclusion
is a covering-congruence construction, which the Lean file assembles from a
Fermat-number product and a table of residue classes by the Chinese
remainder theorem, and on the cycle front
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/auxiliary_modulus_vacuity/_index|L526's closed auxiliary-modulus lead]]
records that a covering-congruence program reading the closure demand
modulo an $M$ coprime to the cycle denominator can never exclude a word, so
the technique does not transfer there as it stands. The Lean file is an
example of such an exclusion carried to a kernel proof, with the orders of
$2$ in its residue table checked by `decide`; the library has not built it, and Conjectures.io's
acceptance is that site's record. No lead is opened and no verdict changes.
