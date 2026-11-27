---
name: theory/models_computation/L9884_joint_halving_reserve/_proof
desc: "Author-recorded argument, with exact scope and remaining limitations."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9884_joint_halving_reserve/_proof

***

Let C_t be the counts
of the explicit complete machine and Z_(s,d)=3C_(s,d)-sum_e C_(s,e).
Every retained coefficient is a positive rational. Counts, squared contrasts
and finite lookup indicators are nonnegative integers. Therefore R>=0
everywhere; its halt override R(1)=0 preserves this. The least common
multiple of the finitely many coefficient denominators makes R natural-valued.

The canonical words of the actual paired domain are

```text
n_t=4*3^(t+38)+2:  11 0^(t+37) 2,
m_t=2*3^(t+38)+1:   2 0^(t+37) 1,       t>=0.
```

The paired zero-input walk has preperiod 37 and period one. Its pump states
are **245 and 6**; its loop transition indices are 735 and 18. The final
trits yield terminal states 456 and 18. These finite table identities prove
that the complete count vectors are C(n_t)=a+t e_735 and C(m_t)=b+t e_18,
where a and b are obtained by reading the displayed t=0 words.

Since n_t=2m_t, H(n_t)=H(m_t)+1 exactly. Both integers are positive units
and m_t>1. Direct valuation gives

```text
t even: b(n_t)=(1,0,4), b(m_t)=(0,2,0),
t odd:  b(n_t)=(1,0,3), b(m_t)=(0,3,0).
```

For example n_t+10=12(3^(t+37)+1). For j>=1, v2(3^j+1) is one when
j is even and two when j is odd; n_t has valuation one and m_t is odd.
These formulas use the same integer t as the count vectors.

Substituting the two affine count vectors into each squared contrast gives
an exact rational quadratic. Summing the retained coefficients gives

```text
R_core(n_t)-R_core(m_t)=2t^2+2t+c,
c=25868995703423073361220714798591495388490502195478260321381549/
  12934497851654133546897788310922922613232593626567810966220624.
```

The finite local lookup does not meet this ray. To exhaust this obligation,
only lookup rows with q=456 or q=18 can matter. The corresponding binary
heights increase strictly with t. For each listed height h, exact binary
search on 0<=t<=h+1 locates its only possible parameter; the upper endpoint
has height greater than h. No row in the retained coefficient list has a
possible height intersection. This is an exhaustive finite exclusion, not
a sample in t. Hence the displayed identity holds for every t>=0 and is
strictly positive there.

The remaining finite checks consist of 1029 listed literal unit sources,
24 balanced blocks, five forced-terminal odd-run blocks, five forced-terminal
OOE blocks, 32 native interior edges, and the ray's base edge: 1096
inequalities in total. Every compressed block is reconstructed step by step
from its one positive source with its full parity word and halt guard.
Its required payment is its number of native steps. All 191 packet sources
are included among the small sources. Finite success is not extrapolated.

There are native counterexamples. Direct exact evaluation gives
R(536)<=R(268). The balanced witness after 32 steps has feature pair
(226,22779,116,0,1) -> (76,22778,115,0,1), and R also fails there.
The required signed and quinary cycles each telescope to zero, so at least
one of their native drops is nonpositive. Thus no control is accidentally
certified as globally descending.

The same paired-pump calculation on `uncorrected_reserve.json` gives three
strictly negative polynomial coefficients, with no local intersection.
That earlier candidate fails on the entire ray. The symbolic inequalities
repair this specific joint domain, not all unit transitions.
