---
name: theory/g0_cycles/unit_support/L10648_quadratic_unit_monomial_isolation/_proof
desc: |
  A monomial of positive norm-one units from distinct real quadratic fields cannot mix them into a quadratic unit.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10648_quadratic_unit_monomial_isolation/_proof

***

**Verification record.** Author-recorded, tier 0.

Every eta_i is totally positive, since its conjugate is eta_i^(-1)>0.
For i!=j, the embeddings of K fixing F_i restrict equally often to each
embedding of F_j. Consequently

    Norm_(K/F_i)(eta_j)=1,
    Norm_(K/F_i)(eta_i)=eta_i^[K:F_i].

Suppose m belongs to F_j. It is totally positive, and Norm_(K/Q)(m)=1,
so Norm_(F_j/Q)(m)=1. For every i!=j, norming m to F_i therefore gives
one. By the displayed identities this is eta_i^(e_i[K:F_i]), forcing
e_i=0 because eta_i>1. The remaining factor is a power of eta_j.

If m belongs to a quadratic subfield F different from all F_i, every
eta_i has norm one from K to F. Thus m^[K:F]=1; positivity makes m=1.
Taking norms to each F_i now forces every e_i=0. If m is rational,
Norm_(K/Q)(m)=1 and positivity give the same conclusion. These arguments
use only the distinctness of the quadratic fields, not linear
independence of their square classes.

## Consequence for full fundamental ordinary rows

In a simple positive ordinary cycle whose full indices are all one,
the row fields are distinct. Otherwise two rows would give the same
least positive integer-coefficient norm-one unit, hence the same trace
6n_i+1 and the same state, contrary to simplicity. Multiplying and
dividing these row units cannot create a new quadratic norm-one unit
from more than one row. A pure power remains a lift of one original row.

Furthermore, if lifted rows close with the same exponent word, their
state differences multiply by 3^k/2^A around the cycle. Since 3^k!=2^A,
the differences vanish, so the periodic tuple is unchanged. Neither
statement excludes nonmonomial constructions or changes of word.

Exact radical arithmetic checks the path 7->11->17, the 3x-1 cycles
through 5 and 17, and the 5x+1 cycles through 13 and 17, with 124
signed pair products. The theorem is valid for all these controls and
therefore cannot by itself exclude native multiplier-three cycles.
Its orbit application requires actual full fundamental rows; it does
not infer them from independently chosen units or rational states.
