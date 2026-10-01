---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/locality_boundary
title: Why the stage-(a) binary driver is not yet a finite local rewrite system
desc: |
  The stage-(b) design fence: bin(3^D) is a nonregular language (its
  word-length set is a Beatty set of irrational density), so no
  finite-carry binary-only rewrite system exists — mixed-base
  auxiliary rules and an unbounded quota-counter interface are
  load-bearing obligations.
tags: []
sources: []
created: 2026-07-31T06:35:17Z
updated: 2026-07-31T06:35:17Z
---

# Why the stage-(a) binary driver is not yet a finite local rewrite system

***

The driver stores the conductor \(P'=3^{D'}\) as the end-marked ternary
word \(10^{D'}\), but its dynamic-rule implementation decodes that word
globally before adding \(jP'\).  Replacing this global operation by finite
local rules is not cosmetic.

## Binary-only obstruction

The language

\[
\mathcal P_3=\{\operatorname{bin}(3^D):D\ge0\}
\]

is not regular.  Indeed, if it were regular, mapping every binary symbol
to a single unary symbol would show that its length set

\[
\{\lfloor D\log_2 3\rfloor+1:D\ge0\}
\]

is ultimately periodic.  Every ultimately periodic subset of the
nonnegative integers has rational asymptotic density, whereas this
Beatty set has density \(1/\log_2 3\), which is irrational.  Thus no
finite-state transducer can take arbitrary unary \(D\) to the exact
binary digits of \(3^D\): a rational transduction of a regular unary
language would have regular output.

Consequently the passing end-marked **binary** dynamic instances cannot
be promoted merely by tabulating more carry states.  An exact local
presentation must retain mixed-base syntax and prove that finitely many
auxiliary base-swapping rules implement the correction \(j3^{D'}\),
as in the YAH mechanism cited by the survey.  That is the next encoding
lemma; stage (a) does not supply it.

## Side-condition boundary

The quota condition is also not a bounded-state predicate when stated as
nonnegative partial sums of credits \(+2905,-7095\).  It can still be
made finitely **local** by carrying an explicit unbounded counter in the
word, or it can be moved into a matrix interpretation, but either choice
must be specified and audited.  Calling the finite rule alphabet a finite
configuration space would repeat the P-c category error.

This boundary does not negate the arithmetic faithfulness result.  It
identifies the exact missing stage: mixed-base auxiliary-rule
faithfulness plus an explicit quota-counter interface, before any SAT
search is meaningful.

