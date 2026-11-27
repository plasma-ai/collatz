---
name: theory/models_computation/pair_trace/L10423_atomic_forcing_obstructions/_proof
desc: "Actual integer families delimit atomic forcing bounds and the two-step repair."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# theory/models_computation/pair_trace/L10423_atomic_forcing_obstructions/_proof

***

Use the actual state maps, N, F and J_p of L10419 and L10422.

The next natural repair would bound the positive atomic branch current
N(F delta_(r,q)) by a universal multiple of Delta(r,q). It fails on
actual ordinary root words, not merely arbitrary residues.

Take w=O^(2j)E, q=3^(2j+1), r=(q-1)/2, with the ordinary canonical
source m=3*2^(2j)-1. Then r is odd and

    alpha_O=(3q-1)/(12q), alpha_E=3alpha_O,
    N(F delta_(r,q))>=4q/(3q-1)>4/3,
    Delta(r,q)<=7/q.

For the latter bound, its ideal odd phase is (q-1)/(4q), the shift is
1/(6q), and K(x)<=1/x^2+2. Thus the ratio is greater than 4q/21 and
is unbounded. The source changes with j; this refutes only that uniform
atomic payment. It does not refute a fixed-I_N estimate, the weighted
aggregate Phi_n, or a source-dependent constant.

## The cycle states and the state-7 obstruction

Retain every actual prefix, all four suffix words and their joint multiplicity. A suffix with j odd letters has coefficient

    b_j=c^j/(1+c)^2-1/4,    j=0,1,2.

b_0<0, b_1=-(c-1)^2/[4(1+c)^2]<0 and b_2>0. Thus the ONLY positive
suffix coefficient is OO. The two-step atomic bound holds at r=1,2: at either state, for every q=3^h>=3, the OO terminal phase
is at least 1/4. Hence

    N((J_p^2-J^2)delta_(r,q))<=b_2 L(alpha_OO)<=4b_2
                       for r=1 or r=2.              (12.2)

This is a declared-state-class estimate, not a solution of the aggregate.
The word coefficients and positive phase bound prove it without an
orbit-distribution hypothesis. These states belong to the ordinary 1,2-cycle family.

The stronger assertion of a universal atomic bound is still FALSE.
There are actual root states (7,q), q=3^(h+1), for arbitrarily large h.
An explicit positive inverse construction starts from x=7. Given an odd
unit x modulo 3, choose k in {1,...,6} with 2^k x=7 mod9 and replace
x by (2^k x-1)/3. This is an odd positive integer congruent to 2 mod3;
its next k shortcut steps end at the previous x, with exactly one odd
step. After h such inverse blocks, the actual source m_h has length n_h,
h odds and terminal 7, and

    m_h<7*2^(n_h)/3^h<3*2^(n_h)       (h>=1).

Thus it is the ordinary canonical source of its actual root word.
At terminal (7,q), OO has phase 17/(9q), while EE, EO and OE all have
phase at least 1/4. On the entire interval [17/(9q),1/4) the cumulative
block current is b_2>0. Therefore

    N((J_p^2-J^2)delta_(7,q))
          >=b_2[9q/17-4] -> infinity.               (12.3)

This exact family shows why (12.2) cannot be extended by ignoring actual
prefix weights. It is not a counterexample to B_n: the prefixes have
their actual small weights and are combined with all other endpoints
before the norm. It also is not a divergent orbit; T^11(7)=1, and these
are changing sources used only to test a uniform atomic statement.

## Verification

Author-recorded proof, without independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The evidence record]] distinguishes the exact finite checks from the analytic deductions.
