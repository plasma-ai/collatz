---
name: theory/g0_cycles/L2692_fixed_cut_binary_supplier/_refutation
desc: "Complete orbit exclusion at a height-three crossing, and transport to a target outside that orbit."
tags: []
sources: []
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T17:47:49Z
---

# theory/g0_cycles/L2692_fixed_cut_binary_supplier/_refutation

***

Take f=2617 and the physical word

```text
e=(1,1,1,3,2,1,1,1,3,1,1,1,1,2,1,1,3,5).
```

Its actual ordinary source is

```text
X=(4247,7679,12827,20549,8033,6679,11327,18299,28757,
   11111,17975,28271,43715,66881,50815,77531,117605,44429).
```

Every transition is 3X_j+2617=2^e_j X_(j+1), with positive odd,
pairwise distinct phases. Thus the source is primitive, with totals
(18,30). Its normalized minimum is 4247/2617>1. Its half data are

```text
t=9, a=15, D=13085, M=52451, G=D/f=5,
alpha=(1,1,1,1,2,1,1,3,4),
h=(-1,-1,-1,-1,-3,-3,-3,-3,-1),
U=(-1,-1,-1,-1,-1,1,5,11,5).
```

The second half negates h and U. All U phases are integral, whereas
every S phase has denominator 2617. At the zero-based cut i=4,

```text
H_i=3, U_i=-1, U_(i+1)=1,
S_i^f=131145, B_i^f=64264.
```

The full doubling orbit of 64264 modulo 131145 has length 156;
adjoining its negatives gives 312 residues. Complete enumeration of
the 275 legal periodic height words gives 46 targets modulo G. The
312-residue set is disjoint from all 46 cut-i target values. The shared
checker regenerates both entire sets and checks disjointness, returning
to the initial binary residue before declaring the orbit complete. It
also compares the target set with independent enumeration of all
positive compositions of length nine and total fifteen, and rejects
every orbit numerator by the exact legal-word decoder. No search cap
is used for this refutation.

Multiplication by three cannot repair this cut: 3 divides S_i^f but
does not divide f. Each periodic ordinary target value is nonzero
modulo three, by its literal recurrence from the preceding phase. Any
use of multiplication by three enters a class divisible by three,
preserved by subsequent binary, sign and three operations.

Selection across cuts behaves differently. At cut zero the binary
choice 2^93*8494 modulo 19605 equals 7073 and is an actual periodic
target. Its literal transport to cut four equals 52654, outside the
failed signed binary orbit. Consequently physical transport does not
intertwine the cutwise binary orbits.

The smaller forcing-47 control has the same failure at cut six:
S_i^f=1023, B_i^f=488, with a binary orbit of length ten and twenty
signed residues. Its seven cut-i targets are
202,238,266,292,302,356,484. None belongs to that orbit. This second
source has normalized minimum 25/47<1, so the forcing-2617 witness is
needed for the size-retaining statement.

The exact words, cuts and exponents are in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence owner]],
whose modular checks reconstruct every finite set above. The repaired
construction interleaves literal steps with binary editing and reaches
an accepted half target from both failed cuts; its universal ordinary
unit acceptance is not asserted.
