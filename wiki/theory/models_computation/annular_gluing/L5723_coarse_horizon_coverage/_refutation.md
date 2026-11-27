---
name: theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/_refutation
title: "The complete coarse-guard failure at 1723519"
desc: "Exact replay over the full shifted horizon distinguishes absence of a coarse certificate from failure of the actual rank predicate."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# The complete coarse-guard failure at 1723519

**Verification record.** Author-recorded finite refutation. No independent
or formal verification is claimed.

Take \(m=1723519\), iterate its literal odd shortcut, and accumulate
\(A_t\). Compute \(K_1=a_0+H_{16}(n_1)\) by integer powers. The allowed
indices are exactly those with \(1\le t\) and \(A_t\le K_1\).
Since each letter is at least 1, the enumeration stops after at most
\(K_1+1\) steps. At each allowed time, put
\(D_t=\max(0,A_t+H_{16}(n_t)-H_{16}(m))\) and compare integers

\[
n_t^{10}2^{10A_t+9D_t}\quad\hbox{and}\quad m^{10}2^{19t}.
\]

The left side is never strictly smaller. The executable witness is the
integer \(1723519\) itself; no trajectory cache or discovery search is
needed. A separate complete actual-window calculation finds rank descent
at \(t=1\), so the failed condition is the coarse supplier, not P16.

The guard is sound: the exact record gain is at most \(9D_t\), as proved
in the nesting argument of
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721]].
Its universal availability is the false additional assertion. In
particular the stronger matched-prefix progression guards in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/coarse|the supplier analysis]]
cannot cover this source either.

The replay also checks two explicitly finite calibration sets: all 511
odd integers from 3 through 1023, and twelve named larger integers listed
in its source. Of these 523 sources, 512 have the c=16 coarse guard and
eleven do not. Every source in this set has a c=32 guard with weight 30.
The latter finite observation proves no universal supplier.
