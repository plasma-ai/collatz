---
name: theory/g2_divergence/L4522_single_phase_acquisition_measure/evidence
title: "Exact acquisition-measure sums"
desc: "Integer length cutoffs, rational sums through odd count 1600, a certified tail, and finite word-class calibrations."
tags: []
sources: []
created: 2026-10-27T09:45:00Z
updated: 2026-10-27T10:12:17Z
---

# Exact acquisition-measure sums

[[theory/g2_divergence/L4522_single_phase_acquisition_measure/_index|..]]

[[theory/g2_divergence/L4522_single_phase_acquisition_measure/evidence/main.py|main.py]]: ...

***

Run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4522_single_phase_acquisition_measure/evidence/main.py
~~~

The entry point has no external inputs and writes no files. It
uses exact integers and fractions, checks both coverage bounds
and their rational tails, and calibrates the one-class construction
on every word ending in $O$ through length eight. All failures
remain active under Python optimization and return a nonzero exit.

The infinite measure claim uses the written counting proof and
tail estimate. The finite word checks do not replace its induction.
No ordinary-integer infinite-union density is computed or asserted.

Two supplementary legs preserve the exact original-source controls.
They exhaust the candidates $x\equiv189\pmod{206}$, $x\ge395$,
with final price at most $16$, at $n=1+206\cdot3^k$ for
$2\le k\le8$. Every forward walk must terminate in the known
cycle or cross the monotone normalized-height cap; an imposed
execution limit is a failure, never an exclusion certificate.
The only hit is $x=3745887$ at $k=7$, with its literal word
and expensive intermediate inverse peak replayed exactly. The
last leg distinguishes the joining ratios on $n=7,x=52$.
These finite controls are not a coverage result for an infinite
family or for any hypothetical counterexample.
