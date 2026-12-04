---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/carry_lattice
desc: "The surviving compressed carry construction, its exact source premises, and the unresolved compatibility at nonzero heights."
tags: []
sources: []
created: 2026-10-28T02:55:36Z
updated: 2026-10-28T02:55:36Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/carry_lattice

***

For the same closed source write k=R-P=A*U+eta, with
0<=eta<|U|. The [[theory/g0_cycles/L2709_twisted_u_carry_remainders/_index|complete remainder identity]]
retains every coefficient change and requires A_t=-A_0-1,
eta_t=eta_0 at unit forcing. A periodic coefficient A is impossible.

On a zero block w of length r and total c,
[[theory/g0_cycles/L2713_zero_block_carry_transfer/_index|the local transfer theorem]]
reduces the entire legal target segment to one integer z:

```text
R_i=P_i+2^c z,        R_e=P_e+3^r z,
-floor(P_i/2^c)<=z<=floor(Q_i/2^c),
z != -P_e*(3^r)^(-1) modulo 2^(H_e+1).
```

If d=|U_i|/2^c, its remainder choices are exactly
eta_i=2^c j, eta_e=3^r j, 0<=j<d, with A unchanged.
There is no internal height choice. The local endpoint set is
an arithmetic progression with a deleted residue class, not an
interval. Suppressing all j fails when d>1; transporting eta=0
beyond this block fails on an ordinary local unit example.

## Both source premises remain essential

The denominator-11 and denominator-24917 controls have exact
zero differences 4/11 -> 3/11 and
1888/24917 -> 14337/24917. Forcing2741 gives
5874/2741 -> 8811/2741. These identities do not give an integer
U remainder lattice. The denominator-1753 all-|U|>1 source and
forcing59 have no zero block and still fail full U. L1077 has
S denominator 84997 and U denominator 439291.

W1016 and W2337 pass U:-4 -> -9 over (1,1), but their unit
S denominators are 6487 and 43295774645. They do not give an
ordinary unit reference P. The changed-forcing target tests use
k=R-fP with the actual ordinary reference fP and retain forcing f.
They replay 107 supplied targets, not unit target existence.

L1078 has ordinary local signed heights (3,4,3,3,3), hence no
zero block. Its fixed-boundary numerator 101 remains outside
{65,73,85,103}; zero compression supplies no edit there.

## Exact missing input

For sources having zeros, impose this arithmetic transition on every
maximal zero stretch, retain the full legal-power transitions and
remainders between stretches, and impose the original half seam.
A successful construction must choose these integers and powers
simultaneously from the complete ordinary S/U source and global
leastness. No such selection or discrete connectedness theorem is
proved. Profiles without zeros are admitted and require the same
full carry construction without this compression.

The strict-cut alternative is still a contradiction strategy:
ordinary phase differences have smooth core at least one, and the
missing source-conditioned upper bound must contradict that fact.
The necessary lower bound is not a theorem that an incompatible
upper bound can never be derived. Likewise a minimum-value bound
alone is not a bound on every context-class diameter. No statistical
or counting impossibility theorem is held.

The two failed simplifications have been tested on the actual
operation. The resulting constrained lattice is a concrete object
for a further global construction; its existence alone does not
count as progress through the remaining compatibility gap.
