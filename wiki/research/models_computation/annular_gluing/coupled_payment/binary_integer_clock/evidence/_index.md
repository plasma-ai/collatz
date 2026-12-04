---
name: research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence
title: "Exact binary-clock evidence"
desc: "Complete finite source minima, three exact rational dual certificates and same-original stopped-bank construction tests."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T16:01:16Z
---

# Exact binary-clock evidence

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/main.py
```

The same command with `python -O` retains every check. Default coverage is
full; `--quick` reduces only the height theorem to 0<=t<=16. The full
run is single threaded, uses less than 3 GiB and takes roughly a minute,
depending on hardware. Dependencies are the Python standard library and
the repository's `tools.Checker` and `evidence_parser`.

The three groups are:

- **Height, L9314.** Recompute all native least sources for N=1..42 legal
  y steps, equivalent to t=0..41 signed steps, by exhaustive two-half
  residue optimization. Recompute every phase cylinder through t=16 and
  compare the two methods. Direct scanning checks the first two minima.
  Replay the zero-lift witness and retained 18-block original.
- **Duals, L9315.** Recompute rational weights and coordinate drops for
  all 245 base 128 atoms, 18 width 4 atoms and 258 width 8 atoms. Check positive
  total weight 1, nonpositive digit-coordinate totals and zero phase-constant
  totals. Convert every source to a native odd integer and replay all five
  exact valuations; cached solver status is not read.
- **Bank, L9316.** Check initial and every subsequent paid H>=S+x and the
  identity S=m+E on 2,126 distinct originals: all odd 3<=m<4096;27,41;
  n_k=(2^(6k+2)-13)/9 for 1<=k<=24; the least positive residues of-19/11
  modulo2^d for d=8,16,32,64; all 42 native minima; repeated M0/M1 blocks
  of lengths2,4,8,16,32,64; and the retained18-block original. Check the
  four native cycle laps and the explicit failure of unrestricted renewal.

`assets/digit_bank_exact_dual.json` and `assets/ordered_digit_bank.json`
are exact positive rational dual witnesses obtained by rational
reconstruction of finite linear systems. Discovery's floating solver
output is not a premise. The checker derives the signed transitions,
feature counts and weighted totals directly from the atoms. The retained
column totals are checked against that computation, not treated as facts.

`assets/height_minima.json` records the42 source witnesses and their phase
words. For L9314 the full minimization is rerun; a matching witness alone
does not certify minimality. For the bank group these values serve only as
explicit construction-test originals, so no cached minimality assertion is
consumed. The programs write no success artifacts into the corpus.

These checks prove no uniform GH, GE_bin exclusion, positive-real
exclusion or all-prefix Collatz bank. The
[[theory/models_computation/annular_gluing/L9314_finite_binary_source_height/_proof|finite reduction]],
[[theory/models_computation/annular_gluing/L9315_local_binary_digit_bank/_refutation|dual contradiction]] and
[[theory/models_computation/annular_gluing/L9316_conditional_binary_payment/_proof|conditional payment proof]]
state the mathematical bridges separately. All current checks are
author-recorded, not independent verification.
