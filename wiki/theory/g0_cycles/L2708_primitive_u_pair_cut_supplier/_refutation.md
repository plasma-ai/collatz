---
name: theory/g0_cycles/L2708_primitive_u_pair_cut_supplier/_refutation
desc: "A full-U size-qualified source defeats every primitive two-phase U cancellation; a three-phase combination repairs that restriction."
tags: []
sources: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:19:42Z
---

# theory/g0_cycles/L2708_primitive_u_pair_cut_supplier/_refutation

***

Take

```text
e=(1,1,1,2,1,1,2,1, 1,2,1,2,2,1,3,4),
(t,a)=(8,13), D=1631, M=14753, f=233, min(x)=647/233,
U=(-3,-1,1,3,3,3,5,2),
233*S=(11051,17625,13743,21197,16189,12433,18999,7212).
```

Reconstruction verifies all 16 distinct positive ordinary forcing-233
phases and every exact exponent. Extend S periodically and U
antiperiodically. Directly test all 120 pairs of the resulting 16 phases.
Every nonzero W has mixed core at least one; the minimum is one, and
W_(0,15)=2 attains it. These exact finite obligations are executable from
the displayed word and coordinate vectors.

The restriction is repairable: U_0-U_14+U_15=0, but

```text
S_0-S_14+S_15=-736/233,
abs(S_0-S_14+S_15)/2^5=23/233<1.
```

The full annihilator image is (2/233)*Z, verified by an exact integer
kernel basis and Bezout coefficients. An unrestricted physical pair cut
at (0,1) also has mixed core 55/233. Thus the counterexample neither
blocks multiphase cancellation nor arbitrary physical cuts.

Ordinary S would make every primitive W integral, so a strict mixed core
is a valid exclusion consumer. What fails is supplying one from the
relaxed full-U/size hypotheses. This source lacks ordinary unit S and
global leastness, and does not refute the full-source target.

**Verification standing:** author-recorded argument and exact finite checks.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/_index|retained checker]] uses corpus inputs only;
its successful execution is not independent review.
