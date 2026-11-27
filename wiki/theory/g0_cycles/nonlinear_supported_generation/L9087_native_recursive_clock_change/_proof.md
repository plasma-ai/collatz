---
name: theory/g0_cycles/nonlinear_supported_generation/L9087_native_recursive_clock_change/_proof
desc: "Proof and precise limitations of L9087."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9087_native_recursive_clock_change/_proof

***

The actual source states and exponents are

$$
(17,25,37,55,41,61,91),\qquad (1,1,1,2,1,1,4).
$$

Their neighbor indices are $(50,74,110,164,122,182,272)$ and their
prime support is precisely the stated $S$. The four factorizations have
common products, respectively,

$$
45045/44608,\quad60939/59696,\quad54621/52000,\quad459/416.
$$

Their new rows $(u,E,v)$, all satisfying $3u-1=2^E v$, are

| identity | new rows |
|---|---|
| first | $(35,3,13)$, $(1859,3,697)$ |
| second | $(17,1,25)$, $(425,1,637)$, $(15799,2,11849)$ |
| third | $(7,2,5)$, $(1517,1,2275)$, $(2023,2,1517)$ |
| fourth | $(5,1,7)$, $(17,1,25)$, $(35,3,13)$ |

Direct integer multiplication verifies the products, unit equations and
support. Previously available rows may be reused with arbitrary positive
multiplicity. Each left side is therefore available at its stated stage.
The successive rational valuation ranks are $7,8,9,10,10$.

The fourteen-row comparison set is

$$
\{50,74,104,110,122,164,182,272,374,1220,1352,4550,5576,10064\}.
$$

Evaluating the stated characters on their exact prime vectors gives zero
for both. On $\rho(1274),\rho(20),\rho(14)$ the joint charges are
$(3,-20),(-1,7),(1,-6)$. The first two have determinant one. These are
actual prime characters, not coordinates freely assigned to whole states.
The set above is sufficient for the character comparison; no completeness
of a neighbor inventory is needed for this claim.

The last two stages supply the literal equations
$3\cdot5-1=2\cdot7$ and $3\cdot7-1=4\cdot5$. One copy of each
is nonnegative integer occupation with matching endpoints, primitive period
two, maximum seven and conductor $2^3-3^2=-1$. The original period is
seven, maximum 91 and conductor $2^{11}-3^7=-139$. The mean changes
from $11/7$ to $3/2$. Their summed $(\theta,\chi)$ charge is $(0,1)$.
For negative-unit dynamics the oriented ratio is $1/\rho(t)$; this sign
is necessary when interpreting the clock change.

Selecting these two factors discards companions and changes the full
factorization product. Actual cycle checking, rather than a formal charge
argument, pays for that selection. Negating every state gives the
corresponding negative 3x+1 controls. This construction neither excludes
those cycles nor proves anything universal about positive cyclic sources.
