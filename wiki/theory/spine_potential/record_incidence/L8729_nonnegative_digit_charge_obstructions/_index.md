---
name: theory/spine_potential/record_incidence/L8729_nonnegative_digit_charge_obstructions
title: "Exact finite obstructions to four nonnegative digit charge classes"
desc: "Exact finite obstructions to four nonnegative digit charge classes."
tags: []
sources: []
id: L8729
statement: "For the positive-integer map F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, no nonnegative linear combination of any of the following feature lists strictly decreases on every indicated legal path: (i) contiguous numeral blocks of lengths at most two in bases two and three at k and k+1, on one-step paths; (ii) those blocks of lengths at most three, on four-step paths; (iii) ordered possibly nonadjacent numeral subsequences of lengths at most two, on four-step paths; (iv) the features in (i) and all products of a binary with a ternary feature in (i), on four-step paths. Numerals have no leading zeros. Positive rational combinations of respectively 15,27,7,18 literal paths have componentwise nonpositive source-minus-endpoint feature vectors."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Exact finite obstructions to four nonnegative digit charge classes

[[theory/spine_potential/record_incidence/_index|..]]

[[theory/spine_potential/record_incidence/L8729_nonnegative_digit_charge_obstructions/_proof|_proof]]: Positive rational certificates separate four nonnegative charge cones from strict descent.

[[theory/spine_potential/record_incidence/L8729_nonnegative_digit_charge_obstructions/evidence/_index|evidence/]]: Exact author replay for the stated finite obligations.

***

## Statement and conventions

For the positive-integer map F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, no nonnegative linear combination of any of the following feature lists strictly decreases on every indicated legal path: (i) contiguous numeral blocks of lengths at most two in bases two and three at k and k+1, on one-step paths; (ii) those blocks of lengths at most three, on four-step paths; (iii) ordered possibly nonadjacent numeral subsequences of lengths at most two, on four-step paths; (iv) the features in (i) and all products of a binary with a ternary feature in (i), on four-step paths. Numerals have no leading zeros. Positive rational combinations of respectively 15,27,7,18 literal paths have componentwise nonpositive source-minus-endpoint feature vectors.

The partial map is always the literal positive-integer map, with the branch
congruences retained. Counts of finite residues do not assert that one fixed
ordinary source realizes all their depths.

## Standing

Proved at author standing (tier 0). The [full argument](_proof.md) records
its hypotheses and scope. No independent mathematical review or Lean
verification is claimed. The finite checks do not replace the argument's
infinite or asymptotic steps.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L8729_nonnegative_digit_charge_obstructions/evidence/main.py
```

The evidence index states the checked scope. The shared full replay takes
about a minute; the selected claim's check is no longer than that.

## Roadmap

The stated proposition has no remaining mathematical obligation at author
standing. Its limitations and role in the still-open exclusion problem are
recorded in the [[research/spine_potential/record_incidence/_index|conditional
counting sketch]].
