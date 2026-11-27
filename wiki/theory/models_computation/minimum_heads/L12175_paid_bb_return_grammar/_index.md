---
name: theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar
desc: "Paid affine returns across repeated BB and native entrances."
tags: []
sources: []
id: L12175
statement: |
  For shortcut Collatz put A=110, B=101, G(x)=(5x+19)/6,
  G0(x)=(5x+3)/6 and J(x)=(5x+17)/8. Let R and E be the sets
  of words A^D BB A^k BB A B AA and A^D BB A^k BB A B BB,
  respectively, for D in {3,4}, k>=0, and put U=R^omega union R^* E {A,B}^omega.
  If n>19 is a positive ordinary source with word in U and n=1 mod3,
  G(n) is positive divergent and L(G(n))=(5/6)L(n). The same conclusion
  for G, with n>19 and n=1 mod3, holds on the cylinder
  AAABBABBABABAA {A,B}^omega. If n>19 and n=0 mod3,
  any prefix A^D Q, D>=1, Q in {BAAA,BBAA,BABAA}, followed by U admits
  the donor G0(n) at price5/6. A source n>19 beginning A U admits J(n) at
  price5/8 without a ternary guard. All donors are smaller than n;
  thus none of these sources is a global least positive divergent
  completion pair. No ordinary infinite realization or full coverage
  of {A,B}^omega is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T17:07:35Z
---

# theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar/_proof|_proof]]: Complete argument for L12175, including admission, original prices and precise limitations.

***

The statement concerns one ordinary positive source and its complete history.
It supplies conditional descents in the minimum-source sketch; it does not
assert the missing source incidence, E_min9, or H1 DOMAIN.

[[theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar/_proof|The proof]] gives the full words, admission conditions,
clock comparison and native controls.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/paid_families/evidence/_index|The exact evidence]] checks the
coefficient identities, complete ordinary histories and stated finite
compiler tests. The all-parameter reduction remains part of the proof.
From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/paid_families/evidence/main.py
```

## Roadmap

The stated conditional construction is closed at author standing.
[[research/minimum_source_descent/paid_families/_index|The paid-family sketch]] retains the open incidence
obligation and the tested limits of proposed extensions.
