---
name: theory/g0_cycles/L8626_initial_paired_high_resets/_proof
desc: "Eight parameter and phase classes contain every initial high-precision negative crossing at debt at least nine."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:15:00Z
---

# theory/g0_cycles/L8626_initial_paired_high_resets/_proof

***

The [[research/g0_cycles/nonone_returns/seeded_resets/calculus|phase coordinate and native row identity]]
are derived directly from the grammar. The following calculation applies
only to the first negative row of a crossing seed.

Let p',q' be the new phases, a,b the native divisions, and put

    h_*=(17+2^b*h_q')/3,
    e=d+a-b.

The four possible h_* are 73,101,143,103 for new right phases
O1,O2,T,B, respectively. The identity is

    2^b U'=(17+2^a*h_p')*2^d-3(17L+h_*).

If v2(U')>=e, then 17L+h_*=j*2^d and 3j=1 mod 2^a.
For d>=9 the seed inequality gives

    0<j<17/3+(h_*-17/3)/2^d<6.

Thus a=1 allows j=1,3,5, and a=2 allows j=3. Modulo 17 selects
the table below. Write C=(17-3j)/2^a. Every selected state has

    M=(C*2^e+h_q')/17,
    17Y+h_q'=2^e*(17X-C).                        (11.1)

| q' | C | p' | e modulo 8 | first positive-seed e |
|---|---:|---|---:|---:|
| O1 | 1 | O1,O2 | 0 | 8 |
| O1 | 4 | O1,O2 | 6 | 6 |
| O1 | 2 | B,T | 7 | 7 |
| O2 | 7 | O1,O2 | 4 | 12 |
| B | 7 | O1,O2 | 7 | 7 |
| T | 1 | O1,O2 | 4 | 4 |
| T | 4 | O1,O2 | 2 | 10 |
| T | 2 | B,T | 3 | 11 |

The final table column records the first positive-seed example even when
its original debt is less than nine. The necessary eight-row classification
proved above applies to d>=9. The exhaustive d=3..8 calculation
has fourteen distinct high-reset outputs; all their complete forward
graphs remain inside the cone, with sizes 2..61. This includes states
whose C is negative, so they are not silently put in the eight-row table.
`initial_classes.py` checks every initial crossing through d=16,
the complete small-debt components, and the table's congruences. No
forward cone edge is filtered from these component checks.

The table is a necessary classification; a listed parameter and phase
alone is not an assertion of a prescribed closed source. The small-debt
components are supplementary finite evidence and are not used to extend
the stated d>=9 quantifier.
