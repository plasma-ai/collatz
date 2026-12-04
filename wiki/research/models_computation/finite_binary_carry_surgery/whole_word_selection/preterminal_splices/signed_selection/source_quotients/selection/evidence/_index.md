---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence
title: "Exact source-selection evidence"
desc: "Recompute counting bounds, full residue fibers, every-winding carry graphs, native witnesses and actual canonical costs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:29:52Z
---

# Exact source-selection evidence

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence/main.py

The default run checks the complete integer counting range through p=5000,
the exact tail comparisons and all positive minima through 391; top-type
fibers through p=24, all 22 D>0,p<2k types through p=20, and fixed-modulus
recurrences through p=14; ten exact rotation/power controls; 9604 local
valuation states; both complete carry graphs; the distributed native
placements; full proper-arc divisors and canonical prefix costs; the
fixed ordinary-prefix counterexamples and the original all-r control
inputs. All required words, ranges and witnesses are literal inputs in
the code. There is no reduced mode, cached certificate, private file or
network dependency.

The default also checks 400 signed block identities; source-arc and mixed
J/K graphs for the declared offsets; every native phase and displayed/least
canonical prefix cost; the automatic rational minimum window; the cofactor
neighbor failures; the 25-state periodic embedding rank; and the explicit
primitive 20-cycle whose height exceeds the all-source comparison bound.
These modules return their reconstructed data in memory and read no cached
products. Every mathematical guard remains active under python -O.

Dependencies are the repository Python environment, numpy, sympy and
the shared Checker. Arithmetic is exact. The only numpy integer arrays
represent words of length at most 24, whose full numerators are below
2^63. Mathematical failures remain active under python -O. Runtime is
normally under two minutes. Output is disposable and no file is written
by default.

The graph proof explains why its two finite computations cover every
source winding and insertion count for those *two supplied sources*.
The tail proof consumes the stated L328 interface rather than verifying
an infinite Diophantine estimate by computation. Fiber tables are finite
tests, not an all-period bound. This is author evidence for
[[theory/models_computation/L9632_source_winding_carry_graph/_index|L9632 and its scoped finite witnesses]] and the
[selection arguments](../_index.md), not independent review or a proof
of universal unit-source existence.
