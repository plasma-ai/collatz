---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/evidence
desc: |
  Exact balanced-window certificate for scalar evaluation-factor removal
  above the exponential budget and a polynomial repair below it, including
  the actual jump, both prime-field ranks and the complete signed scan.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T01:04:21Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/evidence/main.py
```

The deterministic checker uses exact integers and prime fields through
python-flint, one thread, and the shared Checker. It writes nothing and
normally takes several seconds. `--quick` checks the same finite input.
All guards remain active under `python -O`.

`assets/removal.json.gz` contains the literal seven sign periods, their
prefix at r=891, and G,H,R,P. The period data come from the retained
cyclotomic-alternative input. The new pair R,P was obtained by transporting
that input's inverse of H modulo G to order 2674; the checker instead
validates its exact monomial determinant and order directly. No discovery
algorithm, cached determinant, LLL output or private file is required.

The unchanged helper
`primitive_order_basis/evidence/util/primitive.py`, relative to the
sum-modulus selection folder, supplies signed scans, Berlekamp--Massey,
recurrence-system ranks and window ranks. The separate calibration reads
that owner's `evidence/assets/qualifying_pg.json.gz` and checks the
r569/570 columns' order, degree conditions and monomial determinants.
It does not replay those windows' eligibility in this driver.

The main certificate checks the same r=891 throughout: balanced degrees,
the actual F_5 difference-complexity jump with independent recurrence
existence/minimality rank checks, both window ranks, and all 1786943
maximal signed runs. It constructs the two short collapsed pairs,
recomputes the scalar multipliers and primitive content, and verifies the
4847-bit output height against 2^(5r). It then constructs the polynomial
repair and checks its integral order equations, degree, 1321-bit height,
nonzero evaluated determinant and sum 2 modulo 5. Corrupted order and
cancellation data are rejected.

The general balanced-level supply, dimension count, local-index bound
and polynomial cancellation implications are proved on the parent page,
not inferred from this finite computation. This is author evidence of
one failed operation and its repair. It proves no lower bound for every
selector, no failure of global minimum-index selection, no cofinal
height assertion and no new positive-realizer exclusion.
