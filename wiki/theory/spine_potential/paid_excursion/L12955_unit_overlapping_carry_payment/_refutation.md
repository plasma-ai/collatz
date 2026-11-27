---
name: theory/spine_potential/paid_excursion/L12955_unit_overlapping_carry_payment/_refutation
title: "L12955: Unit overlapping carry pays every finite-bank row energy"
desc: "Unit overlapping carry pays every finite-bank row energy."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12955: Unit overlapping carry pays every finite-bank row energy

***

Take m=31, H=6 and full width K=6. At old height h=5 the exact
row energy eta_5^2 and full overlapping carry I_5 satisfy

    43 I_5 < eta_5^2 < 44 I_5.

The entry point reconstructs the exact rational values and both integer
relations in evidence/assets/carry_31_6_6.json. All scalar coefficient
prefixes through terminal time 48 are live, and sigma(31)=56. Thus this
is a counterexample to coefficient one in the stated finite-bank scope.

Retaining all old rows, widen to K'=7 before adding the row. The full
new row energy is less than I_5/50, and the width release exceeds that
energy by a factor greater than 111. The positive net energy increase
is exactly zero. All added endpoints are retained through time 52,
still before sigma. The new integer source has 122 bits. The old/new
vectors and sources are retained in evidence/assets/carry_width_repair.json.
This repairs that instance without a source reset. A source-dependent
eventual constant on a chosen width schedule is not refuted.
